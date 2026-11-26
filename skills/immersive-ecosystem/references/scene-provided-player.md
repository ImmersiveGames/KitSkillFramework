# Scene-Provided Local Player authoring

Use for a consumer scene that supplies the local Player occurrence while the Framework owns session participation, admission, input gating, and camera assignment according to the installed contracts.

## Discover this version's contracts

Start with the project's resolved Framework version. Read its Player Usage guide, relevant ADRs, public Runtime authoring types, Editor creator/custom editors, and validators. Confirm maturity and exact fields/methods in source. Do not carry type names, fields, status values, GUIDs, or serialized assumptions forward from another version or project.

Locate and classify each tool as shell creator, validator, repair/materialize operation, or runtime resolver. A shell creator may be non-idempotent and deliberately omit game-specific Actor, Slot/Profile, Input actions, Camera Subject, Output/Rig, or visual content. Use it only when preflight proves the composition is absent. A validator may persist status/diagnostic data and mark its target dirty.

## Ownership and composition map

Build a project-specific inventory and identify the actual owning assets/components before changing anything:

- Application/bootstrap configuration owns the enabled Player Session Profile and session startup participation.
- Session Profile owns supported Slot Profiles and allowed participation mode; Slot Profile owns Player/role intent and the Actor Profile reference.
- Scene-Provided authoring and its Local Player Host own the scene occurrence's admission/input host and explicit Actor Mount/Player Input wiring.
- The Actor occurrence owns its single canonical Actor declaration/runtime host, game-specific visuals, and Camera Subject. Observation Transform must be explicitly assigned and belong to the Actor hierarchy when required by the installed validator.
- Input Gate adapter owns the explicit Unity Input System actions/map binding. Do not add another physical input writer.
- Session Camera Assignment owns the Slot membership/target policy and explicit Output/Rig mapping. Camera Output authoring owns physical output projection and fallback; gameplay owns rig behavior and visual presentation. Never put Camera Output authoring on the Actor unless the installed contract explicitly requires it.

These are ownership questions, not universal serialized field names. Confirm the actual installed APIs and cardinality rules before authoring.

## Safe authoring order

1. Inspect the current scene and referenced assets; reuse valid composition and preserve local changes.
2. Verify Application → Session Profile → Slot Profile → Actor Profile chain and the intended participation mode with an authoritative source.
3. Verify the scene host, Player Input, Input Gate, Actor Mount, and Scene-Provided authoring references. Ensure only the intended occurrence is admitted.
4. Verify the Actor Runtime Host references the canonical same-object Actor Declaration. Check declaration uniqueness and any host/profile provenance rules. Keep visual content within the declared visual mount when required.
5. Verify the Camera Subject on that Actor, with an explicit in-hierarchy observation transform; do not fabricate a subject or temporary Player to satisfy an unrelated Camera validator.
6. Verify the Session Camera Assignment's Slot membership, policy, Output, and explicit Rig mapping; then verify Output authoring and its documented fallback independently.
7. Run the installed input, actor, host, scene-provided, assignment, and output validators that apply. Recheck serialized references and Git diff after validators because some authoring validators persist status.

If a referenced gameplay asset is not yet available (for example, the real Actor), leave that relationship pending and state exactly which later cut owns it. Do not call an intentional dependency absence a package-distribution failure.

## Validation boundaries

Structural authoring validation does not prove Player admission, input behavior, camera framing, scene lifecycle, or gameplay. Report separately: static references, authoring validator results, Unity import/compile, Play Mode behavior, and integration. Do not execute Play Mode unless expressly authorized. Do not use GameObject names or whole-scene search as runtime identity, and do not alter gameplay/API contracts in this authoring pass.
## Automated Scene-Provided Player authoring proof

Use this procedure only when a disposable or explicitly authorized proof scene is in scope and Unity Editor execution is authorized. The proof certifies serialized authoring structure; it does not certify runtime behavior.

1. Resolve the consumer project's Unity version, package lock, and exact installed Framework source. Inspect public Player/Actor/Input/Camera authoring types, creator behavior, maturity, and public validators in that resolved version. Do not infer APIs from old fixtures or another package version.
2. Inventory scene ownership and references before authoring. Use the official Scene-Provided Local Player creator only as the initial shell creator after proving the target composition is absent; it can be non-idempotent and does not necessarily create project-specific Actor, input, camera, or visual references. Complete the composition explicitly with the installed public authoring surfaces and canonical Actor declaration/host/subject references.
3. Preflight the target scene and all shared assets. Record Git state, loaded scene identities, active scene, unsaved state, and protected asset identities. Reuse a valid existing composition. If a persisted scene exists without its proof record, treat it as an orphan requiring inspection; do not recreate, overwrite, or delete it automatically.
4. For a newly created Editor proof scene, create it empty, save it to the authorized QA path, close it with a checked result, reopen the persisted path additively, and verify path, loaded state, non-preview identity, and handle. Activate it and confirm both the setter result and actual active-scene identity before calling a creator that targets the active scene. Confirm the created root belongs to the proof scene. Save/restore the prior active scene and loaded-scene context with checked results; retain persisted partial artifacts with a recovery diagnostic.
5. Run the applicable public validators and record each name, status, diagnostic, and whether it may write serialized state. Distinguish intentional BLOCKED checks (for example, an internal-only aggregate editor validator or runtime identity deliberately absent from the structural fixture) from unexpected FAIL; do not hide either.
6. Run once from an absent composition, then run a second time. Require the second pass to reuse the composition. Compare GameObject/component counts, GlobalObjectIds, serialized references, structure fingerprint, and scene-file SHA-256. Keep report-file hashes outside composition identity. Confirm the second run did not change the scene bytes or shared assets.
7. Persist evidence for tool-source SHA-256, Unity/Framework versions, branch/HEAD, scene path/handle/state, active and loaded scene contexts before/after, activation/restoration results, validator results, identity/reference snapshots, and scene SHA-256. Verify the evidence file against the actual scene bytes and local tool bytes rather than trusting Console summaries alone. Report structural validators separately from runtime.
8. Classify authoring certification only when the real Editor report shows the required first and second executions, expected validator outcomes, stable identity/references/bytes, and restored scene context. Keep runtime NOT_RUN until a separately authorized Play Mode/runtime validation occurs. Editor compilation/import is evidenced by successfully invoking the compiled Editor tool, but still report it separately from runtime.

Unity Licensing may prevent Editor execution when the process is launched from an isolated or incompatible session. Use a context known to share the authorized Unity Licensing Client session; do not bypass the sandbox, alter licensing, or treat a static build as Editor execution. If a compatible context is unavailable, leave Editor execution blocked and report the required local executor explicitly.
