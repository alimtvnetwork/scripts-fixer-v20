# AI Merge Hunk Packet: `04-pluggable-applogger-architecture.md`

Preserve target-specific lines and incorporate upstream GitMap rules.

## Upstream Lines Absent Locally
```diff
+ # Specification: `applogger` Pluggable Logger, Driver Registry & `Chainer` Architecture
+ - **Version:** `4.0.0`
+ - **Status:** `Active (Production-Ready)`
+ - **Package:** `04-code/golang/pkg/applogger`
+ - **Reference Implementations:** [`types.go`](../../../../../04-code/golang/pkg/applogger/types.go), [`interfaces.go`](../../../../../04-code/golang/pkg/applogger/interfaces.go), [`registry.go`](../../../../../04-code/golang/pkg/applogger/registry.go), [`chain.go`](../../../../../04-code/golang/pkg/applogger/chain.go), [`zap_bridge.go`](../../../../../04-code/golang/pkg/applogger/zap_bridge.go), [`sqlite_repository.go`](../../../../../04-code/golang/pkg/applogger/sqlite_repository.go)
+ Logging topologies vary across local CLI workflows, automated test harnesses, SQLite Split-DB audit ledgers, and high-throughput production services:
+ - **Zero Bare `error` Sovereignty:** Every sink, repository, logger, and chain lifecycle contract returns `*appfault.AppError` or centralized `result.Wrap[T]` aliases (`LoggerResult`, `ChainerResult`, `SinkResult`, `FileSinkResult`, `SqliteSinkResult`, `DriverTypeResult`) defined in `types.go`.
+ - **Fluent Options & Builder Ergonomics:** Callers configure loggers via functional `OptionFunc` helpers (`applogger.New(WithMinLevel(...), WithFilePath(...))`) or fluent `NewConfigBuilder()`.
+ - **Open-Closed Driver Registry:** `RegisterDriver` and `RegisterNamedDriver` allow external packages (`otlp`, `loki`, `syslog`, `ringbuffer`) to register `SinkFactoryFunc` builders without modifying `config.go`.
+ - **Multi-Logger `Chainer` Fan-Out:** `NewChain(loggers ...Logger)` composes arbitrary `Logger` instances with per-node `minLevel` thresholds and `EntryFilterFunc` predicates, capturing caller frames once and merging `Sync()` / `Close()` faults losslessly via `appfault.Merge`.
+ ## 2. Architecture Topology & `AppLog` Schema
+ ```mermaid
+ flowchart TD
+     Caller["Application / CLI / Service Caller"] --> Factory["New(opts...) / NewConfigBuilder()"]
+     Factory --> Registry["ResolveDriverSink (Thread-Safe Map Registry)"]
+     Registry --> Console["ConsoleSink (Text / JSON)"]
+     Registry --> File["FileSink (fileutil.OpenFile)"]
+     Registry --> Sqlite["SqliteSink -> LogRepositorier (AppLog)"]
+     Registry --> Slog["SlogSink (log/slog Handler)"]
+     Registry --> Zap["ZapAdapter + NewZapBridge"]
+     Registry --> Memory["MemorySink / NoopSink / CompositeSink"]
+     Caller --> Chainer["NewChain(loggers...) -> Chainer"]
+     Chainer --> FanOut["Single-Caller Filtered Multi-Logger Fan-Out"]
+     FanOut --> Merge["Sync() / Close() -> appfault.Merge (*appfault.AppError)"]
+ ```mermaid
+ erDiagram
+     AppLog {
+         INTEGER AppLogId PK
+         TEXT CreatedAt
+         TEXT Level
+         TEXT Message
+         TEXT Caller
+         TEXT FieldsJson
+         TEXT StackTrace
+     }
+ ## 3. Centralized Domain Types & Result Envelopes (`types.go`)
+ All generic `result.Wrap[T]` instantiations, callback signatures, and compatibility aliases live in [`types.go`](../../../../../04-code/golang/pkg/applogger/types.go):
+ 	"coding-guidelines/common/pkg/enum/logleveltype"
+ 	"coding-guidelines/common/pkg/result"
+ type (
+ 	LogLevel = logleveltype.Variant
+ 	LogEntry struct {
+ 		Timestamp string              `json:"timestamp,omitempty" yaml:"timestamp,omitempty"`
+ 		Level     LogLevel            `json:"level,omitempty" yaml:"level,omitempty"`
+ 		Message   string              `json:"message,omitempty" yaml:"message,omitempty"`
+ 		Fields    appfault.ContextMap `json:"fields,omitempty" yaml:"fields,omitempty"`
+ 		Caller    string              `json:"caller,omitempty" yaml:"caller,omitempty"`
+ 		Stack     string              `json:"stack,omitempty" yaml:"stack,omitempty"`
+ 	}
+ 	LoggerResult     = result.Wrap[Logger]
+ 	ChainerResult    = result.Wrap[Chainer]
+ 	SinkResult       = result.Wrap[SinkWriter]
+ 	FileSinkResult   = result.Wrap[*FileSink]
+ 	SqliteSinkResult = result.Wrap[*SqliteSink]
+ 	DriverTypeResult = result.Wrap[DriverType]
+ 	OptionFunc      func(cfg *Config)
+ 	EntryFormatter  func(entry LogEntry) string
+ 	EntryFilterFunc func(entry LogEntry) bool
+ 	FaultHookFunc   func(err *appfault.AppError)
+ 	SinkFactoryFunc func(cfg Config) SinkResult
+ 	LogSink     = SinkWriter
+ 	LogSinker   = SinkWriter
+ 	LoggerChain = Chainer
+ ## 4. Sovereign `-er` Interface Contracts (`interfaces.go`)
+ Every Go interface in `applogger` adheres to the `-er` naming rule enforced by `linter-scripts/check-interface-naming.py` and returns `*appfault.AppError` instead of bare `error`:
+ type (
+ 	SinkWriter interface {
+ 		WriteEntry(entry LogEntry) *appfault.AppError
+ 		Sync() *appfault.AppError
+ 		Close() *appfault.AppError
+ 	}
+ 	Logger interface {
+ 		Debug(args ...any) Logger
+ 		Info(args ...any) Logger
+ 		Warn(args ...any) Logger
+ 		Error(args ...any) Logger
+ 		Fatal(args ...any) Logger
+ 		Debugf(format string, args ...any) Logger
+ 		Infof(format string, args ...any) Logger
+ 		Warnf(format string, args ...any) Logger
+ 		Errorf(format string, args ...any) Logger
+ 		Fatalf(format string, args ...any) Logger
+ 		LogEntry(entry LogEntry) Logger
+ 		LogError(err *appfault.AppError) Logger
+ 		LogFaults(faults *appfaults.Collection) Logger
+ 		WithField(key string, val any) Logger
+ 		WithContext(key string, val any) Logger
+ 		WithFields(fields map[string]any) Logger
+ 		WithOp(op string) Logger
+ 		WithComponent(component string) Logger
+ 		WithFault(err *appfault.AppError) Logger
+ 		WithLevel(minLevel LogLevel) Logger
+ 		Clone() Logger
+ 		Level() LogLevel
+ 		IsLevelEnabled(lvl LogLevel) bool
+ 		Sync() *appfault.AppError
+ 		Close() *appfault.AppError
+ 	}
+ 	Chainer interface {
+ 		Logger
+ 		Add(logger Logger) Chainer
+ 		AddAll(loggers ...Logger) Chainer
+ 		AddWithMinLevel(logger Logger, minLevel LogLevel) Chainer
+ 		AddWithFilter(logger Logger, filter EntryFilterFunc) Chainer
+ 		WithFilter(filter EntryFilterFunc) Chainer
+ 		Len() int
+ 		Loggers() []Logger
+ 	}
+ 	LogRepositorier interface {
+ 		InitSchema() *appfault.AppError
+ 		InsertEntry(entry LogEntry) *appfault.AppError
+ 		Close() *appfault.AppError
+ 	}
+ ## 5. `DriverType` Enum & Pluggable Driver Registry
+ ### 5.1 `DriverType` (`byte` + `iota` Sentinel)
+ `DriverInvalid DriverType = 0` prevents uninitialized configs from silently masquerading as valid drivers:
+ - `DriverInvalid` (`0`)
+ - `DriverConsole`, `DriverJson`, `DriverFile`, `DriverSqlite`, `DriverSlog`, `DriverZap`, `DriverMemory`, `DriverNoop`, `DriverComposite`, `DriverCustom`
+ - Methods & utilities: `Name()`, `String()`, `IsValid()`, `IsInvalid()`, `All()`, `Values()`, `AllDriverTypes()`, `DriverTypeValues()`, `ParseDriverType(raw string) DriverTypeResult`, `MarshalJSON()`, and `UnmarshalJSON()`.
+ ### 5.2 Built-In Sinks, `LogRepositorier` & `NewZapBridge`
+ | Component | Responsibility | Error Sovereignty |
+ | :--- | :--- | :--- |
+ | **`ConsoleSink`** | Writes formatted text or JSON (`IsJsonFormat`) to `io.Writer` using `appfault.Newline`. | Wraps serialization/write faults via `appfault.Wrap`. |
+ | **`FileSink`** | Opens append-only log files via `fileutil.OpenFile` (`FileSinkResult`). | Includes target `filePath` in all `WriteEntry`/`Sync`/`Close` faults. |
+ | **`SqliteLogRepository` & `SqliteSink`** | Encapsulates all `AppLog` DDL and parameterized `INSERT` statements behind `LogRepositorier`. | Zero raw SQL in `SqliteSink`; zero ignored `json.Marshal` or `db.Exec` errors. |
+ | **`SlogSink`** | Bridges `LogEntry` fields, caller, and stack into Go `log/slog.Handler`. | Wraps handler errors with `errtype.IO`. |
+ | **`ZapAdapter` & `NewZapBridge`** | `ZapLogger.Sync()` returns `*appfault.AppError`; `NewZapBridge` / `WithExternalZap` wraps external `Sync() error` at first contact. | Eliminates bare `error` and banned `Interface` suffixes. |
+ | **`MemorySink` & `NoopSink`** | Bounded thread-safe capture (`Entries()`, `Reset()`) for deterministic tests and zero-op silent logging. | Nil-safe and allocation-controlled. |
+ | **`CompositeSink`** | Broadcasts entries to multiple `SinkWriter` targets. | Aggregates all `WriteEntry`/`Sync`/`Close` faults via `appfault.Merge`. |
+ ## 6. Fluent Construction, Context Propagation & Multi-Logger `Chainer`
+ ### 6.1 Functional Options & `ConfigBuilder`
+ loggerRes := applogger.New(
+ 	applogger.WithMinLevel(applogger.LevelDebug),
+ 	applogger.WithFilePath("logs/service.log"),
+ 	applogger.WithStackTraceEnabled(),
+ 	applogger.WithFaultHook(func(err *appfault.AppError) {
+ 		// Handle sink write failure without swallowing
+ 	}),
+ ### 6.2 `ContextKeyType` Propagation
+ `ContextKeyType` (`byte` enum: `RequestIdKey`, `TraceIdKey`, `UserIdKey`, `OperationKey`, `ComponentKey`) pairs with `WithContextValue(ctx, key, val)` and `FromContext(ctx, logger)` to enrich child loggers immutably without mutating parent instances.
+ ### 6.3 Multi-Logger `Chainer` (`NewChain`)
+ chain := applogger.NewChain(consoleInfoLogger, fileDebugLogger).
+ 	AddWithMinLevel(sqliteAuditLogger, applogger.LevelError).
+ 	WithFilter(func(entry applogger.LogEntry) bool {
+ 		return entry.Message != ""
+ 	})
+ chain.WithComponent("sync-engine").Info("mirror completed")
+ syncFault := chain.Sync()   // *appfault.AppError merged across all child loggers
+ closeFault := chain.Close() // preserves FirstErrorStackTrace, LoopCount & StackTraceHistory
```
