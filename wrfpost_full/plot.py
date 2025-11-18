"""Plotting helpers for full package with configurable plot options."""
import matplotlib.pyplot as plt
import cartopy.crs as ccrs
from wrf import latlon_coords, get_cartopy, to_np, getvar
from .levels import interp_uv_to_pressure
from .dynamics import wind_speed, vorticity
from typing import Optional, Sequence

class PlotOptions:
    def __init__(self, cmap: Optional[str]=None, vmin: Optional[float]=None, vmax: Optional[float]=None, levels: Optional[Sequence]=None, scale: str='linear'):
        self.cmap = cmap
        self.vmin = vmin
        self.vmax = vmax
        self.levels = levels
        self.scale = scale

class Plotter:
    def __init__(self, wrf_files):
        self.wrf_files = wrf_files

    def plot_pressure_wind(self, p_level=850, timeidx=0, barb_stride=6, options: PlotOptions=None):
        u, v = interp_uv_to_pressure(self.wrf_files, timeidx, p_level)
        wspd = wind_speed(u, v)
        mslp = getvar(self.wrf_files, 'mslp', timeidx=timeidx)
        lats, lons = latlon_coords(u)
        proj = get_cartopy(u)

        fig = plt.figure(figsize=(12,8))
        ax = plt.axes(projection=proj)
        ax.coastlines(resolution='50m')
        ax.set_title(f"{p_level} hPa wind speed (shaded) + barbs + MSLP")

        data = to_np(wspd)
        opts = options or PlotOptions()
        if opts.levels is not None:
            cf = ax.contourf(to_np(lons), to_np(lats), data, levels=opts.levels,
                             transform=ccrs.PlateCarree(), cmap=opts.cmap)
        else:
            cf = ax.contourf(to_np(lons), to_np(lats), data, transform=ccrs.PlateCarree(),
                             cmap=opts.cmap, vmin=opts.vmin, vmax=opts.vmax)
        plt.colorbar(cf, ax=ax, label='m/s')

        ax.barbs(to_np(lons)[::barb_stride, ::barb_stride],
                 to_np(lats)[::barb_stride, ::barb_stride],
                 to_np(u)[::barb_stride, ::barb_stride],
                 to_np(v)[::barb_stride, ::barb_stride],
                 transform=ccrs.PlateCarree(), length=5)

        cs = ax.contour(to_np(lons), to_np(lats), to_np(mslp)/100.0,
                        transform=ccrs.PlateCarree(), colors='k', linewidths=1)
        ax.clabel(cs, fmt='%1.0f')

        try:
            vort = vorticity(u, v)
            ax.contour(to_np(lons), to_np(lats), to_np(vort), transform=ccrs.PlateCarree(), cmap='bwr', levels=9, alpha=0.7)
        except Exception:
            pass

        plt.show()
