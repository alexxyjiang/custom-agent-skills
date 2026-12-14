"""One analytical-worker policy shared by routing and synthesis auditing.
分流和综合审计共用分析人数规则。
"""


def allocation(kinds, complex_task, workers=None, pools=None):
    substantive = {k for k in kinds if k != "auxiliary"}
    mixed = "paper" in substantive and bool(substantive & {"document", "industry"})
    limit = 10 if mixed else 5
    if not complex_task:
        if pools or workers not in (None, 0) or isinstance(workers, bool):
            raise ValueError("simple routes do not allocate analytical workers")
        return {"mixed": mixed, "limit": limit, "workers": 0, "pools": {}}
    if pools is None:
        n = workers if workers is not None else (4 if mixed else 3)
        if type(n) is not int or not 2 <= n <= limit:
            raise ValueError("analytical worker total outside route limit")
        pools = {"paper": (n + 1) // 2, "document": n // 2} if mixed else {"paper" if "paper" in substantive else "document": n}
    if not isinstance(pools, dict):
        raise ValueError("pools must be an object")
    expected = {"paper", "document"} if mixed else {"paper" if "paper" in substantive else "document"}
    if set(pools) != expected or any(type(n) is not int or not 1 <= n <= 5 for n in pools.values()):
        raise ValueError("each relevant source pool must have 1–5 workers; pure routes have one pool")
    n = sum(pools.values())
    if not 2 <= n <= limit or (workers is not None and (type(workers) is not int or workers != n)):
        raise ValueError("pool counts must match total and route limit")
    return {"mixed": mixed, "limit": limit, "workers": n, "pools": dict(pools)}
