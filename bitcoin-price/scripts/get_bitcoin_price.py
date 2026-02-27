#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Bitcoin Price Checker

This script fetches real-time Bitcoin price information from multiple sources.

Usage:
    python get_bitcoin_price.py
    python get_bitcoin_price.py --currency eur
    python get_bitcoin_price.py --compare
    python get_bitcoin_price.py --watch 60
"""

import argparse
import sys
import time
import requests
from datetime import datetime


class BitcoinPriceChecker:
    """Fetch Bitcoin price from various sources"""
    
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
    
    def get_price_coingecko(self, currency='usd'):
        """
        Get Bitcoin price from CoinGecko API
        
        Args:
            currency: Target currency (usd, eur, cny, etc.)
        
        Returns:
            dict: Price data or error
        """
        url = 'https://api.coingecko.com/api/v3/simple/price'
        params = {
            'ids': 'bitcoin',
            'vs_currencies': currency,
            'include_24hr_change': 'true',
            'include_24hr_vol': 'true',
            'include_market_cap': 'true',
            'include_last_updated_at': 'true'
        }
        
        try:
            response = self.session.get(url, params=params, timeout=10)
            response.raise_for_status()
            data = response.json()
            
            if 'bitcoin' in data:
                btc_data = data['bitcoin']
                return {
                    'success': True,
                    'price': btc_data.get(currency),
                    'currency': currency.upper(),
                    '24h_change': btc_data.get(f'{currency}_24h_change'),
                    '24h_volume': btc_data.get(f'{currency}_24h_vol'),
                    'market_cap': btc_data.get(f'{currency}_market_cap'),
                    'last_updated': datetime.fromtimestamp(
                        btc_data.get('last_updated_at')
                    ).strftime('%Y-%m-%d %H:%M:%S'),
                    'source': 'CoinGecko'
                }
            else:
                return {'success': False, 'error': 'No data available'}
                
        except requests.exceptions.Timeout:
            return {'success': False, 'error': 'Request timeout'}
        except requests.exceptions.RequestException as e:
            return {'success': False, 'error': f'API request failed: {str(e)}'}
        except Exception as e:
            return {'success': False, 'error': f'Unexpected error: {str(e)}'}
    
    def get_price_binance(self):
        """
        Get Bitcoin price from Binance exchange
        
        Returns:
            dict: Price data or error
        """
        url = 'https://api.binance.com/api/v3/ticker/24hr'
        params = {'symbol': 'BTCUSDT'}
        
        try:
            response = self.session.get(url, params=params, timeout=10)
            response.raise_for_status()
            data = response.json()
            
            return {
                'success': True,
                'price': float(data['lastPrice']),
                'currency': 'USDT',
                '24h_high': float(data['highPrice']),
                '24h_low': float(data['lowPrice']),
                '24h_change': float(data['priceChangePercent']),
                '24h_volume': float(data['volume']),
                'last_updated': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                'source': 'Binance'
            }
        except requests.exceptions.RequestException as e:
            return {'success': False, 'error': f'Binance API failed: {str(e)}'}
        except Exception as e:
            return {'success': False, 'error': f'Unexpected error: {str(e)}'}
    
    def get_price_coinbase(self):
        """
        Get Bitcoin price from Coinbase
        
        Returns:
            dict: Price data or error
        """
        url = 'https://api.coinbase.com/v2/prices/BTC-USD/spot'
        
        try:
            response = self.session.get(url, timeout=10)
            response.raise_for_status()
            data = response.json()
            
            if 'data' in data:
                price_data = data['data']
                return {
                    'success': True,
                    'price': float(price_data['amount']),
                    'currency': price_data['currency'],
                    'last_updated': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                    'source': 'Coinbase'
                }
            else:
                return {'success': False, 'error': 'No data available'}
                
        except requests.exceptions.RequestException as e:
            return {'success': False, 'error': f'Coinbase API failed: {str(e)}'}
        except Exception as e:
            return {'success': False, 'error': f'Unexpected error: {str(e)}'}
    
    def compare_prices(self):
        """
        Compare Bitcoin prices from multiple exchanges
        
        Returns:
            list: Price data from different sources
        """
        sources = [
            ('CoinGecko', self.get_price_coingecko('usd')),
            ('Binance', self.get_price_binance()),
            ('Coinbase', self.get_price_coinbase()),
        ]
        
        results = []
        for source_name, data in sources:
            if data.get('success'):
                results.append({
                    'exchange': data.get('source', source_name),
                    'price': data['price'],
                    'currency': data.get('currency', 'USD'),
                    'change': data.get('24h_change')
                })
        
        # Sort by price
        results.sort(key=lambda x: x['price'])
        
        return results
    
    def format_price_display(self, data):
        """
        Format price data for display
        
        Args:
            data: Price data dictionary
        
        Returns:
            str: Formatted output
        """
        if not data.get('success'):
            return f"Error: {data.get('error', 'Unknown error')}"
        
        # Determine change indicator
        change = data.get('24h_change', 0)
        if change > 0:
            change_indicator = '↑'
            change_color = '+'
        elif change < 0:
            change_indicator = '↓'
            change_color = ''
        else:
            change_indicator = '→'
            change_color = ''
        
        output = []
        output.append("=" * 60)
        output.append("Bitcoin (BTC) Price Information")
        output.append("=" * 60)
        output.append(f"Current Price:    {data['currency']} {data['price']:,.2f}")
        
        if '24h_change' in data and data['24h_change'] is not None:
            output.append(f"24h Change:       {change_color}{change:.2f}% {change_indicator}")
        
        if '24h_high' in data:
            output.append(f"24h High:         {data['currency']} {data['24h_high']:,.2f}")
        
        if '24h_low' in data:
            output.append(f"24h Low:          {data['currency']} {data['24h_low']:,.2f}")
        
        if '24h_volume' in data and data['24h_volume'] is not None:
            output.append(f"24h Volume:       {data['currency']} {data['24h_volume']:,.0f}")
        
        if 'market_cap' in data and data['market_cap'] is not None:
            output.append(f"Market Cap:       {data['currency']} {data['market_cap']:,.0f}")
        
        output.append(f"Last Updated:     {data['last_updated']}")
        output.append(f"Source:           {data['source']}")
        output.append("=" * 60)
        
        return "\n".join(output)


def main():
    parser = argparse.ArgumentParser(
        description='Get real-time Bitcoin price information',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Get Bitcoin price in USD
  python get_bitcoin_price.py
  
  # Get Bitcoin price in EUR
  python get_bitcoin_price.py --currency eur
  
  # Compare prices across exchanges
  python get_bitcoin_price.py --compare
  
  # Watch mode: update every 60 seconds
  python get_bitcoin_price.py --watch 60
        """
    )
    
    parser.add_argument(
        '--currency', '-c',
        type=str,
        default='usd',
        help='Currency code (usd, eur, cny, gbp, jpy, etc.)'
    )
    
    parser.add_argument(
        '--compare',
        action='store_true',
        help='Compare prices across multiple exchanges'
    )
    
    parser.add_argument(
        '--watch', '-w',
        type=int,
        metavar='SECONDS',
        help='Watch mode: refresh every N seconds'
    )
    
    parser.add_argument(
        '--source', '-s',
        type=str,
        choices=['coingecko', 'binance', 'coinbase'],
        default='coingecko',
        help='Data source (default: coingecko)'
    )
    
    args = parser.parse_args()
    
    # Create price checker
    checker = BitcoinPriceChecker()
    
    # Compare mode
    if args.compare:
        print("\nFetching Bitcoin prices from multiple exchanges...\n")
        results = checker.compare_prices()
        
        if not results:
            print("Error: Unable to fetch prices from any exchange")
            sys.exit(1)
        
        print("Bitcoin Price Comparison:")
        print("-" * 60)
        for item in results:
            change_str = ""
            if item.get('change') is not None:
                change_str = f" ({item['change']:+.2f}%)"
            print(f"{item['exchange']:15} {item['currency']} {item['price']:>12,.2f}{change_str}")
        print("-" * 60)
        
        # Calculate spread
        if len(results) > 1:
            lowest = results[0]['price']
            highest = results[-1]['price']
            spread = ((highest - lowest) / lowest) * 100
            print(f"\nPrice Spread: {spread:.2f}%")
            print(f"Lowest:  {results[0]['exchange']} - ${lowest:,.2f}")
            print(f"Highest: {results[-1]['exchange']} - ${highest:,.2f}")
        
        print()
        sys.exit(0)
    
    # Watch mode
    if args.watch:
        print(f"Starting Bitcoin price monitor (updates every {args.watch} seconds)")
        print("Press Ctrl+C to stop\n")
        
        try:
            while True:
                # Get price based on source
                if args.source == 'binance':
                    data = checker.get_price_binance()
                elif args.source == 'coinbase':
                    data = checker.get_price_coinbase()
                else:
                    data = checker.get_price_coingecko(args.currency)
                
                if data.get('success'):
                    timestamp = datetime.now().strftime('%H:%M:%S')
                    change = data.get('24h_change', 0)
                    change_str = f"{change:+.2f}%" if change else "N/A"
                    
                    print(f"[{timestamp}] BTC: {data['currency']} {data['price']:>10,.2f} "
                          f"(24h: {change_str})")
                else:
                    print(f"Error: {data.get('error')}")
                
                time.sleep(args.watch)
                
        except KeyboardInterrupt:
            print("\n\nMonitoring stopped.")
            sys.exit(0)
    
    # Single price check
    print(f"\nFetching Bitcoin price from {args.source.title()}...\n")
    
    if args.source == 'binance':
        data = checker.get_price_binance()
    elif args.source == 'coinbase':
        data = checker.get_price_coinbase()
    else:
        data = checker.get_price_coingecko(args.currency)
    
    if data.get('success'):
        print(checker.format_price_display(data))
        print()
    else:
        print(f"Error: {data.get('error')}")
        sys.exit(1)


if __name__ == '__main__':
    main()
