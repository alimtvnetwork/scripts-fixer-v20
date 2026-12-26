# AI Merge Hunk Packet: `24-threat-model.md`

Preserve target-specific lines and incorporate upstream GitMap rules.

## Upstream Lines Absent Locally
```diff
+ | **OQ-12-1** — Separate `RefreshToken` cookie + rotation | [`12-jwt-delivery-contract.md` §11.3](./13-jwt-delivery-contract.md) — *Future-work catalog* | Token-theft window, sign-out-everywhere, refresh-replay attack tree, cross-origin isolation assumptions. |
+ - [`12-jwt-delivery-contract.md` §11.1 / §11.3](./13-jwt-delivery-contract.md)
+ | OQ-12-1 / OQ-12-2 dispositions | [`12-jwt-delivery-contract.md` §11](./13-jwt-delivery-contract.md) |
+ | Tunable constants (cap prerequisite) | [`15-tunable-constants.md`](./16-tunable-constants.md) |
+ | Error codes (allocation prerequisite) | [`13-error-codes.md`](./14-error-codes.md) |
```
