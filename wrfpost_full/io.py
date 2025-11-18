"""I/O helpers for the full package using wrf-python.
Accept directory/glob/list of wrfout files and provide helpers for multi-file runs.
"""
from typing import Any, Dict, List, Union
import os, glob
from wrf import getvar, extract_times, to_np

def _files_from_input(wrf_input: Union[str, List[str]]):
    if isinstance(wrf_input, list):
        return sorted(wrf_input)
    if os.path.isdir(wrf_input):
        files = sorted(glob.glob(os.path.join(wrf_input, 'wrfout_*')))
        return files
    files = sorted(glob.glob(wrf_input))
    if files:
        return files
    return [wrf_input]

class WRFData:
    def __init__(self, wrf_input: Union[str, List[str]]):
        self.files = _files_from_input(wrf_input)

    def file_list(self):
        return self.files

    def get(self, varname: str, timeidx=0, fileidx=0):
        wrf_file = self.files[fileidx]
        return getvar(wrf_file, varname, timeidx=timeidx)

    def get_all(self, timeidx=0, fileidx=0) -> Dict[str, Any]:
        return {
            'ua': self.get('ua', timeidx=timeidx, fileidx=fileidx),
            'va': self.get('va', timeidx=timeidx, fileidx=fileidx),
            'p': self.get('pressure', timeidx=timeidx, fileidx=fileidx),
            'mslp': self.get('mslp', timeidx=timeidx, fileidx=fileidx),
            'qv': self.get('QVAPOR', timeidx=timeidx, fileidx=fileidx)
        }

    def to_pressure_level(self, u_name, v_name, level_hpa, timeidx=0, fileidx=0):
        from .levels import interp_uv_to_pressure
        return interp_uv_to_pressure(self.files[fileidx], timeidx, level_hpa)

    def available_variables(self, fileidx=0):
        wrf_file = self.files[fileidx]
        common = ['ua','va','pressure','mslp','QVAPOR','PBLH','RAINC','RAINNC','U10','V10','T','TD','PWAT']
        available = []
        for v in common:
            try:
                getvar(wrf_file, v, timeidx=0)
                available.append(v)
            except Exception:
                pass
        return available
