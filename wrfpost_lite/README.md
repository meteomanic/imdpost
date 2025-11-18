wrfpost_lite
============

Lightweight operational package with a small set of diagnostics. Designed for speed.

Typical usage:

```python
import wrfpost_lite as wp
p = wp.io.WRFData('wrfout_d01')
plotter = wp.plot.Plotter('wrfout_d01')
plotter.plot_pressure_wind(850)
```
