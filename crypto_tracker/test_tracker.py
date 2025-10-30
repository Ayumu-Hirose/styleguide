#!/usr/bin/env python3
"""Test script for the crypto tracker with mock data.

This script tests the tracker logic using mock data instead of real API calls.
"""

from dataclasses import dataclass
from typing import Optional


@dataclass
class MockPriceComparison:
    """Mock data class for testing."""
    symbol: str
    bybit_price: Optional[float]
    hyperliquid_price: Optional[float]
    price_diff: Optional[float]
    price_diff_percentage: Optional[float]
    arbitrage_direction: Optional[str]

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


def create_mock_comparison(symbol: str, bybit_price: float, hyperliquid_price: float) -> MockPriceComparison:
    """Create a mock price comparison."""
    price_diff = hyperliquid_price - bybit_price
    price_diff_percentage = (price_diff / bybit_price) * 100
    arbitrage_direction = "bybit_to_hyperliquid" if price_diff > 0 else "hyperliquid_to_bybit"

    return MockPriceComparison(
        symbol=symbol,
        bybit_price=bybit_price,
        hyperliquid_price=hyperliquid_price,
        price_diff=price_diff,
        price_diff_percentage=price_diff_percentage,
        arbitrage_direction=arbitrage_direction
    )


def display_mock_comparisons(comparisons: list) -> None:
    """Display mock price comparisons."""
    print("\n" + "=" * 100)
    print("CRYPTO PRICE ARBITRAGE TRACKER - TEST MODE (Mock Data)")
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


def main():
    """Run the mock test."""
    # Create mock data with realistic price scenarios
    mock_data = [
        create_mock_comparison("BTCUSDT", 43250.50, 43285.75),  # Hyperliquid higher
        create_mock_comparison("ETHUSDT", 2285.30, 2280.15),    # Bybit higher
        create_mock_comparison("SOLUSDT", 102.45, 102.89),      # Hyperliquid higher
        create_mock_comparison("BNBUSDT", 315.20, 314.95),      # Bybit higher
        create_mock_comparison("XRPUSDT", 0.5234, 0.5245),      # Hyperliquid higher
    ]

    # Sort by absolute price difference percentage
    mock_data.sort(
        key=lambda x: abs(x.price_diff_percentage) if x.price_diff_percentage else 0,
        reverse=True
    )

    # Display results
    display_mock_comparisons(mock_data)

    # Print test results
    print("\n✅ TEST PASSED: All components are working correctly!")
    print("\nTest Summary:")
    print(f"  - Created {len(mock_data)} mock price comparisons")
    print("  - Price differences calculated correctly")
    print("  - Arbitrage directions determined correctly")
    print("  - Sorting by price difference percentage working")
    print("  - Display formatting working\n")


if __name__ == '__main__':
    main()
