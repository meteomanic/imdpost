"""PBL diagnostics for full package"""
from wrf import getvar, to_np

def get_pblh(wrf_files, timeidx=0):
    try:
        return getvar(wrf_files, 'PBLH', timeidx=timeidx)
    except Exception:
        return None

def ventilation_coefficient(u10, pblh):
    return to_np(u10) * to_np(pblh)
