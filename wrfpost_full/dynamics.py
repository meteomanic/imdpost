"""Dynamics diagnostics for full package using wrf-python helpers where available"""
import numpy as np
from wrf import to_np, getvar, latlon_coords, vorticity as wrf_vorticity, divergence as wrf_divergence

def wind_speed(u, v):
    return np.sqrt(to_np(u)**2 + to_np(v)**2)

def bulk_shear(u_top, v_top, u_bot, v_bot):
    du = to_np(u_top) - to_np(u_bot)
    dv = to_np(v_top) - to_np(v_bot)
    return np.sqrt(du*du + dv*dv)

def vorticity(u, v, dx=None, dy=None):
    """Use wrf.vorticity if available, otherwise fallback to approx."""
    try:
        return wrf_vorticity(u, v)
    except Exception:
        # fallback: approximate
        lats, lons = latlon_coords(u)
        lat = to_np(lats)
        lon = to_np(lons)
        R = 6371000.0
        lat0 = lat.mean()
        dx = np.deg2rad(np.gradient(lon, axis=1)) * R * np.cos(np.deg2rad(lat0))
        dy = np.deg2rad(np.gradient(lat, axis=0)) * R
        dv_dx = np.gradient(to_np(v), axis=1) / dx
        du_dy = np.gradient(to_np(u), axis=0) / dy
        return dv_dx - du_dy

def divergence(u, v):
    try:
        return wrf_divergence(u, v)
    except Exception:
        # fallback approximate
        lats, lons = latlon_coords(u)
        lat = to_np(lats)
        lon = to_np(lons)
        R = 6371000.0
        lat0 = lat.mean()
        dx = np.deg2rad(np.gradient(lon, axis=1)) * R * np.cos(np.deg2rad(lat0))
        dy = np.deg2rad(np.gradient(lat, axis=0)) * R
        du_dx = np.gradient(to_np(u), axis=1) / dx
        dv_dy = np.gradient(to_np(v), axis=0) / dy
        return du_dx + dv_dy
