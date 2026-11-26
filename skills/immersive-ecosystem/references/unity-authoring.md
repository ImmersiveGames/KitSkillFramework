# Unity Editor authoring and automation

Use this reference when creating or repairing scenes, prefabs, ScriptableObjects, or component references in a Unity consumer project.

## Discover before choosing a tool

1. Establish the resolved package version from the project's lock/cache and inspect documentation shipped by that exact package version.
2. Search the installed package's Editor code for `MenuItem`, `CustomEditor`, creator/apply/rebuild utilities, validators, and serialized authoring fields. Read the implementation, not only menu labels. Record whether each surface creates, validates, repairs, or materializes objects; note maturity labels and side effects such as dirtying/saving assets.
3. Check examples and ADRs for intended ownership and ordering. Treat samples as evidence, not as a substitute for the installed contracts.
4. Compare the existing composition with the expected composition before invoking any `Create` command. A creator may always add a new root and may intentionally create only a shell.

## Default for gameplay and consumer integration

For a one-off gameplay change or consumer integration, edit the owning runtime code and serialized scene, prefab, ScriptableObject, or other assets directly, then validate in Unity Editor. Reuse installed public contracts. Do not add a menu, builder, wizard, setup command, or project-specific Editor script merely to perform that change or to make its authoring repeatable.

Editor tooling is appropriate for QA fixtures, certification scenarios, composition verification, repeatable tests, evidence collection, or diagnosis when that need is concrete and scoped. A multi-asset change alone does not justify a tool. Keep QA tooling in the QA boundary and do not make QA preflight an unrelated prerequisite for gameplay integration.

If direct editing is unsafe or technically infeasible, first identify the specific limitation and affected serialized references (including GUID/fileID risks), then propose the smallest alternative and request approval before adding tooling. Editor automation is not an automatic fallback.

## Select the smallest safe authoring surface

| Option | Use when | Safety condition |
| --- | --- | --- |
| Existing menu/custom Inspector | An existing supported surface is the right product operation for the requested authoring intent | Understand whether it creates, validates, or rebuilds; never repeat a non-idempotent Create operation to “ensure” state |
| Temporary project-specific Editor script | A concrete QA, certification, test, evidence, or diagnostic need requires repeatable Editor execution; for gameplay/integration, only after the direct-edit limitation is demonstrated and approval is obtained | Keep it in the consumer project, narrowly scoped, preflight only relevant targets, use public Editor APIs, and make repeat runs safe |
| Reusable Editor tool | The same authoring operation is needed by multiple projects and its ownership/API are established | Require demonstrated reuse and an ADR/design review; do not build a generic automation framework for one project |

Avoid brittle text replacement of scene/prefab YAML. Do not use broad hierarchy/name searches as runtime architecture or to guess identity. A one-time migration tool may use a human-provided object/asset selection or a narrowly validated locator, then verify component type, ownership, cardinality, and references before writing.

## Safe write protocol

Before changes, record Git status, target asset paths/GUIDs, scene/prefab state, package version, and existing references. Preserve unrelated dirty state. Establish required intent first (such as the intended Slot/Profile, input actions/map, Actor/visual choice, and camera behavior) wherever the composition needs it. If a decision or asset identity is required but unresolved, stop before creating a partial composition and report the exact gate; continue independent read-only inspection meanwhile.

For scripts, prefer `SerializedObject`/`SerializedProperty` for serialized references, `Undo` for object/component changes, `PrefabUtility` for prefab contents and overrides, `EditorSceneManager` for scene operations, and `AssetDatabase` for asset creation/lookup. Do not mutate Framework package source to solve consumer authoring.

Preflight the whole operation before the first write. Reuse valid objects/assets; create only missing items; repair only explicitly authorized, invalid references. Enforce expected cardinality (for example, exactly one canonical declaration), same-object or hierarchy ownership constraints, and explicit reference provenance. Do not duplicate components or occurrences. Do not regenerate GUIDs or remove unknown serialized fields. Scope modifications to the named targets and abort on ambiguity.

Make automation idempotent: a second run must reuse the same composition and references without adding objects/components or changing unrelated serialized data. Provide a clear result per target (reused, created, repaired, skipped, failed), with diagnostics. Validation utilities can write status fields or dirty assets; inspect their code and account for those changes rather than treating validation as a pure read.

## Evidence and completion

Run static checks separately from Editor validators: an API on an Editor assembly requires Unity Editor execution and is not a static check. Invoke the package's authoring validators only when execution is authorized. Record validator name, target, result, and whether it changed serialized state. After validators, inspect Git status/diff and save only explicitly authorized targets; validation status fields can themselves be serialized changes. In a disposable scene/project authorized for execution, prove both creation from an absent composition and a no-op second run; compare object/component counts and serialized references before and after. Restore/discard only the disposable environment through its supported mechanism.

When Unity execution is prohibited or unavailable, do not claim Editor execution, idempotence, import, compile, or runtime success. Report the exact manual Editor steps and mark those results pending. Separate static inspection from Unity Tested, Integrated, and Validated evidence.

## Versioned serialized contracts and validator parity

A type name does not identify its current serialized schema. Before creating or repairing a `GameApplication`, Route, Activity, Persistent Content, or Player composition:

1. Resolve the consumer's exact package version and source revision; inspect the corresponding public type, serialized fields, authoring UI, bootstrap path, and validators. Compare a sample's package version before reusing it.
2. Record which gates are unconditional, conditional, authoring-only, and runtime-only, including the branch condition and exact required reference/value. A subsystem can be skipped at runtime and still fail an unconditional authoring validator.
3. Use the installed authoring workflow for new assets. Use migration only for an existing legacy asset that the installed migration contract accepts. Do not run migration to compensate for a generator writing the wrong field.
4. After saving, independently reload the asset and verify canonical serialized fields and references. Run the Framework's real public/Inspector validator when available; custom postflight is equivalent only if its checks are demonstrably the same. Otherwise label it scoped postflight and leave Inspector validation pending.
5. Verify API namespaces, overloads, Unity Editor method names, enum-vs-object property writes, and assembly references against installed source and the project's Unity API. Compilation errors are evidence that the proposed usage is unsupported by the current compile surface, not evidence that an installed API exists.

IF-ADR-045 demonstrates why this check is version-specific: the tagged Framework `1.1.0-preview.6` `PersistentContentComposition` serialized `containerScene` as a `UnityEngine.Object`; `.7` stores authoritative `scenePath` and `sceneName` strings and retains `containerScene` as a deprecated migration/compatibility field. New `.7` assets must write path/name directly and must not leave a populated legacy reference that triggers the migration warning. Existing legacy assets should use the explicit `.7` migration workflow. Do not impose the `.7` schema on a `.6` consumer. This comparison is specific to IF-ADR-045; inspect installed source for every other contract.

For a bootstrap with Player absent, explicitly verify the real Camera Session gate and its condition. In Framework versions whose `CameraSessionConfiguration.TryValidate` requires an explicit Camera Output prefab, disabling Player Session does not satisfy that Camera Session prerequisite. This can be a technical bootstrap output without a Player assignment or gameplay camera; use the exact minimal composition accepted by the installed validator. Likewise, choose a non-`Unspecified` Actor Selection Duplicate Policy only when the installed GameApplication validator requires it, and select its value from the consumer's intended multiplayer policy rather than generalizing one project's choice.
