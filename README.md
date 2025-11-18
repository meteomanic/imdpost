# wrfpost (lite + full)

This repository contains two sibling Python packages with the same API:
- `wrfpost_lite` — Operational, lightweight version (minimal dependencies)
- `wrfpost_full` — Research-grade version (depends on `metpy`, `wrf-python`)

Use one or the other depending on your environment:

```python
# operational / light
import wrfpost_lite as wp

# or research / full
import wrfpost_full as wp
```

## Contents
- `wrfpost_lite/` — lightweight implementations (xarray, numpy)
- `wrfpost_full/` — full-feature implementations (MetPy, wrf-python)
- `examples/` — runnable examples
- `docs/` — basic docs and tutorials
- `tests/` — simple unit tests (placeholders)

## Quickstart (after uploading to GitHub)
```bash
# clone then install the package of your choice
pip install -e wrfpost_lite
# or
pip install -e wrfpost_full
```

## License
MIT
