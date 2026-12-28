"""541c: join the slices of one walk. Every array, scalar and string reachable from the walk's objects is collected by its place; the joined object takes, place by place, the concatenation along the axis whose length follows the slice's
paths. A place that differs between slices without such an axis is reported: it is a read across paths."""
import types

import numpy as np

SKIP = (types.ModuleType, types.FunctionType, types.BuiltinFunctionType, types.MethodType, type)


def kids(x):
    if isinstance(x, dict):
        return list(x.items())
    if isinstance(x, (list, tuple)):
        return list(enumerate(x))
    d = dict(getattr(x, '__dict__', {}))
    for c in type(x).__mro__:
        for s in getattr(c, '__slots__', ()):
            if s != '__dict__' and hasattr(x, s):
                d[s] = getattr(x, s)
    return list(d.items())


def leaf(x):
    return x is None or isinstance(x, (np.ndarray, np.generic, int, float, str, bytes))


def collect(x, at=(), out=None, seen=None):
    out, seen = {} if out is None else out, {} if seen is None else seen
    if leaf(x):
        out[at] = x
    elif not isinstance(x, SKIP) and id(x) not in seen:
        seen[id(x)] = x
        for k, v in kids(x):
            collect(v, at + (k,), out, seen)
    return out


def axis_of(shapes, sizes):
    """The one axis whose length is a fixed multiple of each slice's paths and differs between slices; None if there is none."""
    if len({len(s) for s in shapes}) != 1:
        return None
    for i in range(len(shapes[0])):
        n = [s[i] for s in shapes]
        if len(set(n)) > 1 and len({v / p for v, p in zip(n, sizes)}) == 1:
            return i
    return None


def join(x, others, sizes, report, at=(), memo=None):
    """`x` (slice 0's object) with the other slices' leaves (`others`, their `collect` dicts) joined in."""
    memo = {} if memo is None else memo
    if leaf(x):
        vals = [x] + [o.get(at, KeyError) for o in others]
        if any(v is KeyError for v in vals):
            report['missing'].append(at)
            return x
        if isinstance(x, np.ndarray):
            shapes = [np.shape(v) for v in vals]
            i = axis_of(shapes, sizes)
            if i is not None:
                return np.concatenate(vals, axis=i)
            if len(set(shapes)) == 1 and all(np.asarray(v).tobytes() == x.tobytes() for v in vals):
                return x
            report['differs'].append((at, shapes))
            return x
        if any(v != x and not (v != v and x != x) for v in vals[1:]):
            report['differs'].append((at, vals))
        return x
    if isinstance(x, SKIP):
        return x
    if id(x) in memo:
        return memo[id(x)]
    memo[id(x)] = x
    new = {k: join(v, others, sizes, report, at + (k,), memo) for k, v in kids(x)}
    if isinstance(x, (dict, list)):
        for k, v in new.items():
            x[k] = v
    elif isinstance(x, tuple):
        memo[id(x)] = type(x)(*new.values()) if hasattr(x, '_fields') else type(x)(new.values())
    else:
        for k, v in new.items():
            if v is not getattr(x, k):
                object.__setattr__(x, k, v)
    return memo[id(x)]
