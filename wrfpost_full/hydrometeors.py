"""Hydrometeor diagnostics (PWAT, precipitation, cloud fraction)"""
from wrf import getvar, to_np

def pwat(wrf_files, timeidx=0):
    try:
        return getvar(wrf_files, 'PWAT', timeidx=timeidx)
    except Exception:
        return None

def precip_total(wrf_files, timeidx=0):
    try:
        r = getvar(wrf_files, 'RAINNC', timeidx=timeidx) + getvar(wrf_files, 'RAINC', timeidx=timeidx)
        return to_np(r)
    except Exception:
        return None
