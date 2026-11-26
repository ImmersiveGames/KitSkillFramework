# Public API selection

For each requested capability:

1. Start from the documentation shipped with the package's resolved installed directory. For the Framework, begin at `Documentation~/README.md`; use its capability index to select a guide, public API reference, authoring surface and relevant ADR.
2. Confirm the intended consumer surface and maturity in the installed API reference. Public C# visibility alone does not make a type supported game API.
3. Verify symbols, attributes, serialized fields, validators and behavior in the installed source when documentation is incomplete or inconsistent. Record discrepancies; do not silently prefer a web page, another checkout or memory.
4. Follow links to samples and QA only when their source and tested contract are compatible with this installation. Preserve each proof's scope and status; the presence of a fixture or test does not show it was executed.

Use package boundaries to find the likely owner, then confirm current ownership in the installed docs and code. Framework-specific behavior belongs to the Framework when its installed contract says so; generic technical capabilities belong to their owning technical package. Do not infer API names, dependency versions or feature availability from this guide.
