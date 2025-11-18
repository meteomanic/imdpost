"""Interpolation helpers for lite package using wrf.interplevel if available."""
try:
    from wrf import interplevel, getvar
except Exception:
    def interplevel(*args, **kwargs):
        raise ImportError('wrf-python interplevel required')
def interp_uv_to_pressure(wrf_files, timeidx, target_hpa):
    ua = getvar(wrf_files, 'ua', timeidx=timeidx)
    va = getvar(wrf_files, 'va', timeidx=timeidx)
    p = getvar(wrf_files, 'pressure', timeidx=timeidx)
    target_pa = target_hpa * 100.0
    u_lev = interplevel(ua, p, target_pa)
    v_lev = interplevel(va, p, target_pa)
    return u_lev, v_lev
