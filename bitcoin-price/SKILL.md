---
name: bitcoin-price
description: Get real-time Bitcoin price information from multiple exchanges. Use this skill when users want to check Bitcoin price, BTC value, cryptocurrency prices, or compare Bitcoin prices across different exchanges. Trigger when users mention Bitcoin, BTC, crypto price, or ask about cryptocurrency market data.
---

# Bitcoin Price Skill

This skill helps you fetch real-time Bitcoin (BTC) price information from multiple cryptocurrency exchanges and APIs.

## When to Use This Skill

Use this skill whenever the user wants to:
- Check current Bitcoin price
- Get Bitcoin price in different currencies (USD, EUR, CNY, etc.)
- Compare Bitcoin prices across multiple exchanges
- View Bitcoin price history
- Get Bitcoin market data (24h high/low, volume, market cap)
- Set up price alerts or monitoring

## Core Capabilities

### 1. Get Current Bitcoin Price

Fetch the latest Bitcoin price from reliable sources.

**Required Information:**
- Currency (default: USD)
- Exchange/API source (optional)

**Process:**
1. Query cryptocurrency API (CoinGecko, Binance, or CoinMarketCap)
2. Parse response data
3. Return current price with timestamp

### 2. Multi-Currency Support

Get Bitcoin price in various fiat currencies.

**Supported Currencies:**
- USD (US Dollar)
- EUR (Euro)
- CNY (Chinese Yuan)
- GBP (British Pound)
- JPY (Japanese Yen)
- And many more...

### 3. Exchange Comparison

Compare Bitcoin prices across different exchanges.

**Supported Exchanges:**
- Binance
- Coinbase
- Kraken
- Huobi
- OKX

### 4. Market Data

Get comprehensive market information:
- Current price
- 24-hour high/low
- 24-hour trading volume
- Market capitalization
- Price change percentage
- Circulating supply

## Implementation Guide

### Setup Requirements

Install required Python libraries:
```bash
pip install requests
```

### Python Implementation Pattern

#### Using CoinGecko API (Free, No API Key Required)

```python
import requests
from datetime import datetime

def get_bitcoin_price(currency='usd'):
    """
    Get current Bitcoin price from CoinGecko API
    
    Args:
        currency: Target currency (usd, eur, cny, etc.)
    
    Returns:
        dict: Price data including current price, 24h change, etc.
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
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()
        
        if 'bitcoin' in data:
            btc_data = data['bitcoin']
            return {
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
            return {'error': 'No data available'}
            
    except requests.exceptions.RequestException as e:
        return {'error': f'API request failed: {str(e)}'}

# Example usage
price_data = get_bitcoin_price('usd')
print(f"Bitcoin Price: ${price_data['price']:,.2f}")
print(f"24h Change: {price_data['24h_change']:.2f}%")
```

#### Using Binance API

```python
def get_bitcoin_price_binance():
    """Get Bitcoin price from Binance exchange"""
    url = 'https://api.binance.com/api/v3/ticker/24hr'
    params = {'symbol': 'BTCUSDT'}
    
    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()
        
        return {
            'price': float(data['lastPrice']),
            'currency': 'USDT',
            '24h_high': float(data['highPrice']),
            '24h_low': float(data['lowPrice']),
            '24h_change': float(data['priceChangePercent']),
            '24h_volume': float(data['volume']),
            'source': 'Binance'
        }
    except requests.exceptions.RequestException as e:
        return {'error': f'Binance API request failed: {str(e)}'}
```

#### Compare Prices Across Exchanges

```python
def compare_bitcoin_prices():
    """Compare Bitcoin prices from multiple sources"""
    sources = {
        'CoinGecko': get_bitcoin_price('usd'),
        'Binance': get_bitcoin_price_binance(),
    }
    
    results = []
    for source, data in sources.items():
        if 'error' not in data:
            results.append({
                'exchange': source,
                'price': data['price'],
                'currency': data.get('currency', 'USD')
            })
    
    # Sort by price
    results.sort(key=lambda x: x['price'])
    
    return results
```

### Command-Line Script

Create a simple CLI tool:

```python
#!/usr/bin/env python3
"""
Bitcoin Price Checker

Usage:
    python get_bitcoin_price.py
    python get_bitcoin_price.py --currency eur
    python get_bitcoin_price.py --compare
"""

import argparse
import requests
from datetime import datetime

def main():
    parser = argparse.ArgumentParser(description='Get Bitcoin price information')
    parser.add_argument('--currency', '-c', default='usd',
                       help='Currency code (usd, eur, cny, etc.)')
    parser.add_argument('--compare', action='store_true',
                       help='Compare prices across exchanges')
    parser.add_argument('--watch', '-w', type=int,
                       help='Watch mode: refresh every N seconds')
    
    args = parser.parse_args()
    
    if args.compare:
        prices = compare_bitcoin_prices()
        print("\nBitcoin Price Comparison:")
        print("-" * 50)
        for item in prices:
            print(f"{item['exchange']:15} ${item['price']:,.2f} {item['currency']}")
    else:
        data = get_bitcoin_price(args.currency)
        if 'error' in data:
            print(f"Error: {data['error']}")
            return
        
        print(f"\n{'='*60}")
        print(f"Bitcoin (BTC) Price - {data['source']}")
        print(f"{'='*60}")
        print(f"Current Price:    {data['currency']} {data['price']:,.2f}")
        print(f"24h Change:       {data['24h_change']:+.2f}%")
        print(f"24h Volume:       {data['currency']} {data['24h_volume']:,.0f}")
        print(f"Market Cap:       {data['currency']} {data['market_cap']:,.0f}")
        print(f"Last Updated:     {data['last_updated']}")
        print(f"{'='*60}\n")

if __name__ == '__main__':
    main()
```

## API Sources

### 1. CoinGecko API (Recommended)

**Pros:**
- Free, no API key required
- Comprehensive data
- Multiple currencies supported
- Reliable and well-documented

**Endpoint:**
```
https://api.coingecko.com/api/v3/simple/price
```

**Rate Limit:** 10-50 calls/minute (free tier)

### 2. Binance API

**Pros:**
- Real-time exchange data
- High accuracy
- Fast response

**Endpoint:**
```
https://api.binance.com/api/v3/ticker/24hr?symbol=BTCUSDT
```

**Rate Limit:** 1200 requests/minute

### 3. CoinMarketCap API

**Pros:**
- Comprehensive market data
- Historical data available

**Cons:**
- Requires API key (free tier available)

**Endpoint:**
```
https://pro-api.coinmarketcap.com/v1/cryptocurrency/quotes/latest
```

## User Interaction Pattern

When a user requests Bitcoin price information:

1. **Gather requirements**:
   - Which currency? (default: USD)
   - Need comparison across exchanges?
   - Need historical data?

2. **Fetch data**:
   - Query appropriate API
   - Handle errors gracefully
   - Parse response

3. **Present results**:
   - Display current price prominently
   - Show 24h change with color coding (green/red)
   - Include market data if requested
   - Provide timestamp

4. **Optional features**:
   - Set up price alerts
   - Show price chart
   - Compare with other cryptocurrencies

## Example Interactions

**Example 1: Simple Price Check**
```
User: "What's the current Bitcoin price?"

Response:
Bitcoin (BTC) Price: $45,234.56 USD
24h Change: +2.34%
Last Updated: 2024-02-27 13:30:00
Source: CoinGecko
```

**Example 2: Multi-Currency**
```
User: "Bitcoin price in EUR and CNY"

Response:
Bitcoin Price:
- EUR: €41,234.89 (+2.34%)
- CNY: ¥325,678.90 (+2.34%)
```

**Example 3: Exchange Comparison**
```
User: "Compare Bitcoin prices across exchanges"

Response:
Bitcoin Price Comparison:
Binance:    $45,230.12 USDT
Coinbase:   $45,245.67 USD
Kraken:     $45,238.45 USD
```

## Error Handling

Handle common errors gracefully:

- **API Unavailable**: "Unable to fetch Bitcoin price. API service is temporarily unavailable."
- **Network Error**: "Network connection failed. Please check your internet connection."
- **Invalid Currency**: "Currency 'XYZ' is not supported. Supported currencies: USD, EUR, CNY, GBP, JPY..."
- **Rate Limit**: "Too many requests. Please wait a moment and try again."

## Advanced Features

### Price Alerts

```python
def check_price_alert(target_price, condition='above'):
    """
    Check if Bitcoin price meets alert condition
    
    Args:
        target_price: Price threshold
        condition: 'above' or 'below'
    """
    current_data = get_bitcoin_price('usd')
    current_price = current_data['price']
    
    if condition == 'above' and current_price >= target_price:
        return True, f"Alert! Bitcoin is ${current_price:,.2f} (above ${target_price:,.2f})"
    elif condition == 'below' and current_price <= target_price:
        return True, f"Alert! Bitcoin is ${current_price:,.2f} (below ${target_price:,.2f})"
    
    return False, None
```

### Price History

```python
def get_bitcoin_history(days=7):
    """Get Bitcoin price history"""
    url = f'https://api.coingecko.com/api/v3/coins/bitcoin/market_chart'
    params = {
        'vs_currency': 'usd',
        'days': days
    }
    
    response = requests.get(url, params=params)
    data = response.json()
    
    prices = data['prices']  # List of [timestamp, price]
    return prices
```

### Real-Time Monitoring

```python
import time

def monitor_bitcoin_price(interval=60):
    """Monitor Bitcoin price with specified interval (seconds)"""
    print("Starting Bitcoin price monitor...")
    print("Press Ctrl+C to stop\n")
    
    try:
        while True:
            data = get_bitcoin_price('usd')
            timestamp = datetime.now().strftime('%H:%M:%S')
            
            print(f"[{timestamp}] BTC: ${data['price']:,.2f} "
                  f"({data['24h_change']:+.2f}%)")
            
            time.sleep(interval)
    except KeyboardInterrupt:
        print("\nMonitoring stopped.")
```

## Output Format

Standard output format:

```
============================================================
Bitcoin (BTC) Price Information
============================================================
Current Price:    $45,234.56 USD
24h Change:       +2.34% ↑
24h High:         $46,123.45
24h Low:          $44,567.89
24h Volume:       $28,456,789,012
Market Cap:       $887,654,321,098
Circulating:      19.5M BTC
Last Updated:     2024-02-27 13:30:00 UTC
Source:           CoinGecko
============================================================
```

## Best Practices

1. **Cache Results**: Cache API responses for 30-60 seconds to avoid rate limits
2. **Error Handling**: Always handle network errors and API failures
3. **Multiple Sources**: Use multiple APIs for redundancy
4. **Rate Limiting**: Respect API rate limits
5. **Timestamps**: Always include data timestamp
6. **Currency Formatting**: Format prices according to currency conventions

## Testing Recommendations

1. Test with different currencies
2. Test error handling (network failures, invalid inputs)
3. Test rate limiting behavior
4. Verify data accuracy across multiple sources
5. Test with slow/unreliable network connections

## Security Considerations

- Never expose API keys in code
- Use environment variables for sensitive data
- Validate all user inputs
- Use HTTPS for all API calls
- Handle API responses safely (validate JSON structure)

## Summary

This skill provides reliable, real-time Bitcoin price information from multiple sources. It's designed to be simple to use while offering advanced features like multi-currency support, exchange comparison, and price monitoring. The modular design allows easy extension to support additional cryptocurrencies and data sources.
