# Web configurator

The Latoun configurator combines a React / TypeScript / Three.js viewer with a
FastAPI backend. The backend owns catalog data, geometry resolution, finish
schemes, material assignments and prototype BOMs. SQLite stores the editable
product data; the geometry manifest registers browser-facing GLBs.

- [Run and edit locally](running.md)
- [Deploy and update on Hugging Face](hugging-face.md)
- [Coding briefs](coding_briefs/README.md)
- [Geometry and data workflow](coding_briefs/data_management.md)

Online Space: [kiryha-krysko/latoun](https://huggingface.co/spaces/kiryha-krysko/latoun).
Share this [direct configurator link](https://kiryha-krysko-latoun.hf.space).
The public release exposes Assembly configuration and rendering. Geometry,
Materials, Assignments and saving shared state remain local admin tools.

## Source layout

All application paths below are relative to the repository root:

| Path | Responsibility |
|---|---|
| `web-config/frontend/src/` | UI and browser rendering |
| `web-config/frontend/public/` | Published GLBs, HDR environment and textures |
| `web-config/backend/app/` | API, domain logic and database models |
| `web-config/config/wall_plates/asset_manifest.json` | Geometry registry |
| `web-config/data/latoun.sqlite` | Local editable database, ignored by Git |
| `web-config/deploy/huggingface/` | Docker and Space metadata templates |
| `web-config/scripts/deploy_hf.py` | Release validation, snapshot and HF upload |
| `docs/web-config/` | Configurator documentation and implementation briefs |
| `docs/images/` | Shared images, grouped in topic subfolders |

The local app is the authoring environment. HF hosts a replaceable release of
its current data, not a second editable source of truth. Publishing does not
commit or push this repository. Source commits and pushes stay manual in
GitHub Desktop.

Engineering CAD belongs to the separate project under `cad/`. Its agents own
that folder; web updates consume handed-off browser assets without modifying CAD.
