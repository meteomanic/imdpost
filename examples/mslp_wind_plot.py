"""Example: plot MSLP and 850 hPa wind using user-configurable options and directory of wrfouts.

Usage:
    python examples/mslp_wind_plot.py /path/to/wrfout_dir
"""
import sys, yaml
try:
    import wrfpost_lite as wp
except Exception:
    import wrfpost_full as wp

def main(wrfout_dir):
    # load config variables
    cfg = {}
    try:
        with open('config/variables.yml') as fh:
            cfg = yaml.safe_load(fh)
    except Exception:
        pass

    plot_opts = None
    # example: extract options for wind_850 if present
    if cfg.get('variables'):
        for v in cfg['variables']:
            if v['name'] == 'wind_850':
                opts = v.get('plot', {})
                plot_opts = wp.plot.PlotOptions(cmap=opts.get('cmap'), vmin=opts.get('vmin'), vmax=opts.get('vmax'))

    p = wp.io.WRFData(wrfout_dir)
    plotter = wp.plot.Plotter(p.file_list())
    plotter.plot_pressure_wind(850, timeidx=0, options=plot_opts)

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print('Usage: python examples/mslp_wind_plot.py <wrfout_directory_or_pattern>')
    else:
        main(sys.argv[1])
