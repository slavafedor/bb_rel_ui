# BB Relay UI

## Overview

Python + Kivy user interface for monitoring and controlling BB Relay operations.
It provides users with an intuitive way to interact with the relay system, configure settings, and view real-time relay's states.

## Features

- User-friendly graphical interface
- Real-time monitoring of relay status
- Configuration management
- Integration with BB Hub services
- Cross-platform compatibility

## Quick start

```bash
python -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
python src/main.py
```

## Docs index

All project documentation lives in `docs/`.

- Vision: `docs/vision.md`
- Requirements: `docs/requirements.md`
- HW/SW specs: `docs/specs.md`
- Development tools/standards: `docs/development.md`
- Project plan: `docs/plan.md`
- Milestones: `docs/milestones.md`
- Tasks/backlog: `docs/tasks.md`
- Progress log: `docs/progress.md`
- Open questions/decisions: `docs/decisions.md`
- Source idea: `docs/idea.md`

## Repo structure

```
.
├── README.md
├── requirements.txt
├── src/
│   └── main.py
└── docs/
```

## Related projects

- bb_api - python API service to communicate with hardware: `../bb_api/README.md`
- bb_api python package root: `../bb_api/python`
- bb_hub - main Web Based service managing BB - family of products: `../bb_hub/README.md`
- Existing Kivy UI reference: `../bb_ui/README.md`
