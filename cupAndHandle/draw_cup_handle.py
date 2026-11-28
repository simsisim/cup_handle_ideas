"""
Standalone Cup-with-Handle chart drawer (thin CLI wrapper).

The chart itself is built by src/patterns/cup_handle_chart.py in the
dashboard-screener repo — the SAME code the dashboard's Patterns tab uses,
so the picture is always in step with the detector. This script just saves
it to a PNG.

Usage:
    python3 draw_cup_handle.py ETN EXPD GD BOE            # default preset
    python3 draw_cup_handle.py --preset strict AAPL
    python3 draw_cup_handle.py --outdir charts ETN
"""
import argparse
import sys
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

DASH = Path(__file__).resolve().parents[3] / 'dashboard-screener'   # sandBox/../dashboard-screener
sys.path.insert(0, str(DASH))
import config                                             # noqa: E402
from src import data_loader                               # noqa: E402
from src.patterns import cup_handle_chart                 # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('tickers', nargs='+')
    ap.add_argument('--preset', default='default',
                    choices=list(config.CUPHANDLE_PRESETS))
    ap.add_argument('--outdir',
                    default=str(Path(__file__).resolve().parent / 'charts'))
    args = ap.parse_args()

    data = data_loader.load_price_matrices([t.upper() for t in args.tickers],
                                           use_batch=True, verbose=False)
    outdir = Path(args.outdir)
    outdir.mkdir(parents=True, exist_ok=True)

    for t in (t.upper() for t in args.tickers):
        fig = cup_handle_chart.figure(t, args.preset, data)
        if fig is None:
            print(f'{t}: no {args.preset} cup & handle')
            continue
        out = outdir / f'cwh_{t}_{args.preset}.png'
        fig.savefig(out, dpi=110)
        plt.close(fig)
        print(f'{t}: {args.preset} cup & handle  ->  {out}')


if __name__ == '__main__':
    main()
