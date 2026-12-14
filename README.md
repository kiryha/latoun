# Latoun

![Latoun overview](docs/images/latoun-overview.jpg)

Latoun is an early-stage architectural hardware project, starting with electrical wall devices for the US market: switches, rotary dimmers, outlets, and related visible hardware. The design direction is warm, tactile, and distinctive, with honest materials and a mid-century modern influence. The longer-term ambition can extend to other architectural hardware categories.

This repository is the project's brain: it holds the knowledge, decisions, structured data, and tools used to develop, manufacture, and sell Latoun products. The configurator is one part of that work. The repository will grow with the project, from supplier exploration and product definition through sampling, manufacturing, launch, and sales.

## Current stage and direction

The preliminary RFQ has been submitted on Alibaba, and discussions with Chinese manufacturers are underway. The current goal is to understand their existing products, electrical cores, manufacturing capabilities, and customization options.

The chosen approach for the first products is to modify existing solutions to create something unique and beautiful. The original intention to design custom devices has shifted because developing new electrical mechanisms and pursuing the associated certification can require substantial time and resources. Product decisions will follow what suppliers can demonstrate and support: which existing platforms are suitable, which visible design changes are practical, and how those changes affect cost and the approval path for the finished assembly.

Supplier capabilities, the exact product range, customization boundaries, certification route, pricing, and production arrangements are still being established. Early concepts and configurator examples are working hypotheses until supported by that evidence.

## Areas of work

- **Product and design:** define the Latoun identity and adapt suitable supplier products into a coherent first collection.
- **Sourcing and manufacturing:** evaluate suppliers, compare quotations, develop samples, and establish production and quality requirements.
- **Product knowledge and tools:** record evidence and decisions, maintain structured product data, and automate useful tasks such as preparing RFQ documents.
- **Configurator:** visualize product options and develop the data model that can support configurations, parts, finishes, pricing, and future order workflows.
- **Launch and sales:** develop product presentation, commercial information, and sales processes as the first products become ready.

## Where things live

```text
latoun/
├── AGENTS.md       Instructions for agents working in this repository
├── README.md       Project overview and current direction
├── .gitignore
├── docs/           Maintained knowledge, explanations, and decisions
│   ├── configurator/
│   ├── project/
│   └── images/
├── project/        Working project data and task tools
│   └── tools/
│       └── rfq/
├── configurator/   Web application, runtime data, and development scripts
└── cad/            SOLIDWORKS design process; separately managed
```

`project/` is the home for working data across product development, sourcing, manufacturing, and sales. Its `tools/` folder contains agentic scripts for specific tasks, beginning with the RFQ generator. Add further structure as real content arrives.

`docs/` records maintained knowledge and decisions. For example, a supplier quotation belongs with working project data, while the reasoning behind a supplier-selection decision belongs in documentation. Large or unsuitable-for-Git files belong in the companion project folder described below, with references from the repository.

## Repository and companion project folder

Two locations serve different purposes:

- **Git repository:** `OneDrive/dev/latoun` holds documentation, decisions, code, scripts, and suitable structured working data. A work-VDI checkout may use a different local path, such as `D:/projects/latoun`.
- **Companion project folder:** `OneDrive/projects/latoun` holds files that are impractical to maintain in Git, including large Houdini and SOLIDWORKS scenes, source geometry, renders, and other heavy working assets. On this workstation it is `C:/Users/kko8/OneDrive/projects/latoun`.

The repository coordinates the project; it does not need to contain every asset. When documenting external material, identify its location relative to `OneDrive/projects/latoun`, its purpose, and any version or status needed to interpret it. Scripts that consume those files should accept explicit paths rather than assume every machine has the same drive layout. Do not duplicate large source assets into Git merely to make a reference local.

## CAD ownership

The `cad/` workspace is controlled by another Codex instance on the work VDI where the SOLIDWORKS license is available. It owns the SOLIDWORKS design process, CAD automation, and CAD-specific documentation, following `cad/AGENTS.md`. Native design files may live in its ignored local inputs/outputs or in the companion project folder according to that project's workflow.

Main-project agents must not modify anything inside `cad/`. CAD-project agents must not modify files outside `cad/`. Changes that cross the boundary require a handoff to the owning project. Browser-render geometry and the configurator's asset registry are maintained under `configurator/`.

## Start here

- [Documentation index](docs/README.md)
- [Supplier RFQ and regeneration workflow](docs/project/rfq.md)
- [Configurator and original product-model specification](docs/configurator/README.md)
- [Run the configurator locally](docs/configurator/running.md)
- [Publish and update the configurator preview](docs/configurator/hugging-face.md)

Commits and pushes are managed manually by the owner in GitHub Desktop.
