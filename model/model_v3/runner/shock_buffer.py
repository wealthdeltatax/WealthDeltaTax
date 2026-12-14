"""Throwaway (407c merge test; never merged): the lever `shock_buffer`, off by default and read by nothing, so no number changes."""


def setting(levers):
    """The lever `shock_buffer`, checked: None for 'off' (default), 'on' otherwise."""
    v = levers.get('shock_buffer', 'off')
    if v not in ('off', 'on'):
        raise ValueError(f"shock_buffer must be 'off' or 'on', not {v!r}")
    return None if v == 'off' else v
