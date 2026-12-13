"""Optional Python 3.10+ policy checks. No host calls or permission grants."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def settings(values=None):
    try:
        defaults = json.loads((ROOT/"settings.json").read_text(encoding="utf-8"))
        if values is not None and not isinstance(values, dict):
            raise ValueError
        for data in (defaults, defaults | (values or {})):
            if (set(data) != {"policy", "verbosity"}
                    or data["policy"] not in ("never", "ask", "auto", "always")
                    or data["verbosity"] not in ("quiet", "compact", "verbose")):
                raise ValueError
        return ("never" if defaults["policy"] == "never" else data["policy"]), data["verbosity"]
    except (OSError, ValueError, TypeError, KeyError):
        pass
    return "never", "compact"


def signal(prompt):
    """Partial English regression hints only. Never authorize or lower risk."""
    rules = json.loads((ROOT/"references/priority.json").read_text())
    return next((tier for tier, pattern in rules["signals"].items()
                 if re.search(pattern, " ".join(prompt.split()), re.I)), "clarify")


def route(*, mode="auto", policy=None, source=None, host=False, live=False,
          capable=False, benefit=False, simple=False, nested=False,
          prohibited=False, effort_ok=False):
    if mode == "recommend":
        return "advice"
    if mode not in ("auto", "delegate"):
        return "blocked"
    if any(type(flag) is not bool for flag in
           (host, live, capable, benefit, simple, nested, prohibited, effort_ok)):
        return "blocked"
    policy = settings(None if policy is None else {"policy": policy})[0]
    allowed = (host and not nested and not prohibited
               and policy in ("auto", "ask", "always")
               and (source in ("project", "session", "user") or mode == "delegate"))
    eligible = allowed and live and effort_ok
    if mode == "delegate":
        return "worker" if eligible else "blocked"
    if eligible and (not capable or (benefit and not simple)):
        return "worker"
    if capable:
        return "direct"
    if (policy == "ask" and host and live and effort_ok and source is None
            and not nested and not prohibited):
        return "ask"
    return "blocked"


def recover(mode, capable, effects_reconciled):
    return "direct" if mode == "auto" and capable and effects_reconciled else "stop"
