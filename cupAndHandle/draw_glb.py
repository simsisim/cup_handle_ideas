"""
Standalone Green-Line Breakout chart drawer (thin CLI wrapper).

The chart itself is built by src/patterns/glb_chart.py in the
dashboard-screener repo — it drives the SAME record logic (glb.py) the
dashboard's Patterns tab uses, so the picture is always in step with the
scanner. This script just saves it to a PNG.

Usage:
    python3 draw_glb.py CRM                       # 3m_6w scenario
    python3 draw_glb.py --scenario 3m_2w CRM AAPL
    python3 draw_glb.py --as-of 2026-08-24 CRM    # reproduce an old signal
    python3 draw_glb.py --history 750 --outdir charts NVDA
"""
import argparse
import sys
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

DASH = Path(__file__).resolve().parents[3] / 'dashboard-screener'   # sandBox/../dashboard-screener
sys.path.insert(0, str(DASH))
import config                                                # noqa: E402
from src import data_loader                                  # noqa: E402
from src.patterns import glb_chart                           # noqa: E402

SCENARIOS = [c['name'] for c in config.GLB_PRESET_CHOICES] + ['default']


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('tickers', nargs='+')
    ap.add_argument('--scenario', default='3m_6w', choices=SCENARIOS,
                    help='GLB lookback/confirmation preset (default: 3m_6w)')
    ap.add_argument('--as-of', default=None,
                    help="'YYYY-MM-DD' cutoff for the DETECTOR — the chart "
                         'still plots (ghosted) what happened after')
    ap.add_argument('--follow', type=int, default=None,
                    help='post-cutoff bars to plot (default: all available; '
                         'only meaningful with --as-of)')
    ap.add_argument('--history', type=int, default=None,
                    help='bars of history to scan for pivots '
                         f'(default: config GLB_HISTORICAL_BARS='
                         f'{config.GLB_HISTORICAL_BARS})')
    ap.add_argument('--outdir',
                    default=str(Path(__file__).resolve().parent / 'charts'))
    args = ap.parse_args()

    if args.history is not None:
        config.GLB_HISTORICAL_BARS = args.history

    tickers = [t.upper() for t in args.tickers]
    data = data_loader.load_price_matrices(tickers, use_batch=True,
                                           verbose=False)
    outdir = Path(args.outdir)
    outdir.mkdir(parents=True, exist_ok=True)

    for t in tickers:
        fig = glb_chart.figure(t, args.scenario, data, as_of=args.as_of,
                               follow_bars=args.follow)
        if fig is None:
            print(f'{t}: no confirmed {args.scenario} green line')
            continue
        tag = args.scenario + (f'_{args.as_of}' if args.as_of else '')
        out = outdir / f'glb_{t}_{tag}.png'
        fig.savefig(out, dpi=110)
        plt.close(fig)
        print(f'{t}: {args.scenario} green line  ->  {out}')


if __name__ == '__main__':
    main()
