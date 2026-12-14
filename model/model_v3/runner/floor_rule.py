"""Throwaway (407c merge test; never merged): the lever `fund_floor`, off by default and read by nothing, so no number changes."""


def setting(levers):
    """The lever `fund_floor`, checked: None for 'off' (default), 'on' otherwise."""
    v = levers.get('fund_floor', 'off')
    if v not in ('off', 'on'):
        raise ValueError(f"fund_floor must be 'off' or 'on', not {v!r}")
    return None if v == 'off' else v
