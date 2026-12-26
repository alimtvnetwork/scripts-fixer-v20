#!/usr/bin/env python3
"""
82-go-byte-enum-generator.py — Reusable Go byte-enum generator and regenerator.

Generates, converts, scans, and deterministically regenerates byte-backed Go enum
packages backed by `cli/enums/byteenum` (`type Variant byte`, `Invalid = iota`),
writing `enum.spec.json`, `variant.go`, `vars.go`, and `variant_test.go`.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from enum import Enum
from importlib import import_module
import json
from pathlib import Path
import re
import sys
from typing import Any


class GeneratorModeType(str, Enum):
    INVALID = "INVALID"
    CREATE = "CREATE"
    REGEN = "REGEN"
    REGEN_ALL = "REGEN_ALL"
    SCAN = "SCAN"
    FROM_GO = "FROM_GO"


class WireStyleType(str, Enum):
    UPPER_SNAKE = "UPPER_SNAKE"
    LOWER_KEBAB = "LOWER_KEBAB"
    LOWER_SNAKE = "LOWER_SNAKE"
    LOWER = "LOWER"
    PASCAL = "PASCAL"


EXIT_SUCCESS = 0
EXIT_FAILURE = 1
SPEC_FILENAME = "enum.spec.json"
DEFAULT_BYTENUM_PKG = "enums/byteenum"
DEFAULT_APPERROR_PKG = "apperror"
ZERO_VARIANT_NAME = "Invalid"

_RE_TYPE_STR = re.compile(r"^\s*type\s+([A-Z][A-Za-z0-9_]*)\s+string\b", re.MULTILINE)
_RE_CONST_BLOCK = re.compile(r"const\s*\((.*?)\)", re.DOTALL)
_RE_CONST_ENTRY = re.compile(r'^\s*([A-Z][A-Za-z0-9_]*)(?:\s+[A-Za-z0-9_.]+)?\s*=\s*"([^"]*)"')
_RE_MOD_PATH = re.compile(r"^\s*module\s+(\S+)", re.MULTILINE)
_RE_CAMEL_BOUNDARY = re.compile(r"([a-z0-9])([A-Z])")
_RE_ACRONYM_BOUNDARY = re.compile(r"([A-Z]+)([A-Z][a-z])")


def _load_shared_writer():
    script_dir = str(Path(__file__).resolve().parent)
    if script_dir not in sys.path:
        sys.path.insert(0, script_dir)

    try:
        engine = import_module("02-shared-engine")
        if hasattr(engine, "write_file_lf"):
            return engine.write_file_lf
    except Exception:
        pass

    def _fallback_write_lf(path: Path, text: str) -> None:
        normalized = text.replace("\r\n", "\n").replace("\r", "\n")
        if normalized and not normalized.endswith("\n"):
            normalized += "\n"
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("w", encoding="utf-8", newline="\n") as handle:
            handle.write(normalized)

    return _fallback_write_lf


write_file_lf = _load_shared_writer()


@dataclass(frozen=True)
class EnumVariantItem:
    name: str
    wire: str
    human: str
    doc: str = ""


def parse_wire_style(raw: str) -> WireStyleType:
    key = raw.strip().lower().replace("-", "_")
    mapping = {
        "upper_snake": WireStyleType.UPPER_SNAKE,
        "lower_kebab": WireStyleType.LOWER_KEBAB,
        "lower_snake": WireStyleType.LOWER_SNAKE,
        "lower": WireStyleType.LOWER,
        "pascal": WireStyleType.PASCAL,
    }
    return mapping.get(key, WireStyleType.UPPER_SNAKE)


def to_pascal_ident(raw: str) -> str:
    tokens = re.split(r"[^A-Za-z0-9]+", raw.strip())
    parts = [tok[0].upper() + tok[1:] for tok in tokens if tok]
    ident = "".join(parts)
    if not ident:
        return "Value"
    if ident[0].isdigit():
        return f"V{ident}"
    return ident


def split_words(pascal: str) -> list[str]:
    step1 = _RE_ACRONYM_BOUNDARY.sub(r"\1_\2", pascal)
    step2 = _RE_CAMEL_BOUNDARY.sub(r"\1_\2", step1)
    return [part for part in re.split(r"[^A-Za-z0-9]+", step2) if part]


def format_wire_token(pascal: str, style: WireStyleType) -> str:
    words = split_words(pascal)
    if style == WireStyleType.UPPER_SNAKE:
        return "_".join(w.upper() for w in words)
    if style == WireStyleType.LOWER_KEBAB:
        return "-".join(w.lower() for w in words)
    if style == WireStyleType.LOWER_SNAKE:
        return "_".join(w.lower() for w in words)
    if style == WireStyleType.LOWER:
        return "".join(w.lower() for w in words)
    return pascal


def detect_go_module(start_path: Path) -> str:
    cur = start_path.resolve()
    if cur.is_file():
        cur = cur.parent

    for parent in [cur, *cur.parents]:
        gomod = parent / "go.mod"
        if gomod.is_file():
            content = gomod.read_text(encoding="utf-8", errors="replace")
            match = _RE_MOD_PATH.search(content)
            if match:
                return match.group(1).strip()

    return "github.com/karim-california/gitmap-v28/cli"


def normalize_package_name(base_name: str, explicit_pkg: str | None) -> str:
    if explicit_pkg and explicit_pkg.strip():
        return re.sub(r"[^a-z0-9]", "", explicit_pkg.strip().lower())
    low = re.sub(r"[^a-z0-9]", "", base_name.strip().lower())
    return low if low.endswith("type") else f"{low}type"


def parse_items_arg(raw_items: str, style: WireStyleType) -> list[EnumVariantItem]:
    items: list[EnumVariantItem] = []
    seen_names: set[str] = set()
    for token in raw_items.split(","):
        cleaned = token.strip()
        if not cleaned:
            continue
        if "=" in cleaned:
            left, wire = cleaned.split("=", 1)
            pascal = to_pascal_ident(left)
            wire_val = wire.strip()
        else:
            pascal = to_pascal_ident(cleaned)
            wire_val = format_wire_token(pascal, style)
        if pascal in (ZERO_VARIANT_NAME, "Unknown") and not wire_val:
            continue
        if pascal in seen_names:
            continue
        seen_names.add(pascal)
        items.append(EnumVariantItem(name=pascal, wire=wire_val, human=pascal, doc=f"represents {wire_val}"))
    return items


def parse_aliases_arg(raw_aliases: str | None) -> dict[str, str]:
    aliases: dict[str, str] = {}
    if not raw_aliases:
        return aliases
    for entry in raw_aliases.split(","):
        pair = entry.strip()
        if "=" not in pair:
            continue
        key, val = pair.split("=", 1)
        if key.strip() and val.strip():
            aliases[key.strip()] = to_pascal_ident(val)
    return aliases


def build_spec_dict(args: argparse.Namespace, target_dir: Path) -> dict[str, Any]:
    style = parse_wire_style(args.wire_style)
    items = parse_items_arg(args.items, style)
    if not items:
        raise ValueError("At least one non-zero enum item is required.")
    base_name = to_pascal_ident(args.name)
    type_name = base_name[:-4] if base_name.endswith("Type") and len(base_name) > 4 else base_name
    pkg = normalize_package_name(base_name, args.package)
    mod_path = detect_go_module(target_dir)
    return {
        "schemaVersion": 1,
        "typeName": type_name,
        "package": pkg,
        "module": mod_path,
        "byteenumImport": f"{mod_path}/{DEFAULT_BYTENUM_PKG}",
        "apperrorImport": f"{mod_path}/{DEFAULT_APPERROR_PKG}",
        "zeroValue": ZERO_VARIANT_NAME,
        "isSqlEnabled": not bool(args.no_sql),
        "variants": [
            {"name": it.name, "wire": it.wire, "human": it.human, "doc": it.doc}
            for it in items
        ],
        "aliases": parse_aliases_arg(args.aliases),
    }


def render_variant_go(spec: dict[str, Any]) -> str:
    pkg = spec["package"]
    type_name = spec["typeName"]
    zero = spec.get("zeroValue", ZERO_VARIANT_NAME)
    is_sql = bool(spec.get("isSqlEnabled", True))
    variants = spec["variants"]

    imports = []
    if is_sql:
        imports.append('\t"database/sql/driver"')
    imports.extend([
        "",
        f'\t"{spec["apperrorImport"]}"',
        f'\t"{spec["byteenumImport"]}"',
    ])
    import_block = "\n".join(line for line in imports if line != "" or len(imports) > 2)

    consts = [f"\t// {zero} is the zero value representing an unset {type_name}.", f"\t{zero} Variant = iota"]
    for v in variants:
        doc = v.get("doc") or f"represents {v['wire']}"
        consts.append(f"\t// {v['name']} {doc}.")
        consts.append(f"\t{v['name']}")

    predicates = [
        f"// Is{v['name']} reports whether v is {v['name']}.\nfunc (v Variant) Is{v['name']}() bool {{ return v == {v['name']} }}"
        for v in variants
    ]

    sql_methods = ""
    if is_sql:
        sql_methods = (
            "\n// Value implements driver.Valuer for SQLite persistence.\n"
            "func (v Variant) Value() (driver.Value, error) { return byteenum.SQLValue(v, enumSpec) }\n\n"
            "// Scan implements sql.Scanner for SQLite hydration.\n"
            "func (v *Variant) Scan(src any) error { return byteenum.SQLScan(v, src, enumSpec) }\n"
        )

    lines = [
        f"// Code generated by 03-ai-scripts/82-go-byte-enum-generator.py from {SPEC_FILENAME}; edit {SPEC_FILENAME} and re-run --regen.",
        f"// Package {pkg} provides the byte-backed {type_name} enum.",
        f"package {pkg}",
        "",
        "import (",
        import_block.lstrip("\n"),
        ")",
        "",
        f"// Variant identifies a strongly-typed {type_name} byte value.",
        "type Variant byte",
        "",
        "const (",
        "\n".join(consts),
        ")",
        "",
        "// String returns the canonical wire token for v.",
        "func (v Variant) String() string { return byteenum.String(v, enumSpec) }",
        "",
        "// Label returns the human-readable PascalCase label for v.",
        "func (v Variant) Label() string { return byteenum.Label(v, enumSpec) }",
        "",
        "// IsValid reports whether v is a defined non-zero Variant.",
        "func (v Variant) IsValid() bool { return byteenum.IsValid(v, enumSpec) }",
        "",
        f"// IsInvalid reports whether v is {zero} or out of range.",
        "func (v Variant) IsInvalid() bool { return !v.IsValid() }",
        "",
        "\n\n".join(predicates),
        "",
        "// IsOther reports whether v equals other.",
        "func (v Variant) IsOther(other Variant) bool { return v == other }",
        "",
        "// IsAnyOf reports whether v matches any candidate in targets.",
        "func (v Variant) IsAnyOf(targets ...Variant) bool {",
        "\tfor _, target := range targets {",
        "\t\tif v == target {",
        "\t\t\treturn true",
        "\t\t}",
        "\t}",
        "",
        "\treturn false",
        "}",
        "",
        "// MarshalJSON encodes v as its canonical wire string.",
        "func (v Variant) MarshalJSON() ([]byte, error) { return byteenum.MarshalJSON(v, enumSpec) }",
        "",
        "// UnmarshalJSON decodes a string, null, or numeric byte index into v.",
        "func (v *Variant) UnmarshalJSON(data []byte) error { return byteenum.UnmarshalJSON(v, data, enumSpec) }",
        sql_methods.rstrip("\n"),
        "// All returns every valid non-zero Variant in declaration order.",
        "func All() []Variant { return byteenum.All(enumSpec) }",
        "",
        "// Values returns all valid non-zero wire strings.",
        "func Values() []string { return byteenum.Values(enumSpec) }",
        "",
        "// ByIndex converts a numeric index to Variant.",
        "func ByIndex(idx int) (Variant, *apperror.AppError) { return byteenum.ByIndex(idx, enumSpec) }",
        "",
        "// Parse resolves raw case- and separator-insensitively into Variant.",
        "func Parse(raw string) (Variant, *apperror.AppError) { return byteenum.Parse(raw, enumSpec) }",
        "",
    ]
    return "\n".join(line for line in lines if line is not None)


def render_vars_go(spec: dict[str, Any]) -> str:
    pkg = spec["package"]
    zero = spec.get("zeroValue", ZERO_VARIANT_NAME)
    variants = spec["variants"]
    aliases = spec.get("aliases", {})

    wire_rows = [f'\t{zero}: "{zero}",']
    human_rows = [f'\t{zero}: "{zero}",']
    for v in variants:
        wire_rows.append(f'\t{v["name"]}: {json.dumps(v["wire"])},')
        human_rows.append(f'\t{v["name"]}: {json.dumps(v.get("human") or v["name"])},')

    alias_block = ""
    if aliases:
        pairs = ", ".join(f'{json.dumps(k)}: {val}' for k, val in sorted(aliases.items()))
        alias_block = f"\n\tAliases:    map[string]Variant{{{pairs}}},"

    return "\n".join([
        f"// Code generated by 03-ai-scripts/82-go-byte-enum-generator.py from {SPEC_FILENAME}; edit {SPEC_FILENAME} and re-run --regen.",
        f"package {pkg}",
        "",
        f'import "{spec["byteenumImport"]}"',
        "",
        "var variantLabels = [...]string{",
        "\n".join(wire_rows),
        "}",
        "",
        "var humanNames = [...]string{",
        "\n".join(human_rows),
        "}",
        "",
        "var enumSpec = byteenum.Compile(byteenum.Spec[Variant]{",
        f'\tTypeName:   {json.dumps(spec["typeName"])},',
        "\tLabels:     variantLabels[:],",
        "\tHumanNames: humanNames[:],",
        alias_block.lstrip("\n") if alias_block else "",
        "})",
        "",
    ]).replace("\n\n})", "\n})")


def render_variant_test_go(spec: dict[str, Any]) -> str:
    pkg = spec["package"]
    type_name = spec["typeName"]
    zero = spec.get("zeroValue", ZERO_VARIANT_NAME)
    first = spec["variants"][0]
    last = spec["variants"][-1]
    import_path = f'{spec["module"]}/cli/enums/{pkg}' if "/enums/" not in pkg else ""
    pkg_ref = pkg
    test_import = f'{spec["module"]}'
    # Resolve package import relative to go.mod when possible via module root
    sql_test = ""
    if bool(spec.get("isSqlEnabled", True)):
        sql_test = (
            f"\n\tval, sErr := {pkg_ref}.{first['name']}.Value()\n"
            f'\tif sErr != nil || val != {json.dumps(first["wire"])} {{\n'
            f'\t\tt.Fatalf("unexpected SQL Value: val=%v err=%v", val, sErr)\n\t}}\n'
            f"\tvar scanned {pkg_ref}.Variant\n"
            f"\tif scanErr := scanned.Scan(val); scanErr != nil || !scanned.Is{first['name']}() {{\n"
            f'\t\tt.Fatalf("unexpected SQL Scan: scanned=%v err=%v", scanned, scanErr)\n\t}}'
        )

    rel_import = spec.get("packageImport") or import_path or f"{test_import}/enums/{pkg}"
    return "\n".join([
        f"// Code generated by 03-ai-scripts/82-go-byte-enum-generator.py from {SPEC_FILENAME}.",
        f"package {pkg}_test",
        "",
        "import (",
        '\t"encoding/json"',
        '\t"testing"',
        "",
        f'\t"{rel_import}"',
        ")",
        "",
        f"func Test{type_name}ByteEnum(t *testing.T) {{",
        f"\tif {pkg_ref}.Variant(0) != {pkg_ref}.{zero} || {pkg_ref}.{zero}.IsValid() || !{pkg_ref}.{zero}.IsInvalid() {{",
        '\t\tt.Fatalf("expected zero value to be invalid")',
        "\t}",
        "",
        f"\tif len({pkg_ref}.All()) != len({pkg_ref}.Values()) || len({pkg_ref}.All()) != {len(spec['variants'])} {{",
        '\t\tt.Fatalf("unexpected All/Values count: %d", len(' + pkg_ref + ".All()))",
        "\t}",
        "",
        f'\tparsed, pErr := {pkg_ref}.Parse({json.dumps(first["wire"])})',
        f"\tif pErr != nil || !parsed.Is{first['name']}() || parsed.String() != {json.dumps(first['wire'])} {{",
        '\t\tt.Fatalf("unexpected Parse first variant: v=%v str=%s err=%v", parsed, parsed.String(), pErr)',
        "\t}",
        "",
        f'\thumanParsed, hErr := {pkg_ref}.Parse({json.dumps(last["human"])})',
        f"\tif hErr != nil || !humanParsed.Is{last['name']}() || !humanParsed.IsAnyOf({pkg_ref}.{first['name']}, {pkg_ref}.{last['name']}) {{",
        '\t\tt.Fatalf("unexpected Parse human variant: v=%v err=%v", humanParsed, hErr)',
        "\t}",
        "",
        f"\traw, mErr := json.Marshal(struct{{ V {pkg_ref}.Variant `json:\"v\"` }}{{V: {pkg_ref}.{first['name']}}})",
        f"\tif mErr != nil || string(raw) != `{{\"{'v'}\":{json.dumps(first['wire'])}}}` {{",
        '\t\tt.Fatalf("unexpected MarshalJSON: %s err=%v", string(raw), mErr)',
        "\t}",
        "",
        f"\tvar out struct{{ V {pkg_ref}.Variant `json:\"v\"` }}",
        "\tif uErr := json.Unmarshal(raw, &out); uErr != nil || !out.V.IsOther(" + f"{pkg_ref}.{first['name']}) {{",
        '\t\tt.Fatalf("unexpected UnmarshalJSON: v=%v err=%v", out.V, uErr)',
        "\t}",
        "",
        f"\tif _, bErr := {pkg_ref}.ByIndex(250); bErr == nil {{",
        '\t\tt.Fatalf("expected out-of-range ByIndex error")',
        "\t}",
        sql_test.lstrip("\n"),
        "}",
        "",
    ])


def compute_package_import(target_dir: Path, mod_path: str) -> str:
    resolved = target_dir.resolve()
    for parent in [resolved, *resolved.parents]:
        if (parent / "go.mod").is_file():
            rel = resolved.relative_to(parent).as_posix()
            return mod_path if rel == "." else f"{mod_path}/{rel}"
    return f"{mod_path}/enums/{resolved.name}"


def write_generated_package(spec: dict[str, Any], target_dir: Path, is_dry_run: bool, is_overwrite: bool) -> list[Path]:
    spec_with_imp = dict(spec)
    spec_with_imp["packageImport"] = compute_package_import(target_dir, spec["module"])

    outputs = {
        target_dir / SPEC_FILENAME: json.dumps(spec_with_imp, indent=2) + "\n",
        target_dir / "variant.go": render_variant_go(spec_with_imp),
        target_dir / "vars.go": render_vars_go(spec_with_imp),
        target_dir / "variant_test.go": render_variant_test_go(spec_with_imp),
    }
    if is_dry_run:
        for path, body in outputs.items():
            print(f"[DRY-RUN] {path.as_posix()} ({len(body.splitlines())} lines)")
        return list(outputs.keys())

    for path, body in outputs.items():
        if path.exists() and not is_overwrite and path.name != SPEC_FILENAME:
            raise FileExistsError(f"Refusing to overwrite existing file without --overwrite: {path}")
        write_file_lf(path, body)
        print(f"[GENERATED] {path.as_posix()} ({len(body.splitlines())} lines)")
    return list(outputs.keys())


def scan_string_enums(root_dir: Path, is_json: bool) -> int:
    findings: list[dict[str, Any]] = []
    by_pkg: dict[str, int] = {}
    for go_file in sorted(root_dir.rglob("*.go")):
        posix = go_file.as_posix()
        if "/vendor/" in posix or "/.git/" in posix or posix.endswith("_test.go"):
            continue
        text = go_file.read_text(encoding="utf-8", errors="replace")
        matches = _RE_TYPE_STR.findall(text)
        if not matches:
            continue
        pkg_key = go_file.parent.as_posix()
        by_pkg[pkg_key] = by_pkg.get(pkg_key, 0) + len(matches)
        for type_name in matches:
            findings.append({"file": posix, "packageDir": pkg_key, "typeName": type_name})

    payload = {
        "root": root_dir.as_posix(),
        "totalStringEnums": len(findings),
        "packageCount": len(by_pkg),
        "packages": dict(sorted(by_pkg.items(), key=lambda kv: (-kv[1], kv[0]))),
        "enums": findings,
    }
    if is_json:
        print(json.dumps(payload, indent=2))
        return EXIT_SUCCESS

    print(f"Found {len(findings)} Go string enums across {len(by_pkg)} packages under {root_dir.as_posix()}:")
    for f in findings:
        print(f"  - {f['typeName']:<28} {f['file']}")
    return EXIT_SUCCESS


def strip_enum_prefix(const_name: str, type_name: str) -> str:
    base = type_name[:-4] if type_name.endswith("Type") else type_name
    candidates = [
        type_name,
        base,
        re.sub(r"Database$", "DB", base),
        "".join(ch for ch in base if ch.isupper()) + "Type",
    ]
    for prefix in sorted(candidates, key=len, reverse=True):
        if prefix and const_name.startswith(prefix) and len(const_name) > len(prefix):
            return to_pascal_ident(const_name[len(prefix):])
    return to_pascal_ident(const_name)


def parse_existing_go_enum(go_file: Path, requested_type: str | None) -> tuple[str, list[EnumVariantItem]]:
    text = go_file.read_text(encoding="utf-8", errors="replace")
    types_found = _RE_TYPE_STR.findall(text)
    if not types_found:
        raise ValueError(f"No `type <Name> string` declaration found in {go_file.as_posix()}")

    chosen_type = requested_type if requested_type and requested_type in types_found else types_found[0]
    items: list[EnumVariantItem] = []
    seen: set[str] = set()
    for block in _RE_CONST_BLOCK.findall(text):
        for line in block.splitlines():
            match = _RE_CONST_ENTRY.match(line)
            if not match:
                continue
            const_name, wire = match.group(1), match.group(2)
            if wire == "" or const_name.endswith(("Invalid", "Unknown")):
                continue
            short_name = strip_enum_prefix(const_name, chosen_type)
            if short_name in seen:
                continue
            seen.add(short_name)
            items.append(EnumVariantItem(name=short_name, wire=wire, human=short_name, doc=f"converted from {const_name}"))
    if not items:
        raise ValueError(f"No non-empty string const variants parsed for {chosen_type} in {go_file.as_posix()}")
    return chosen_type, items


def run_regen(target: Path, is_dry_run: bool) -> int:
    spec_file = target / SPEC_FILENAME if target.is_dir() else target
    if not spec_file.is_file():
        raise FileNotFoundError(f"Missing {SPEC_FILENAME} at {spec_file.as_posix()}")
    spec = json.loads(spec_file.read_text(encoding="utf-8"))
    write_generated_package(spec, spec_file.parent, is_dry_run=is_dry_run, is_overwrite=True)
    return EXIT_SUCCESS


def run_regen_all(root_dir: Path, is_dry_run: bool) -> int:
    specs = sorted(root_dir.rglob(SPEC_FILENAME))
    if not specs:
        print(f"No {SPEC_FILENAME} manifests found under {root_dir.as_posix()}")
        return EXIT_SUCCESS
    for spec_file in specs:
        run_regen(spec_file, is_dry_run=is_dry_run)
    return EXIT_SUCCESS


def build_arg_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Generate and regenerate Go byteenum packages cleanly.")
    p.add_argument("--name", help="Enum base name (e.g. ConsolidateActionType)")
    p.add_argument("--items", help="Comma-separated items, optionally Name=WIRE_VALUE")
    p.add_argument("--package", help="Explicit Go package name (defaults to lowercase *type)")
    p.add_argument("--out", help="Output package directory (defaults to cli/enums/<pkg>)")
    p.add_argument("--wire-style", default="upper_snake", help="upper_snake | lower_kebab | lower_snake | lower | pascal")
    p.add_argument("--aliases", help="Optional comma-separated parse aliases (e.g. ok=Success)")
    p.add_argument("--no-sql", action="store_true", help="Omit database/sql Value/Scan methods")
    p.add_argument("--regen", help="Regenerate package from <dir>/enum.spec.json")
    p.add_argument("--regen-all", help="Recursively regenerate all packages containing enum.spec.json")
    p.add_argument("--scan", help="Scan Go tree for string-backed enums awaiting conversion")
    p.add_argument("--from-go", help="Convert an existing Go file containing `type X string` + consts")
    p.add_argument("--type", help="Specific type name when converting via --from-go")
    p.add_argument("--json", action="store_true", help="Emit JSON output in --scan mode")
    p.add_argument("--dry-run", action="store_true", help="Preview without writing files")
    p.add_argument("--overwrite", action="store_true", help="Overwrite existing Go files")
    return p


def main() -> int:
    args = build_arg_parser().parse_args()
    if args.scan:
        return scan_string_enums(Path(args.scan), is_json=bool(args.json))
    if args.regen:
        return run_regen(Path(args.regen), is_dry_run=bool(args.dry_run))
    if args.regen_all:
        return run_regen_all(Path(args.regen_all), is_dry_run=bool(args.dry_run))
    if args.from_go:
        chosen_type, parsed_items = parse_existing_go_enum(Path(args.from_go), args.type)
        args.name = chosen_type
        args.items = ",".join(f"{it.name}={it.wire}" for it in parsed_items)
    if not args.name or not args.items:
        raise ValueError("Provide --scan, --regen, --regen-all, --from-go, or both --name and --items.")

    pkg = normalize_package_name(to_pascal_ident(args.name), args.package)
    out_dir = Path(args.out) if args.out else Path("cli/enums") / pkg
    spec = build_spec_dict(args, out_dir)
    write_generated_package(spec, out_dir, is_dry_run=bool(args.dry_run), is_overwrite=bool(args.overwrite))
    return EXIT_SUCCESS


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as exc:
        print(f"[ERROR] {exc}", file=sys.stderr)
        sys.exit(EXIT_FAILURE)
