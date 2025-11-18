"""I/O helpers for wrfpost_lite using wrf-python or xarray if available.
Enhancements:
- Accept a single wrf file, a list of files, or a directory containing wrfout files.
- Provides helper to get sorted file list and to read variables across multiple files.
"""
from typing import Any, Dict, List, Union
import os, glob
try:
    from wrf import getvar, extract_times, to_np
except Exception:
    # In lite mode, wrf-python is optional. Raise only when used.
    def getvar(*args, **kwargs):
        raise ImportError('wrf-python required for getvar; install wrf-python or use xarray')
    def extract_times(*args, **kwargs):
        raise ImportError('wrf-python required for extract_times; install wrf-python')
    def to_np(x): return x

def _files_from_input(wrf_input: Union[str, List[str]]):
    """Return sorted list of files.
    - If input is a directory, return all files starting with 'wrfout_' sorted.
    - If input is a single file or a glob pattern, expand it.
    - If input is a list, return the list (sorted).
    """
    if isinstance(wrf_input, list):
        return sorted(wrf_input)
    if os.path.isdir(wrf_input):
        files = sorted(glob.glob(os.path.join(wrf_input, 'wrfout_*')))
        return files
    # glob expansion for single string
    files = sorted(glob.glob(wrf_input))
    if files:
        return files
    # fallback: assume it's a single file path
    return [wrf_input]

class WRFData:
    def __init__(self, wrf_input: Union[str, List[str]]):
        """wrf_input can be:
        - a directory containing many wrfout files
        - a glob pattern (e.g. '/data/wrfout_d01_*')
        - a single filename
        - a list of filenames
        """
        self.files = _files_from_input(wrf_input)

    def file_list(self):
        return self.files

    def get(self, varname: str, timeidx=0, fileidx=0):
        """Get variable via wrf.getvar from a specific file index (default first file).
        For multi-file handling, user may iterate over fileidx.
        """
        wrf_file = self.files[fileidx]
        return getvar(wrf_file, varname, timeidx=timeidx)

    def get_all(self, timeidx=0, fileidx=0) -> Dict[str, Any]:
        """Return a dict with common variables (ua, va, pressure, mslp, qv) from a specific file/time."""
        return {
            'ua': self.get('ua', timeidx=timeidx, fileidx=fileidx),
            'va': self.get('va', timeidx=timeidx, fileidx=fileidx),
            'p': self.get('pressure', timeidx=timeidx, fileidx=fileidx),
            'mslp': self.get('mslp', timeidx=timeidx, fileidx=fileidx),
            'qv': self.get('QVAPOR', timeidx=timeidx, fileidx=fileidx)
        }

    def to_pressure_level(self, u_name, v_name, level_hpa, timeidx=0, fileidx=0):
        """Convenience wrapper; implemented in levels module."""
        from .levels import interp_uv_to_pressure
        return interp_uv_to_pressure(self.files[fileidx], timeidx, level_hpa)

    def available_variables(self, fileidx=0):
        """Return a list of variable names available in the wrf file (uses getvar keys).
        Note: this is a lightweight implementation that queries some common vars.
        """
        wrf_file = self.files[fileidx]
        common = ['ua','va','pressure','mslp','QVAPOR','PBLH','RAINC','RAINNC','U10','V10','T','TD']
        available = []
        for v in common:
            try:
                getvar(wrf_file, v, timeidx=0)
                available.append(v)
            except Exception:
                pass
        return available
