"""Moisture diagnostics for lite package"""
import numpy as np
from wrf import to_np

def moisture_transport_from_q(q, u, v):
    """Return moisture transport vectors q*u and q*v (q expected as specific humidity)"""
    return to_np(q) * to_np(u), to_np(q) * to_np(v)

def moisture_flux_divergence(q, u, v, lats, lons):
    """Compute divergence of moisture flux (d(q*u)/dx + d(q*v)/dy)."""
    # q,u,v are arrays in shape (ny,nx)
    qt = to_np(q) * to_np(u)
    qv = to_np(q) * to_np(v)
    R = 6371000.0
    lat0 = lats.mean()
    dx = np.deg2rad(np.gradient(lons, axis=1)) * R * np.cos(np.deg2rad(lat0))
    dy = np.deg2rad(np.gradient(lats, axis=0)) * R
    dqx_dx = np.gradient(qt, axis=1) / dx
    dqy_dy = np.gradient(qv, axis=0) / dy
    return dqx_dx + dqy_dy
