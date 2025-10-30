"""Bybit API client for fetching cryptocurrency prices.

This module provides a client for interacting with the Bybit public API
to retrieve real-time cryptocurrency price information.
"""

import requests
from typing import Optional, Dict, Any


class BybitClient:
    """Client for interacting with Bybit exchange API."""

    BASE_URL = "https://api.bybit.com"

    def __init__(self):
        """Initialize the Bybit API client."""
        self.session = requests.Session()
        self.session.headers.update({
            'Content-Type': 'application/json'
        })

    def get_ticker_price(self, symbol: str) -> Optional[float]:
        """Get the current ticker price for a symbol.

        Args:
            symbol: Trading pair symbol (e.g., 'BTCUSDT')

        Returns:
            Current price as float, or None if request fails.
        """
        try:
            endpoint = f"{self.BASE_URL}/v5/market/tickers"
            params = {
                'category': 'spot',
                'symbol': symbol
            }

            response = self.session.get(endpoint, params=params, timeout=10)
            response.raise_for_status()

            data = response.json()

            if data.get('retCode') == 0 and data.get('result'):
                ticker_list = data['result'].get('list', [])
                if ticker_list:
                    last_price = ticker_list[0].get('lastPrice')
                    if last_price:
                        return float(last_price)

            return None

        except requests.exceptions.RequestException as e:
            print(f"Bybit API error for {symbol}: {e}")
            return None
        except (ValueError, KeyError, IndexError) as e:
            print(f"Bybit data parsing error for {symbol}: {e}")
            return None

    def get_available_symbols(self) -> list[str]:
        """Get list of available trading symbols.

        Returns:
            List of symbol names.
        """
        try:
            endpoint = f"{self.BASE_URL}/v5/market/tickers"
            params = {'category': 'spot'}

            response = self.session.get(endpoint, params=params, timeout=10)
            response.raise_for_status()

            data = response.json()

            if data.get('retCode') == 0 and data.get('result'):
                ticker_list = data['result'].get('list', [])
                return [ticker.get('symbol') for ticker in ticker_list
                        if ticker.get('symbol')]

            return []

        except requests.exceptions.RequestException as e:
            print(f"Bybit API error getting symbols: {e}")
            return []
