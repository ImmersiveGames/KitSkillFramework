# Consumer logging

Use when adding or changing application, gameplay, integration, or diagnostic log emission in a Unity consumer.

## Resolve the available contract first

Complete the skill's package discovery first, including transitive packages and the effective installed content. When `com.immersive.logging` is installed, read its `README.md` and `Documentation~/Logging-Boundary.md` from that resolved installation. Do not use another checkout or version as API authority.

## Default when Immersive Logging is installed

Use the installed package's public logging API for consumer log emission. For Unity composition, follow the consumer guidance in that resolved version's README and Logging Boundary; use only APIs evidenced as public in the installed docs/source. Use its levels and policies for filterable diagnostics. Configure the consumer-owned asset's minimum level and namespace/type rules as documented, and verify the installed rule-matching semantics before relying on owner namespace or log category.

Inspect the consumer's existing configuration and ownership, then reuse its assigned `LoggingConfigAsset` or existing logger composition. Do not introduce `UnityEngine.Debug.Log`, `UnityEngine.Debug.LogWarning`, or `UnityEngine.Debug.LogError` as the standard alternative when the package is available. Do not add a hidden configuration fallback, singleton, service locator, or global logging bootstrap.

Do not use `FrameworkLogger` from consumer code. It is an internal Framework adapter, not a public consumer contract.

## When the package is absent or unusable

Do not reference APIs that are not installed, install a package automatically, or invent a replacement logging infrastructure. Reuse an existing consumer-owned logger if one is available. If none exists, state why the canonical package is absent or cannot be referenced and why the task does not justify adding it; only then may a narrowly scoped Unity logging call be used as an explicit exception. If structured or filterable logging is a requirement, identify the dependency/API gap and resolve it within the authorized package scope before implementing against it.

Any exception while `com.immersive.logging` is installed must name the concrete technical constraint and its scope. Do not silently switch to Unity static logging.
