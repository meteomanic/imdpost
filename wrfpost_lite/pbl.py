"""PBL and related diagnostics for lite package"""
import numpy as np
from wrf import getvar, to_np

def get_pblh(wrf_files, timeidx=0):
    try:
        return getvar(wrf_files, 'PBLH', timeidx=timeidx)
    except Exception:
        # If PBLH not present, return None
        return None

def ventilation_coefficient(u10, pblh):
    """Ventilation coefficient = U10 (m/s) * PBLH (m) -> m^2/s"""
    return to_np(u10) * to_np(pblh)
