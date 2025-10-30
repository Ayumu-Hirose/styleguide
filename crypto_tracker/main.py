#!/usr/bin/env python3
"""Main entry point for the Crypto Price Arbitrage Tracker.

This script provides a command-line interface for tracking price differences
between Bybit and Hyperliquid cryptocurrency exchanges.
"""

import argparse
import sys
import time
from .tracker import ArbitrageTracker


# Default symbols to track (popular cryptocurrencies)
DEFAULT_SYMBOLS = [
    'BTCUSDT',
    'ETHUSDT',
    'SOLUSDT',
    'BNBUSDT',
    'XRPUSDT',
    'ADAUSDT',
    'DOGEUSDT',
    'AVAXUSDT',
    'MATICUSDT',
    'LINKUSDT',
]


def main():
    """Main function to run the arbitrage tracker."""
    parser = argparse.ArgumentParser(
        description='Track cryptocurrency price differences between Bybit and Hyperliquid',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Track default symbols once
  python -m crypto_tracker.main

  # Track specific symbols
  python -m crypto_tracker.main --symbols BTCUSDT ETHUSDT SOLUSDT

  # Continuous tracking with 10-second refresh
  python -m crypto_tracker.main --watch --interval 10

  # Track custom symbols continuously
  python -m crypto_tracker.main --symbols BTCUSDT ETHUSDT --watch --interval 5
        """
    )

    parser.add_argument(
        '--symbols',
        nargs='+',
        default=DEFAULT_SYMBOLS,
        help='List of symbols to track (Bybit format, e.g., BTCUSDT ETHUSDT)'
    )

    parser.add_argument(
        '--watch',
        action='store_true',
        help='Continuously track prices (refreshes at specified interval)'
    )

    parser.add_argument(
        '--interval',
        type=int,
        default=30,
        help='Refresh interval in seconds for watch mode (default: 30)'
    )

    args = parser.parse_args()

    # Initialize tracker
    tracker = ArbitrageTracker()

    try:
        if args.watch:
            # Continuous tracking mode
            print(f"Starting continuous tracking (refresh every {args.interval} seconds)")
            print("Press Ctrl+C to stop\n")

            while True:
                comparisons = tracker.track_symbols(args.symbols)
                tracker.display_comparisons(comparisons)

                # Wait for next refresh
                time.sleep(args.interval)

                # Clear screen for better readability (optional)
                # print("\033[2J\033[H", end="")  # Uncomment to clear screen

        else:
            # Single tracking run
            comparisons = tracker.track_symbols(args.symbols)
            tracker.display_comparisons(comparisons)

    except KeyboardInterrupt:
        print("\n\nTracking stopped by user.")
        sys.exit(0)
    except Exception as e:
        print(f"\nError: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()
