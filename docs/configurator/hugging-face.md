# Hugging Face deployment and updates

## Hosting setup

Space: [kiryha-krysko/latoun](https://huggingface.co/spaces/kiryha-krysko/latoun).
Shareable app: [kiryha-krysko-latoun.hf.space](https://kiryha-krysko-latoun.hf.space).
The initial deployment on December 6, 2026 uses Protected visibility, Docker,
CPU Basic, and a read-only release of the current local database and assets.
Use a personal **PRO** account, **Docker** SDK and **CPU Basic** hardware.
At setup time, PRO is $9/month and CPU Basic adds no hourly charge. A server
GPU is unnecessary: Three.js renders on the visitor's computer.
CPU Basic can sleep when idle, so the first visitor may wait for startup.
See [current prices](https://huggingface.co/pricing) and
[Space behavior](https://huggingface.co/docs/hub/spaces-overview).

For sharing without publishing the HF repository, choose **Protected** in the
Space Settings visibility dropdown. Anyone can use its direct `*.hf.space`
app link without an HF account. Protected is not an access restriction on the
running app. Private requires authorized collaborators; Public exposes the
repository too. Browser-delivered models, textures and JavaScript are always
downloadable by visitors. See [visibility documentation](https://huggingface.co/docs/hub/spaces-overview#space-visibility).

## One-time local authorization

Run these commands from the **Latoun repository root** in PowerShell:

```powershell
python -m pip install -r configurator/deploy/huggingface/requirements.txt
hf auth login
hf auth whoami
```

Create a fine-grained token at [HF access tokens](https://huggingface.co/settings/tokens).
Give it repository write access specifically to `kiryha-krysko/latoun`.
Paste the token only into the terminal login prompt. Adding it as a Git
credential is unnecessary. The uploader reads the local HF login cache; never
save the token in this repository or put it in a command argument.

The initial Space must already exist and use Docker. The deployment does not
purchase hardware or change visibility. For anonymous sharing, set Protected
in HF Settings and copy the direct app URL shown by HF's embed/open-app action.

## Routine update after local changes

1. Edit and verify the local app using [the local guide](running.md).
2. Save edits in the Geometry / Materials / Assignments tools before publishing.
3. Run the following from the repository root:

   ```powershell
   .\configurator\deploy_hf.bat
   ```

   Equivalent: `python configurator/scripts/deploy_hf.py`.
4. Open the [Space](https://huggingface.co/spaces/kiryha-krysko/latoun), watch
   **Build logs** and then **Container logs**, and wait for **Running**.
5. Reload the direct app link. Check plate sizes, devices, finishes, viewport
   loading and the prototype BOM. Test anonymously before sharing.

The command uploads directly through the HF API and creates a commit **in the
HF deployment repository**, triggering a Docker rebuild. It does not create
a nested checkout, alter local Git history, commit to GitHub or push GitHub.
It includes saved local changes whether or not you have committed them.
Manage source control separately with GitHub Desktop.

| Local change | What to update before running the same deployment command |
|---|---|
| Replace existing geometry | Export the replacement `.glb` into `configurator/frontend/public/assets/wall_plates/` using the same filename and semantic bindings |
| Add, rename or remove a model | Update the GLBs and `configurator/config/wall_plates/asset_manifest.json` together; remove/deactivate obsolete entries |
| Adjust plate/module availability | Edit local module/catalog data and manifest registrations; verify relevant assemblies locally |
| Materials, finishes or assignments | Save in the local app; the uploader snapshots `configurator/data/latoun.sqlite`, preserving edits beyond seed defaults |
| Textures or environment | Put files under `configurator/frontend/public/` and use same-origin public URLs; update references where applicable |
| React, API or product logic | Edit `configurator/frontend/src/` or `configurator/backend/app/`, run tests, then deploy |
| Python or frontend dependencies | Update requirements or package files, including `package-lock.json`; HF rebuilds dependencies |
| Documentation only | Commit locally as usual; deployment is only needed if the Space README template changes |

GLBs must come from the browser-preview workflow. Do not upload SOLIDWORKS
source, Houdini working files, OBJ source folders, CAD inputs or CAD outputs.
The OBJ-to-GLB fallback requires local Blender and remains local.

## What a release contains

The uploader explicitly selects backend application code, frontend source and
public assets, frontend build manifests, configuration files, and a consistent
SQLite backup. It adds the Dockerfile, Space README and a SHA-256 release
inventory (`release.json`). It checks database integrity, foreign keys, required
catalog tables, active registered model files, material texture paths and HDRI.
Unregistered module combinations can still produce the app's intended missing
asset placeholders; verification is not a certification of every product option.

Local `.env` files, credentials, `.venv`, `node_modules`, backup folders, test
data, scene exports, documentation, project and CAD are excluded. Hidden
files under source trees are excluded. The current SQLite snapshot includes
local saved assignment states, but public API routes do not expose them.

Deleted files under the remote managed `backend/`, `frontend/`, `config/` and
`data/` paths are removed during deployment, so old GLBs do not accumulate.
Those paths belong to the uploader: do not edit them independently on HF.
HF secrets, hardware settings and visibility are separate and remain untouched.

To inspect a release without uploading:

```powershell
.\configurator\deploy_hf.bat --prepare-only
```

The command prints an inspectable folder under ignored `.tmp/hf-deploy/`.
This folder includes a database snapshot; treat it like local project data.
To label a deployment:

```powershell
.\configurator\deploy_hf.bat --message "Update 2-gang geometry and brass finish"
```

## Runtime and persistence

Docker builds the frontend with `VITE_ADMIN_MODE=false`, then FastAPI serves the
built site and `/api` on port **7860**. No Vite development server runs online.
`LATOUN_FRONTEND_DIST=/app/frontend/dist` enables static hosting, and
`LATOUN_READ_ONLY=true` allows only health, catalog and render-resolution API
operations. All other API operations are denied, including direct write calls,
geometry conversion and future admin routes. This server policy is independent
of hidden UI controls. Local defaults retain the complete admin app.

Visitors change their own in-browser assembly; they do not change the published
database. The release database is copied into the Docker image, so restarting
restores that release's data and redeploying replaces it with a new local
snapshot. **No paid persistent volume or external database is required for this
read-only release.** Online editing or durable customer accounts/orders would
require a separate authenticated persistence design. Never simply turn off the
read-only setting on a publicly reachable Space.

Production responses use `Cache-Control: no-store` to prevent replaced GLBs
with stable filenames being reused from a previous release. An already open
page should still be reloaded after a deployment.

## Verification and recovery

Before publishing code changes, run from the repository root:

```powershell
Push-Location configurator/backend
& ..\.venv\Scripts\python.exe -m pytest -q
Pop-Location
Push-Location configurator/frontend
npm test
npm run build
Pop-Location
```

The HF Docker build is the final Linux/container check. If Docker is installed
locally, you can also build the prepared folder:

```powershell
docker build -t latoun-hf <prepared-folder-path>
docker run --rm -p 7860:7860 latoun-hf
```

- **401 / 403 on upload:** run `hf auth whoami`; confirm token repository write
  permission and the exact Space owner/name. Log in again if needed.
- **Private app shows 404 for recipients:** switch to Protected and share its
  direct app link. An authorized-only Private Space cannot be shared anonymously.
- **Validation says missing asset:** fix the indicated public path or manifest
  entry locally; rerun. The command refuses an incomplete registered release.
- **Build fails:** inspect HF Build logs, fix locally and publish again. Do not
  assume the live version updated just because upload completed.
- **App/API starts but no models:** inspect Container logs and browser Network
  errors; check the manifest URL folder and exported GLB filenames/case. Linux
  paths are case-sensitive.
- **Online admin calls return 403:** expected for the read-only release; use the
  local application to edit, then republish.
- **Concurrent HF update conflict:** the uploader checks the starting HF revision.
  Inspect the other update before retrying; it does not silently overwrite it.
- **Bad release:** restore the desired source, assets and database from your
  own backups, test, and republish. HF repository history also retains earlier
  release files; identify the prior working HF commit before restoring it.
  Restoring source Git alone does not restore the ignored local database.

Keep a separate backup of `configurator/data/latoun.sqlite` before reseeding or
major material edits. Do not run `app.seed` as an update step: it can overwrite
custom catalog data and clears assignment states.
