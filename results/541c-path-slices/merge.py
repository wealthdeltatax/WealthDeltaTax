"""541c: join the slices of one walk. Every array, scalar and string reachable from the walk's objects is collected by its place; the joined object takes, place by place, the concatenation along the axis whose length follows the slice's
paths. A place that differs between slices without such an axis is reported: it is a read across paths. The other slices' arrays are files read in place, and the zero records of a death stay untouched memory (540c)."""
import pickle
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


def save(places, folder):
    """A slice's `collect` to `folder`: one .npy a numeric array (once, however many places hold it), the rest in places.pkl."""
    folder.mkdir(parents=True, exist_ok=True)
    held, out = {}, {}
    for at, v in places.items():
        if isinstance(v, np.ndarray) and v.ndim and v.size and not v.dtype.hasobject:
            if id(v) not in held:
                held[id(v)] = f'{len(held)}.npy'
                np.save(folder / held[id(v)], v)
            out[at] = ('npy', held[id(v)])
        else:
            out[at] = ('as', v)
    with open(folder / 'places.pkl', 'wb') as fh:
        pickle.dump(out, fh, protocol=5)


def load(folder):
    with open(folder / 'places.pkl', 'rb') as fh:
        out = pickle.load(fh)
    return {at: np.load(folder / v, mmap_mode='r') if kind == 'npy' else v for at, (kind, v) in out.items()}


def axis_of(shapes, sizes):
    """The one axis whose length is a fixed multiple of each slice's paths and differs between slices; None if there is none. The slices must differ in size (`parts`)."""
    if len({len(s) for s in shapes}) != 1:
        return None
    for i in range(len(shapes[0])):
        n = [s[i] for s in shapes]
        if len(set(n)) > 1 and len({v / p for v, p in zip(n, sizes)}) == 1:
            return i
    return None


def parts(paths, k):
    """`paths` in `k` slices as near equal as may be, no two the same size (248, 249, 251, 252 for 1,000 in 4): the sizes name the path axis."""
    base = paths // k
    out = [base + i - k // 2 for i in range(k)]
    if k % 2 == 0:
        out = [v + (i >= k // 2) for i, v in enumerate(out)]
    out[-1] += paths - sum(out)
    assert len(set(out)) == k and min(out) > 0 and sum(out) == paths, (paths, k, out)
    return out


def _any_bytes(v):
    """Not all +0: a -0.0 counts, so a join writes it."""
    return bool(v.any()) or (v.dtype.kind == 'f' and bool(np.signbit(v).any()))


def concat(vals, axis):
    """np.concatenate, but along the last of three axes a (year, line) with nothing but zeros is not written, and the zeros are asked for without huge pages."""
    first = vals[0]
    if not (first.ndim == 3 and axis == 2):
        return np.concatenate(vals, axis=axis)
    shape = first.shape[:2] + (sum(v.shape[2] for v in vals),)
    held = np._core.multiarray._set_madvise_hugepage(False)
    try:
        out = np.zeros(shape, np.result_type(*vals))
    finally:
        np._core.multiarray._set_madvise_hugepage(held)
    off = 0
    for v in vals:
        n = v.shape[2]
        for t in range(shape[0]):
            row = np.asarray(v[t])
            use = row.any(axis=1) | (np.signbit(row).any(axis=1) if row.dtype.kind == 'f' else False)
            if use.all():
                out[t, :, off:off + n] = row
            elif use.any():
                out[t, use, off:off + n] = row[use]
        off += n
    return out


def join(x, others, sizes, report, at=(), memo=None):
    """`x` (slice 0's object) with the other slices' places (`others`, from `load`) joined in. `report`: differs, missing, joined (a count)."""
    memo = {} if memo is None else memo
    if isinstance(x, np.ndarray):
        if id(x) in memo:
            return memo[id(x)][1]
        vals = [x] + [o.get(at, KeyError) for o in others]
        new = x
        if any(v is KeyError for v in vals):
            report['missing'].append(at)
        else:
            shapes = [np.shape(v) for v in vals]
            i = axis_of(shapes, sizes)
            if i is not None:
                new = concat(vals, i)
                report['joined'] += 1
            elif not (len(set(shapes)) == 1 and all(np.asarray(v).tobytes() == x.tobytes() for v in vals[1:])):
                report['differs'].append((at, shapes))
        memo[id(x)] = (x, new)                                                       # one array held in two places stays one
        return new
    if leaf(x):
        vals = [x] + [o.get(at, KeyError) for o in others]
        if any(v is KeyError for v in vals):
            report['missing'].append(at)
        elif any(v != x and not (v != v and x != x) for v in vals[1:]):
            report['differs'].append((at, vals))
        return x
    if isinstance(x, SKIP):
        return x
    if id(x) in memo:
        return memo[id(x)][1]
    memo[id(x)] = (x, x)
    new = {k: join(v, others, sizes, report, at + (k,), memo) for k, v in kids(x)}
    out = x
    if isinstance(x, (dict, list)):
        for k, v in new.items():
            x[k] = v
    elif isinstance(x, tuple):
        out = type(x)(*new.values()) if hasattr(x, '_fields') else type(x)(new.values())
        memo[id(x)] = (x, out)
    else:
        for k, v in new.items():
            if v is not getattr(x, k):
                object.__setattr__(x, k, v)
    return out
