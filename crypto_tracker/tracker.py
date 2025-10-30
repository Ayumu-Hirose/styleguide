"""Main price arbitrage tracking logic.

This module contains the core logic for comparing prices between exchanges
and calculating arbitrage opportunities.
"""

from dataclasses import dataclass
from typing import Optional
from .bybit_client import BybitClient
from .hyperliquid_client import HyperliquidClient


@dataclass
class PriceComparison:
    """Data class for storing price comparison results."""

    symbol: str
    bybit_price: Optional[float]
    hyperliquid_price: Optional[float]
    price_diff: Optional[float]
    price_diff_percentage: Optional[float]
    arbitrage_direction: Optional[str]  # 'bybit_to_hyperliquid' or 'hyperliquid_to_bybit'

    def __str__(self) -> str:
        """Format price comparison as a readable string."""
        if self.bybit_price is None or self.hyperliquid_price is None:
            return f"{self.symbol}: Unable to fetch prices"

        direction_arrow = "→" if self.arbitrage_direction == "bybit_to_hyperliquid" else "←"
        sign = "+" if self.price_diff and self.price_diff > 0 else ""

        return (
            f"{self.symbol:12} | "
            f"Bybit: ${self.bybit_price:>12,.2f} {direction_arrow} "
            f"Hyperliquid: ${self.hyperliquid_price:>12,.2f} | "
            f"Diff: {sign}{self.price_diff:>10,.2f} "
            f"({sign}{self.price_diff_percentage:>6.2f}%)"
        )


class ArbitrageTracker:
    """Main tracker class for monitoring arbitrage opportunities."""

    def __init__(self):
        """Initialize the arbitrage tracker with API clients."""
        self.bybit_client = BybitClient()
        self.hyperliquid_client = HyperliquidClient()

    def compare_prices(self, bybit_symbol: str) -> PriceComparison:
        """Compare prices for a symbol between Bybit and Hyperliquid.

        Args:
            bybit_symbol: Symbol in Bybit format (e.g., 'BTCUSDT')

        Returns:
            PriceComparison object with comparison results.
        """
        # Get price from Bybit
        bybit_price = self.bybit_client.get_ticker_price(bybit_symbol)

        # Convert symbol format and get price from Hyperliquid
        hyperliquid_symbol = self.hyperliquid_client.normalize_symbol(bybit_symbol)
        hyperliquid_price = self.hyperliquid_client.get_ticker_price(hyperliquid_symbol)

        # Calculate price difference
        price_diff = None
        price_diff_percentage = None
        arbitrage_direction = None

        if bybit_price is not None and hyperliquid_price is not None:
            price_diff = hyperliquid_price - bybit_price
            price_diff_percentage = (price_diff / bybit_price) * 100

            # Determine arbitrage direction (buy low, sell high)
            if price_diff > 0:
                # Hyperliquid is more expensive, buy on Bybit, sell on Hyperliquid
                arbitrage_direction = "bybit_to_hyperliquid"
            else:
                # Bybit is more expensive, buy on Hyperliquid, sell on Bybit
                arbitrage_direction = "hyperliquid_to_bybit"

        return PriceComparison(
            symbol=bybit_symbol,
            bybit_price=bybit_price,
            hyperliquid_price=hyperliquid_price,
            price_diff=price_diff,
            price_diff_percentage=price_diff_percentage,
            arbitrage_direction=arbitrage_direction
        )

    def track_symbols(self, symbols: list[str]) -> list[PriceComparison]:
        """Track multiple symbols and return comparisons.

        Args:
            symbols: List of symbols in Bybit format.

        Returns:
            List of PriceComparison objects sorted by absolute price difference percentage.
        """
        comparisons = []
        for symbol in symbols:
            comparison = self.compare_prices(symbol)
            comparisons.append(comparison)

        # Sort by absolute price difference percentage (highest opportunities first)
        comparisons.sort(
            key=lambda x: abs(x.price_diff_percentage) if x.price_diff_percentage else 0,
            reverse=True
        )

        return comparisons

    def display_comparisons(self, comparisons: list[PriceComparison]) -> None:
        """Display price comparisons in a formatted table.

        Args:
            comparisons: List of PriceComparison objects to display.
        """
        print("\n" + "=" * 100)
        print("CRYPTO PRICE ARBITRAGE TRACKER - Bybit vs Hyperliquid")
        print("=" * 100)
        print(f"{'Symbol':<12} | {'Bybit Price':<20} {'Hyperliquid Price':<20} | {'Price Difference':<25}")
        print("-" * 100)

        for comparison in comparisons:
            print(comparison)

        print("=" * 100)
        print(f"\nTracked {len(comparisons)} symbols")
        print("Arrow direction (→/←) indicates arbitrage opportunity direction")
        print("→: Buy on Bybit, Sell on Hyperliquid")
        print("←: Buy on Hyperliquid, Sell on Bybit\n")
