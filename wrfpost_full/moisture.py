"""Moisture diagnostics for full package"""
from wrf import to_np
import numpy as np

def moisture_transport_from_q(q, u, v):
    return to_np(q) * to_np(u), to_np(q) * to_np(v)

def precip_accumulation(wrf_files, start_timeidx, end_timeidx):
    """Return accumulated precipitation between time indices using 'RAINC'/'RAINNC' if available."""
    try:
        from wrf import getvar
        rainc = getvar(wrf_files, 'RAINNC', timeidx=end_timeidx)
        rain = getvar(wrf_files, 'RAINC', timeidx=end_timeidx)
        return to_np(rain) + to_np(rainc)
    except Exception:
        return None
