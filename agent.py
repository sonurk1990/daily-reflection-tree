#!/usr/bin/env python3
"""
Daily Reflection Tree — CLI Agent
DeepThought Fellowship Assignment · Part B

Loads reflection-tree.json and walks an employee through an end-of-day
reflection. NO LLM calls at runtime. Fully deterministic: same answers
always produce the same conversation path and the same reflection summary.

Usage:
    python agent.py
    python agent.py --tree path/to/reflection-tree.json
    python agent.py --no-color        (plain output, useful for transcripts)
"""

import json
import re
import sys
import os
import time
import argparse
from pathlib import Path

# ── ANSI colour helpers ─────────────────────────────────────────────────────

class Colors:
    RESET   = "\033[0m"
    BOLD    = "\033[1m"
    DIM     = "\033[2m"
    CYAN    = "\033[36m"
    GREEN   = "\033[32m"
    YELLOW  = "\033[33m"
    BLUE    = "\033[34m"
    MAGENTA = "\033[35m"
    WHITE   = "\033[97m"
    GREY    = "\033[90m"

def _strip_ansi(text: str) -> str:
    """Remove all ANSI escape codes from a string."""
    return re.sub(r"\033\[[0-9;]*m", "", text)


class Printer:
    """Thin wrapper that optionally strips colour codes for plain-text mode."""

    def __init__(self, use_color: bool = True):
        self.use_color = use_color

    def _c(self, code: str) -> str:
        return code if self.use_color else ""

    def out(self, text: str, end: str = "\n"):
        if not self.use_color:
            text = _strip_ansi(text)
        print(text, end=end)

    def hr(self, char: str = "─", width: int = 62, color: str = ""):
        self.out(f"{self._c(color)}{char * width}{self._c(Colors.RESET)}")

    def pause(self, prompt: str = "  Press Enter to continue..."):
        raw = f"{self._c(Colors.DIM)}{prompt}{self._c(Colors.RESET)}"
        if not self.use_color:
            raw = _strip_ansi(raw)
        input(raw)


# ── State management ────────────────────────────────────────────────────────

class SessionState:
    """
    Tracks everything that accumulates during a session:
      answers  : {node_id: chosen_option_text}
      signals  : {signal_key: count}
    """

    def __init__(self):
        self.answers: dict[str, str] = {}
        self.signals: dict[str, int] = {}

    def record_answer(self, node_id: str, text: str):
        self.answers[node_id] = text

    def record_signal(self, signal: str | None):
        if signal:
            self.signals[signal] = self.signals.get(signal, 0) + 1

    def signal_count(self, keys: list[str]) -> int:
        """Return how many of the given signal keys have count > 0."""
        return sum(1 for k in keys if self.signals.get(k, 0) > 0)


# ── Text interpolation ───────────────────────────────────────────────────────

_INTERPOLATION_RE = re.compile(r"\{(\w+)\.answer\}")

def interpolate(text: str, state: SessionState) -> str:
    """Replace {node_id.answer} placeholders with recorded answers."""
    def replacer(match):
        node_id = match.group(1)
        return state.answers.get(node_id, "")
    return _INTERPOLATION_RE.sub(replacer, text)


# ── Routing logic ────────────────────────────────────────────────────────────

def evaluate_condition(condition: dict, state: SessionState) -> bool:
    """
    Supported condition types:
      answer_in       – checks if state.answers[node] is in values list
      signal_count_gte – checks if N+ of listed signals have count > 0
    """
    ctype = condition.get("type")

    if ctype == "answer_in":
        node_id = condition["node"]
        values  = condition["values"]
        actual  = state.answers.get(node_id, "")
        return actual in values

    if ctype == "signal_count_gte":
        signals   = condition["signals"]
        threshold = condition["threshold"]
        return state.signal_count(signals) >= threshold

    return False


def resolve_decision(node: dict, state: SessionState) -> str:
    """Walk the routing rules and return the target node ID."""
    for rule in node.get("routing", []):
        if rule.get("else"):
            return rule["target"]
        if evaluate_condition(rule.get("if", {}), state):
            return rule["target"]
    raise ValueError(f"[Decision node '{node['id']}'] No routing rule matched. "
                     f"State: {state.answers}")


# ── Axis header banner ───────────────────────────────────────────────────────

AXIS_META = {
    "A1": ("1", "Locus", "Victim  ←  →  Victor"),
    "A2": ("2", "Orientation", "Entitlement  ←  →  Contribution"),
    "A3": ("3", "Radius", "Self-Centrism  ←  →  Altrocentrism"),
}

def axis_prefix(node_id: str) -> str | None:
    return node_id[:2] if node_id[:2] in AXIS_META else None


# ── Main agent class ─────────────────────────────────────────────────────────

class ReflectionAgent:
    """
    Loads the tree from a JSON file and walks it deterministically.

    The tree is a flat list of node objects. Each node has:
      id, parentId, type, text, options?, routing?, target?, signal?

    Node types handled:
      start      – greeting, auto-advances to target
      question   – shows options, waits for numbered input, follows option.next
      decision   – evaluates routing rules, no user input
      reflection – shows insight text, waits for Enter
      bridge     – transition sentence, auto-advances
      summary    – end-of-session synthesis
      end        – closing message, terminates loop
    """

    def __init__(self, tree_path: str, use_color: bool = True):
        with open(tree_path, encoding="utf-8") as f:
            nodes_list = json.load(f)

        self.nodes: dict[str, dict] = {n["id"]: n for n in nodes_list}
        self.state  = SessionState()
        self.p      = Printer(use_color)
        self._shown_axis: str | None = None

    # ── axis banner ──────────────────────────────────────────────────────────

    def _maybe_show_axis_banner(self, node_id: str):
        prefix = axis_prefix(node_id)
        if prefix and prefix != self._shown_axis:
            self._shown_axis = prefix
            num, name, spectrum = AXIS_META[prefix]
            self.p.out("")
            self.p.hr("═", color=Colors.CYAN)
            self.p.out(
                f"{self.p._c(Colors.CYAN)}{self.p._c(Colors.BOLD)}"
                f"  ◈  Axis {num} of 3  ·  {name}{self.p._c(Colors.RESET)}"
            )
            self.p.out(
                f"{self.p._c(Colors.DIM)}     {spectrum}{self.p._c(Colors.RESET)}"
            )
            self.p.hr("═", color=Colors.CYAN)
            self.p.out("")

    # ── node handlers ────────────────────────────────────────────────────────

    def _handle_start(self, node: dict) -> str | None:
        self.p.out("")
        self.p.hr("━", color=Colors.GREEN)
        self.p.out(
            f"{self.p._c(Colors.GREEN)}{self.p._c(Colors.BOLD)}"
            f"   🌿  Daily Reflection Tree"
            f"{self.p._c(Colors.RESET)}"
        )
        self.p.hr("━", color=Colors.GREEN)
        self.p.out("")
        text = interpolate(node.get("text", ""), self.state)
        self.p.out(f"  {self.p._c(Colors.WHITE)}{text}{self.p._c(Colors.RESET)}")
        self.p.out("")
        self.p.pause("  Press Enter to begin... ")
        return node.get("target")

    def _handle_question(self, node: dict) -> str | None:
        self._maybe_show_axis_banner(node["id"])

        text    = interpolate(node.get("text", ""), self.state)
        options = node.get("options", [])

        self.p.out("")
        self.p.out(
            f"{self.p._c(Colors.BOLD)}{self.p._c(Colors.WHITE)}"
            f"  {text}"
            f"{self.p._c(Colors.RESET)}"
        )
        self.p.out("")

        for i, opt in enumerate(options, 1):
            self.p.out(
                f"  {self.p._c(Colors.YELLOW)}{i}{self.p._c(Colors.RESET)}"
                f".  {opt['text']}"
            )

        self.p.out("")

        while True:
            raw = input(
                f"  {self.p._c(Colors.DIM)}Your choice (1–{len(options)}): "
                f"{self.p._c(Colors.RESET)}"
            ).strip()
            if raw.isdigit() and 1 <= int(raw) <= len(options):
                chosen = options[int(raw) - 1]
                self.state.record_answer(node["id"], chosen["text"])
                self.state.record_signal(chosen.get("signal"))
                self.p.out(
                    f"\n  {self.p._c(Colors.DIM)}✓  Noted.{self.p._c(Colors.RESET)}\n"
                )
                return chosen.get("next")
            self.p.out(
                f"  {self.p._c(Colors.DIM)}"
                f"Please enter a number between 1 and {len(options)}."
                f"{self.p._c(Colors.RESET)}"
            )

    def _handle_decision(self, node: dict) -> str | None:
        return resolve_decision(node, self.state)

    def _handle_reflection(self, node: dict) -> str | None:
        text = interpolate(node.get("text", ""), self.state)
        self.p.out("")
        self.p.hr("·" * 1 + " ", width=60, color=Colors.DIM)
        self.p.out(
            f"  {self.p._c(Colors.MAGENTA)}{self.p._c(Colors.BOLD)}"
            f"{text}"
            f"{self.p._c(Colors.RESET)}"
        )
        self.p.hr("·" * 1 + " ", width=60, color=Colors.DIM)
        self.p.out("")
        self.p.pause()
        self.state.record_signal(node.get("signal"))
        return node.get("target")

    def _handle_bridge(self, node: dict) -> str | None:
        text = interpolate(node.get("text", ""), self.state)
        self.p.out("")
        self.p.out(
            f"  {self.p._c(Colors.DIM)}— {text} —{self.p._c(Colors.RESET)}"
        )
        self.p.out("")
        return node.get("target")

    def _handle_summary(self, node: dict) -> str | None:
        text = interpolate(node.get("text", ""), self.state)
        self.p.out("")
        self.p.hr("═", color=Colors.GREEN)
        self.p.out(
            f"{self.p._c(Colors.GREEN)}{self.p._c(Colors.BOLD)}"
            f"   📋  Today's Reflection"
            f"{self.p._c(Colors.RESET)}"
        )
        self.p.hr("═", color=Colors.GREEN)
        self.p.out("")
        self.p.out(f"  {self.p._c(Colors.WHITE)}{text}{self.p._c(Colors.RESET)}")
        self.p.out("")
        self.p.pause("  Press Enter to close... ")
        return node.get("target")

    def _handle_end(self, node: dict) -> None:
        text = interpolate(node.get("text", ""), self.state)
        self.p.out("")
        self.p.out(f"  {self.p._c(Colors.DIM)}{text}{self.p._c(Colors.RESET)}")
        self.p.out("")
        self.p.hr("━", color=Colors.GREEN)
        self.p.out("")
        return None

    # ── dispatch table ───────────────────────────────────────────────────────

    _HANDLERS = {
        "start":      _handle_start,
        "question":   _handle_question,
        "decision":   _handle_decision,
        "reflection": _handle_reflection,
        "bridge":     _handle_bridge,
        "summary":    _handle_summary,
        "end":        _handle_end,
    }

    def _run_node(self, node: dict) -> str | None:
        ntype   = node.get("type", "")
        handler = self._HANDLERS.get(ntype)
        if handler is None:
            # Unknown node type — skip silently, follow target
            return node.get("target")
        return handler(self, node)

    # ── entry point ──────────────────────────────────────────────────────────

    def run(self, start_id: str = "START"):
        current_id: str | None = start_id

        while current_id is not None:
            node = self.nodes.get(current_id)
            if node is None:
                self.p.out(
                    f"\n[ERROR] Node '{current_id}' not found in tree. "
                    f"Check tree integrity.",
                    end="\n"
                )
                break
            current_id = self._run_node(node)


# ── CLI entry point ──────────────────────────────────────────────────────────

def build_arg_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="agent",
        description="Daily Reflection Tree — deterministic reflection agent",
    )
    parser.add_argument(
        "--tree",
        default=str(Path(__file__).parent.parent / "tree" / "reflection-tree.json"),
        help="Path to the reflection tree JSON file "
             "(default: ../tree/reflection-tree.json)",
    )
    parser.add_argument(
        "--no-color",
        action="store_true",
        help="Disable ANSI colour output (useful for plain-text transcripts)",
    )
    return parser


def main():
    parser = build_arg_parser()
    args   = parser.parse_args()

    tree_path = Path(args.tree)
    if not tree_path.exists():
        print(f"[ERROR] Tree file not found: {tree_path}", file=sys.stderr)
        print(
            "Make sure you run from the repo root, or pass --tree <path>",
            file=sys.stderr,
        )
        sys.exit(1)

    use_color = not args.no_color and sys.stdout.isatty()

    agent = ReflectionAgent(str(tree_path), use_color=use_color)
    try:
        agent.run()
    except KeyboardInterrupt:
        print("\n\n  Reflection paused. See you tomorrow.\n")
    except Exception as exc:
        print(f"\n[FATAL] {exc}", file=sys.stderr)
        raise


if __name__ == "__main__":
    main()
