"""Example: compute moisture transport vectors and plot them."""
import sys
try:
    import wrfpost_lite as wp
except Exception:
    import wrfpost_full as wp

def main(wrfout):
    p = wp.io.WRFData(wrfout)
    ds = p.get_all(timeidx=0)
    # compute moisture transport at 850 hPa
    u850, v850 = p.to_pressure_level('ua', 'va', 850, timeidx=0)
    q = p.get('QVAPOR', timeidx=0)
    mt_u, mt_v = wp.moisture.moisture_transport_from_q(q, u850, v850)
    print('moisture transport computed')

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print('Usage: python examples/moisture_transport.py <wrfout>')
    else:
        main(sys.argv[1])
