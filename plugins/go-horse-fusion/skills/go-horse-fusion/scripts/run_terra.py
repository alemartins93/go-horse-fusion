#!/usr/bin/env python3
"""Start or resume the sole Go-Horse Fusion Terra Medium writer."""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


MODEL = "gpt-5.6-terra"


def utc_stamp() -> str:
    return datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")


def load_json(path: Path) -> dict[str, Any]:
    with path.open("r", encoding="utf-8") as handle:
        value = json.load(handle)
    if not isinstance(value, dict):
        raise ValueError(f"Expected a JSON object in {path}")
    return value


def find_session_id(value: Any) -> str | None:
    if isinstance(value, dict):
        for key in ("thread_id", "session_id", "threadId", "sessionId"):
            candidate = value.get(key)
            if isinstance(candidate, str) and candidate:
                return candidate
        for child in value.values():
            found = find_session_id(child)
            if found:
                return found
    elif isinstance(value, list):
        for child in value:
            found = find_session_id(child)
            if found:
                return found
    return None


def session_from_events(path: Path) -> str | None:
    with path.open("r", encoding="utf-8", errors="replace") as handle:
        for line in handle:
            try:
                payload = json.loads(line)
            except json.JSONDecodeError:
                continue
            found = find_session_id(payload)
            if found:
                return found
    return None


def probe() -> int:
    codex = shutil.which("codex")
    cache = Path.home() / ".codex" / "models_cache.json"
    model_present = False
    if cache.exists():
        payload = load_json(cache)
        models = payload.get("models", [])
        model_present = any(
            isinstance(item, dict) and item.get("slug") == MODEL for item in models
        )
    result = {
        "codex_executable": codex,
        "model": MODEL,
        "model_in_cache": model_present,
        "ready": bool(codex and model_present),
    }
    print(json.dumps(result, indent=2))
    return 0 if result["ready"] else 1


def run_writer(args: argparse.Namespace) -> int:
    codex = shutil.which("codex")
    if not codex:
        raise RuntimeError("codex executable not found on PATH")

    project = Path(args.project).resolve()
    brief = Path(args.brief).resolve()
    artifacts = Path(args.artifacts).resolve()
    state_path = artifacts / "terra-session.json"
    if not project.is_dir():
        raise ValueError(f"Project directory does not exist: {project}")
    if not brief.is_file():
        raise ValueError(f"Brief does not exist: {brief}")
    artifacts.mkdir(parents=True, exist_ok=True)

    stamp = utc_stamp()
    events_path = artifacts / f"terra-{args.action}-{stamp}.jsonl"
    stderr_path = artifacts / f"terra-{args.action}-{stamp}.stderr.log"
    final_path = artifacts / f"terra-{args.action}-{stamp}.final.md"
    base = [codex, "exec"]

    if args.action == "start":
        if state_path.exists():
            raise FileExistsError(
                f"Writer state already exists: {state_path}; use resume or a new artifact directory"
            )
        sandbox_args = (
            ["--dangerously-bypass-approvals-and-sandbox"]
            if args.sandbox == "danger-full-access"
            else ["-s", args.sandbox]
        )
        command = base + sandbox_args + [
            "--json",
            "--color",
            "never",
            "-C",
            str(project),
            "-m",
            MODEL,
            "-c",
            f'model_reasoning_effort="{args.reasoning}"',
            "-o",
            str(final_path),
            "-",
        ]
        state: dict[str, Any] = {
            "model": MODEL,
            "reasoning": args.reasoning,
            "project": str(project),
            "sandbox": args.sandbox,
            "runs": [],
        }
    else:
        if not state_path.is_file():
            raise FileNotFoundError(f"Writer state not found: {state_path}")
        state = load_json(state_path)
        session_id = state.get("session_id")
        if not isinstance(session_id, str) or not session_id:
            raise ValueError(f"No session_id recorded in {state_path}")
        if Path(str(state.get("project", ""))).resolve() != project:
            raise ValueError("Resume project does not match the recorded writer project")
        command = base + [
            "resume",
            "--json",
            "-m",
            MODEL,
            "-c",
            f'model_reasoning_effort="{args.reasoning}"',
            "-o",
            str(final_path),
            session_id,
            "-",
        ]
        if state.get("sandbox") == "danger-full-access":
            command.insert(3, "--dangerously-bypass-approvals-and-sandbox")

    prompt = brief.read_text(encoding="utf-8")
    with events_path.open("w", encoding="utf-8") as events_handle, stderr_path.open(
        "w", encoding="utf-8"
    ) as stderr_handle:
        completed = subprocess.run(
            command,
            cwd=project,
            input=prompt,
            text=True,
            encoding="utf-8",
            stdout=events_handle,
            stderr=stderr_handle,
            check=False,
        )

    session_id = state.get("session_id") or session_from_events(events_path)
    run_record = {
        "action": args.action,
        "timestamp_utc": stamp,
        "brief": str(brief),
        "events": str(events_path),
        "stderr": str(stderr_path),
        "final_message": str(final_path),
        "returncode": completed.returncode,
    }
    state["session_id"] = session_id
    state["reasoning"] = args.reasoning
    state.setdefault("runs", []).append(run_record)
    state_path.write_text(json.dumps(state, indent=2) + "\n", encoding="utf-8")

    summary = {
        "ok": completed.returncode == 0 and bool(session_id),
        "returncode": completed.returncode,
        "session_id": session_id,
        "state": str(state_path),
        "final_message": str(final_path),
        "events": str(events_path),
        "stderr": str(stderr_path),
    }
    print(json.dumps(summary, indent=2))
    return 0 if summary["ok"] else 1


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    subparsers = parser.add_subparsers(dest="action", required=True)
    subparsers.add_parser("probe", help="Check local CLI and Terra model discovery")
    for action in ("start", "resume"):
        child = subparsers.add_parser(action)
        child.add_argument("--project", required=True)
        child.add_argument("--brief", required=True)
        child.add_argument("--artifacts", required=True)
        child.add_argument(
            "--reasoning",
            choices=("low", "medium", "high", "xhigh"),
            default="medium",
        )
        child.add_argument(
            "--sandbox",
            choices=("read-only", "workspace-write", "danger-full-access"),
            default="workspace-write",
            help="Applied on start; resumed sessions retain their original sandbox",
        )
    return parser


def main() -> int:
    args = build_parser().parse_args()
    try:
        if args.action == "probe":
            return probe()
        return run_writer(args)
    except (OSError, RuntimeError, ValueError) as error:
        print(json.dumps({"ok": False, "error": str(error)}), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
