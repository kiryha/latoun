# Latoun repository

- Use the current Git checkout as the repository root: `OneDrive/dev/latoun` on the main workstation, or `D:/projects/latoun` on the work VDI. Do not assume drive paths are portable.
- The web configurator and its local runtime live under `configurator/`.
- General project working data and task-specific agentic scripts live under `project/`, with scripts in `project/tools/`. Keep its structure minimal until a clearer organization is needed.
- Shared project and configurator documentation lives under the root `docs/` directory.
- Keep all documentation images under `docs/images/`, including configurator images.
- The repository is the project's brain: maintain decisions, explanations, code, and suitable structured data here. Keep large working assets such as Houdini/SOLIDWORKS scenes and renders in the companion `OneDrive/projects/latoun` folder; document their locations and purpose rather than duplicating them into Git.
- The current product direction is to adapt manufacturers' existing solutions. Treat the original custom-device/product-model specification under `docs/configurator/README.md` as provisional where it depends on supplier capabilities or manufacturing decisions.
- CAD work belongs in `cad/`. Follow `cad/AGENTS.md` for all CAD tasks and read its current model-structure and assumptions documents before construction.
- The SOLIDWORKS/CAD project is operated separately on the work VDI where the SOLIDWORKS license is available. Its agents own `cad/` and must not modify files outside `cad/`. Agents working on the configurator, product model, or repository documentation must not modify anything inside `cad/`.
- CAD references and generated files live in `cad/inputs/` and `cad/output/`; both are local and ignored by Git. Preserve all input and existing design files.
- Use GitHub Desktop with this repository root. Do not create a nested checkout or synchronize CAD files through a second workspace.
- The user manages commits and pushes manually in GitHub Desktop. Do not commit or push unless explicitly requested.
