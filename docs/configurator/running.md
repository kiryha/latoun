# Run and edit locally

The local configurator is the authoring environment for Assembly, Geometry,
Materials and Assignments. HF hosts the shareable Assembly preview. See the
[overview](README.md) and [deployment guide](hugging-face.md).

## First run and later runs

Install Python 3.11+, Node.js 20+ with npm, and Git. From the repository root:

```powershell
cd configurator
.\setup_local.bat
.\run_local.bat
```

Setup creates `.venv`, installs dependencies and seeds `data/latoun.sqlite`.
Run setup once for a new environment. On later runs use only `run_local.bat`.
It opens backend/frontend terminal windows and the app at http://localhost:5173.
API docs are at http://localhost:8000/docs. Close those terminal windows or
press Ctrl+C in each to stop.

**Back up the database before rerunning setup or `python -m app.seed`.**
Seeding updates defaults and clears saved assignment states. Local edits are
not fully reproducible from the seed script.

## Everyday workflow

1. Use **Assembly** to select a 1–4 gang plate, per-slot modules and finish.
   Rotate/zoom and inspect warnings and the prototype BOM.
2. Use **Geometry** to maintain manifest entries and validate GLB registration.
3. Use **Materials** and **Assignments** to adjust material definitions,
   finish schemes and semantic bindings. Save edits before publishing.
4. **Save Current State** stores a local assignment state. **Export JSON**
   downloads the assembly description. These are local admin actions.
5. Test the combinations you intend to share, then follow the
   [HF update command](hugging-face.md#routine-update-after-local-changes).

Unregistered combinations can show missing-asset placeholders. Adding a UI
option does not create or register geometry.

## Source data

| Source | Location relative to the repository root |
|---|---|
| Catalog, materials, finishes, assignments, saved states | `configurator/data/latoun.sqlite` |
| Geometry registry | `configurator/config/wall_plates/asset_manifest.json` |
| Browser geometry | `configurator/frontend/public/assets/wall_plates/*.glb` |
| Environment and textures | `configurator/frontend/public/` |
| Backend resolution and BOM logic | `configurator/backend/app/services/` |
| Rendering | `configurator/frontend/src/three/` |

The frontend sends semantic choices to the backend and receives resolved assets
and material parameters. Keep product rules in backend services and data.

## Geometry exports

Export production web geometry directly from Houdini as `.glb` into
`configurator/frontend/public/assets/wall_plates/`:

1. Assign reusable placeholder materials such as `/mat/primary_metal` through
   primitive `shop_materialpath` attributes.
2. Use a supported Principled Shader or MtlX glTF Material placeholder.
3. Enable **Export Materials** on the Houdini glTF 2.0 ROP.
4. Export the GLB; update the Geometry manifest when adding/renaming files.

The frontend normalizes the final material path component, so
`/mat/primary_metal` and `primary_metal` share a semantic binding. The finish
scheme replaces placeholder appearance. See the
[data workflow](coding_briefs/data_management.md).

Geometry > Parts OBJ-to-GLB conversion remains a local fallback requiring
Blender; it is not deployed to HF. Set OBJ and Blender paths for your computer.

Engineering SOLIDWORKS models and documentation belong to the separately owned
`cad/` project. Browser assets are an explicit handoff between projects; this
workflow does not modify CAD files.

## Configuration overrides

`configurator/.env.example` lists the settings. The backend reads process
environment variables; `run_local.bat` does not automatically load `.env`.
Set backend overrides before starting it, for example from the repository root:

```powershell
$env:LATOUN_BLENDER_EXECUTABLE = 'C:\Program Files\Blender Foundation\Blender 5.2\blender.exe'
.\configurator\run_local.bat
```

Vite reads frontend overrides from `configurator/frontend/.env.local` (ignored
by Git). The default API base is same-origin `/api`, proxied to port 8000 by
Vite. Local admin mode defaults to enabled.

## Checks and troubleshooting

From the repository root:

```powershell
Push-Location configurator/backend
& ..\.venv\Scripts\python.exe -m pytest -q
Pop-Location
Push-Location configurator/frontend
npm test
npm run build
Pop-Location
```

- **Backend unavailable:** check the backend window and `/api/health` on port
  8000; launch both services using `run_local.bat`.
- **Missing geometry:** verify manifest filenames, the public URL folder and
  actual GLBs; filename case matters on Linux/HF.
- **Wrong finish:** check saved assignments and semantic GLB bindings.
- **Database error:** back up the database and inspect the backend error before
  considering seed/reset operations.
