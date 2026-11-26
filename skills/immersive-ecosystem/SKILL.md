---
name: immersive-ecosystem
description: Use when building, reviewing, or integrating a Unity game that consumes Immersive Games packages, including public API selection, boot, scene or prefab authoring, lifecycle, Player/Input/Camera, logging, and consumer validation.
---

# Using Immersive packages in a Unity game

Use this entry for the **game consuming the Framework**, not to change the Framework itself. The game owns its rules, content, and integration; the resolved packages own the contracts they publish.

## 1. Route the task and establish the baseline

Follow the kit's [shared routing and package-resolution procedure](../framework-improvement/references/owner-package-resolution.md#escolher-o-repositório-proprietário). The starting workspace is not necessarily the owner or test project. Follow the owning repository's instructions. For changes to the Framework itself, use the applicable Framework kit entry in a separate authorized scope. For certification owned by QAFramework, use its certification skills and its own baseline.

Before advising on APIs or serialized fields, verify the consumer's Unity version, manifest, lockfile, and effective content and package metadata for every relevant direct or transitive Immersive dependency. The [package ownership map](references/dependency-map.md) is a starting point, not a version or API catalog. For an optional read-only inventory on Windows, invoke the bundled script through PowerShell: & ./scripts/Inspect-ImmersivePackages.ps1 -ProjectRoot <consumer-root>. Its output does not verify effective source directories. If the effective content cannot be verified or disagrees with the lock, stop only the API-dependent work; do not update dependencies or substitute another checkout.

## 2. Select the public contract and compose the game

- Follow [public API selection](references/api-selection.md). Use the documentation and source in the resolved package, not main, a different release, or another game's examples. For Framework, start at its installed Documentation~/README.md when present; for other packages, use installed documentation or README. Verify API maturity, ownership, lifetime, prerequisites, and serialization. Public C# visibility alone is not a supported consumer contract.
- For GameApplication and startup, [trace the boot gates](references/application-boot.md) in the resolved version. Separate serialized values from code defaults, Inspector readiness from runtime prerequisites, and conditional gates from always-required gates.
- For scenes, prefabs, and assets, use [Unity authoring](references/unity-authoring.md); for a scene-supplied Local Player, use [Scene-Provided Player](references/scene-provided-player.md). Inspect existing composition and use installed authoring surfaces. Do not duplicate the Framework's lifecycle, player/input, camera, pause, reset, or persistence authority to work around a package contract.
- For diagnostics emitted by the game, follow [consumer logging](references/logging.md). Technical packages remain owners of their own capabilities; do not extend a game's integration into unauthorized package changes.
- If a required public contract is missing, report the owning package and the verified gap. Keep any proposal to change the package separate from the game task.

## 3. Report what was verified

Use the [validation contract](references/validation.md). Report the game and effective package source/version/revision, documentation or symbols used, composition owner, and what was actually verified. Keep static checks, Editor validation, Play Mode, and integration evidence distinct. Respect the user's scope and execution permissions; generating a Player build requires express authorization.
