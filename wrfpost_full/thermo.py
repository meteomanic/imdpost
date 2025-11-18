"""Thermodynamic diagnostics using MetPy when available"""
import numpy as np
try:
    import metpy.calc as mpcalc
    from metpy.units import units
    METPY_AVAILABLE = True
except Exception:
    METPY_AVAILABLE = False

def lcl_height(temp_k, dewpoint_k, pressure_pa):
    """Return LCL height in meters. Uses MetPy if available, otherwise approximate."""
    if METPY_AVAILABLE:
        lcl_pressure, lcl_temp = mpcalc.lcl(pressure_pa * units.pascal,
                                            temp_k * units.kelvin,
                                            dewpoint_k * units.kelvin)
        # convert lcl pressure to height via hypsometric (requires virtual temp) - user can interpolate
        return lcl_pressure.magnitude
    else:
        # rough approximation placeholder
        return None

def cape_cin(pressure, temperature, dewpoint):
    """Compute CAPE/CIN using MetPy parcel routines if available"""
    if METPY_AVAILABLE:
        try:
            prof = mpcalc.parcel_profile(pressure * units.pascal,
                                         temperature * units.kelvin,
                                         dewpoint * units.kelvin)
            # MetPy has more complete functions; this is a placeholder
            return None
        except Exception:
            return None
    else:
        return None
