# Go Horse Fusion

Go Horse Fusion is a Codex plugin for fast, autonomous, multi-milestone software delivery with one source writer, selective independent reviews, reproducible acceptance gates, recoverable commits, and concise milestone reports.

It deliberately removes much of the ceremony of heavier delivery workflows while retaining explicit safety boundaries and evidence-based completion.

## Installation

Add this repository as a Codex marketplace and install the plugin:

```powershell
codex plugin marketplace add alemartins93/go-horse-fusion
codex plugin add go-horse-fusion@go-horse-fusion
```

Start a new Codex task after installation so the plugin and its skill are loaded.

## Usage

Invoke the plugin with a request such as:

```text
Use $go-horse-fusion to deliver this project.
```

The workflow uses a single Terra Medium source writer and focused Sol reviews. It keeps external publishing, deployment, and destructive operations behind the user's authorization boundary.

## Inspiration and attribution

Go Horse Fusion was inspired by:

- [Piro Fusion Codex Lite](https://github.com/lucaspirola/piro-fusion-codex-lite), particularly its single-writer discipline, independent review model, evidence boundaries, and reproducible gates.
- The satirical [Go Horse Process](https://gohorse.com.br/), which inspired the name and the emphasis on speed. This plugin does not adopt the unsafe anti-patterns criticized by that process; validation, review, and safety checks remain mandatory.

Go Horse Fusion is an independent project and is not affiliated with either source.

## Repository layout

- `.agents/plugins/marketplace.json` — Codex marketplace entry.
- `plugins/go-horse-fusion/.codex-plugin/plugin.json` — plugin manifest.
- `plugins/go-horse-fusion/skills/go-horse-fusion/` — workflow skill, references, agent metadata, and writer launcher.
