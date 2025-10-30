"""Hyperliquid API client for fetching cryptocurrency prices.

This module provides a client for interacting with the Hyperliquid public API
to retrieve real-time cryptocurrency price information.
"""

import requests
from typing import Optional, Dict, Any


class HyperliquidClient:
    """Client for interacting with Hyperliquid exchange API."""

    BASE_URL = "https://api.hyperliquid.xyz"

    def __init__(self):
        """Initialize the Hyperliquid API client."""
        self.session = requests.Session()
        self.session.headers.update({
            'Content-Type': 'application/json'
        })

    def get_ticker_price(self, symbol: str) -> Optional[float]:
        """Get the current ticker price for a symbol.

        Args:
            symbol: Trading pair symbol (e.g., 'BTC')

        Returns:
            Current price as float, or None if request fails.
        """
        try:
            endpoint = f"{self.BASE_URL}/info"
            payload = {
                'type': 'allMids'
            }

            response = self.session.post(endpoint, json=payload, timeout=10)
            response.raise_for_status()

            data = response.json()

            # Hyperliquid returns a dict with symbol -> price
            if isinstance(data, dict) and symbol in data:
                return float(data[symbol])

            return None

        except requests.exceptions.RequestException as e:
            print(f"Hyperliquid API error for {symbol}: {e}")
            return None
        except (ValueError, KeyError) as e:
            print(f"Hyperliquid data parsing error for {symbol}: {e}")
            return None

    def get_available_symbols(self) -> list[str]:
        """Get list of available trading symbols.

        Returns:
            List of symbol names.
        """
        try:
            endpoint = f"{self.BASE_URL}/info"
            payload = {
                'type': 'meta'
            }

            response = self.session.post(endpoint, json=payload, timeout=10)
            response.raise_for_status()

            data = response.json()

            if isinstance(data, dict) and 'universe' in data:
                return [asset.get('name') for asset in data['universe']
                        if asset.get('name')]

            return []

        except requests.exceptions.RequestException as e:
            print(f"Hyperliquid API error getting symbols: {e}")
            return []

    def normalize_symbol(self, bybit_symbol: str) -> str:
        """Convert Bybit symbol format to Hyperliquid format.

        Bybit uses format like 'BTCUSDT', Hyperliquid uses 'BTC'.

        Args:
            bybit_symbol: Symbol in Bybit format (e.g., 'BTCUSDT')

        Returns:
            Symbol in Hyperliquid format (e.g., 'BTC')
        """
        # Remove common quote currencies
        for quote in ['USDT', 'USDC', 'USD', 'BUSD']:
            if bybit_symbol.endswith(quote):
                return bybit_symbol[:-len(quote)]
        return bybit_symbol
