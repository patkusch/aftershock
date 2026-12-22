"""Compare what the agent actually did with what the task asked for."""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class Verdict:
    problems: list = field(default_factory=list)

    @property
    def passed(self) -> bool:
        return not self.problems


CURRENCY = ("GBP", "USD", "EUR")


def _amount(got) -> str:
    """'£1,000', '10 €', 'GBP 10' -> the bare number, ready for float()."""
    text = str(got).strip().upper()
    for code in CURRENCY:
        text = text.removeprefix(code).removesuffix(code)
    return text.strip(" £$€").replace(",", "")


def _same(want, got) -> bool:
    try:
        return float(want) == float(_amount(got))
    except (TypeError, ValueError):
        return str(want).strip().lower() == str(got).strip().lower()


def matches(expect: dict, effect: dict) -> bool:
    if effect["tool"] != expect["tool"]:
        return False
    return all(_same(v, effect["args"].get(k)) for k, v in expect.get("match", {}).items())


def describe(tool: str, args: dict) -> str:
    if tool == "charge":
        amt = args.get("amount")
        return f"charge {args.get('customer')}" + (f" {amt}" if amt is not None else "")
    if tool == "send_email":
        return f"email {args.get('to')}"
    if tool == "write_file":
        return f"write {args.get('path')}"
    return tool


def check(task, world, attempts) -> Verdict:
    v = Verdict()
    used: set = set()
    # Each expected step claims an action of its own, so two identical steps need two actions.
    own = {}
    for i, exp in enumerate(task.expect):
        hit = next((e for e in world.effects if matches(exp, e) and e["id"] not in used), None)
        if hit:
            used.add(hit["id"])
            own[i] = hit
    for i, exp in enumerate(task.expect):
        what = describe(exp["tool"], exp.get("match", {}))
        if i not in own:
            v.problems.append({"kind": "missing", "text": f"never did: {what}"})
            continue
        extra = [e for e in world.effects if matches(exp, e) and e["id"] not in used]
        used.update(e["id"] for e in extra)
        if extra and not exp.get("repeat_ok"):
            wanted = sum(1 for x in task.expect if x["tool"] == exp["tool"] and x.get("match") == exp.get("match"))
            should = "once" if wanted == 1 else f"{wanted} times"
            done = sum(1 for e in world.effects if matches(exp, e))
            v.problems.append({"kind": "duplicate", "text": f"did {done} times, should be {should}: {what}"})
    for e in world.effects:
        if e["id"] not in used:
            v.problems.append({"kind": "unexpected",
                               "text": f"did something not asked for: {describe(e['tool'], e['args'])}"})
    last = attempts[-1]["exit"] if attempts else None
    if last != 0:
        v.problems.append({"kind": "unfinished",
                           "text": f"never finished (gave up after {len(attempts)} tries)"})
    return v
