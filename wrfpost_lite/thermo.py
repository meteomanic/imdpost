"""Thermodynamic helpers for lite package (approximate)"""
import numpy as np

def mixing_ratio_from_q(q):
    """Assume q is specific humidity (kg/kg) and return mixing ratio (kg/kg) ~ q/(1-q)"""
    return q / (1.0 - q)

def simple_lcl(temp_k, dewpoint_k, pressure_pa):
    """Approximate LCL height using Bolton (1980) formula-derived approach; returns height in meters approx.
    This is a simple placeholder and works best for surface inputs.
    """
    # Using approximate formula for LCL temperature (Bolton 1980)
    T = temp_k
    Td = dewpoint_k
    try:
        Tl = 1.0 / (1.0/(Td - 56.0) + np.log(T/Td)/800.0) + 56.0
        # approximate using scale height
        from math import log
        g = 9.80665
        R_d = 287.05
        # assume pressure_pa at surface; compute height via hypsometric relation (approx)
        Tv = T * (1 + 0.61 * ( (T - Td)/T ))  # rough
        # This is very approximate; users should use metpy for accuracy
        return 125 * (T - Tl)
    except Exception:
        return None
