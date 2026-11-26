# Package ownership map

This file records stable ownership boundaries, not an installation snapshot, dependency lock, API catalog or compatibility guarantee. Discover the packages and versions used by the current Unity project from its manifest, lock and resolved package directories. Read each installed `package.json` and documentation before relying on a contract.

| Package family | Architectural owner |
|---|---|
| `com.immersive.framework` | Framework-specific application, gameplay-flow and player-facing capabilities. Its installed `Documentation~/README.md` is the capability index and source for current domain ownership. |
| `com.immersive.foundation` | Generic framework-independent primitives. It does not own game or Framework lifecycle. |
| `com.immersive.logging` | Logging contracts and explicitly configured sinks/adapters. It does not bootstrap the Framework. |
| `com.immersive.audio` | Audio capabilities and their explicitly authored runtime ownership. |
| `com.immersive.pooling` | Generic pooling capabilities and their explicitly authored runtime ownership. |

The installed packages may add, remove, split or transfer capabilities. The package's own installed documentation, public API classification and source take precedence over this high-level boundary map. A package appearing in the manifest does not prove that every optional feature is configured or usable in the consumer.

The consumer may reference a technical package directly when its installed contract and dependency direction permit it. Do not infer exact dependencies, API names, Unity/package versions, or feature maturity from this map.
