"""Eligibility policy only; classification and timing still need actual source inspection."""
import math


def decide(kind, automatic_advance=False, stable_seconds=None, needed=False, changes=True):
    if kind not in {"animation", "gif", "video", "static", "quasi-static"}:
        raise ValueError("unknown content kind")
    for value in (automatic_advance, needed, changes):
        if type(value) is not bool:
            raise ValueError("policy flags must be boolean")
    if kind in {"animation", "gif", "video"}:
        return {"capture": False, "reason": "inherent-motion-excluded"}
    if not automatic_advance or not changes or kind == "static":
        return {"capture": False, "reason": "unchanged-or-manual-excluded"}
    if stable_seconds is None:
        return {"capture": False, "reason": "timing-unknown-inspect-first"}
    if isinstance(stable_seconds, bool) or not isinstance(stable_seconds, (int, float)) or not math.isfinite(stable_seconds) or stable_seconds < 0:
        raise ValueError("timing must be finite nonnegative seconds")
    if stable_seconds >= 8:
        return {"capture": False, "reason": "not-strictly-below-eight-seconds"}
    return {"capture": needed, "reason": "needed-fast-quasi-static-state" if needed else "eligible-but-not-needed"}
