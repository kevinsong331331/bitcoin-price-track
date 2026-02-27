# Bitcoin Price Skill

Get real-time Bitcoin price information from multiple cryptocurrency exchanges and APIs.

## Quick Start

```bash
# Get current Bitcoin price in USD
python scripts/get_bitcoin_price.py

# Get price in different currency
python scripts/get_bitcoin_price.py --currency eur

# Compare prices across exchanges
python scripts/get_bitcoin_price.py --compare

# Watch mode: update every 60 seconds
python scripts/get_bitcoin_price.py --watch 60
```

## Installation

```bash
pip install requests
```

## Usage

### Check Bitcoin Price

Get the current Bitcoin price in your preferred currency:

```bash
# USD (default)
python scripts/get_bitcoin_price.py

# Euro
python scripts/get_bitcoin_price.py --currency eur

# Chinese Yuan
python scripts/get_bitcoin_price.py --currency cny
```

### Compare Prices Across Exchanges

Compare Bitcoin prices from CoinGecko, Binance, and Coinbase:

```bash
python scripts/get_bitcoin_price.py --compare
```

Output includes:
- Price from each exchange
- 24-hour price change percentage
- Price spread calculation
- Lowest and highest prices

### Watch Mode

Monitor Bitcoin price with automatic updates:

```bash
# Update every 60 seconds
python scripts/get_bitcoin_price.py --watch 60

# Update every 30 seconds with specific source
python scripts/get_bitcoin_price.py --watch 30 --source binance
```

Press `Ctrl+C` to stop monitoring.

### Choose Data Source

Select a specific exchange or API:

```bash
# CoinGecko (default)
python scripts/get_bitcoin_price.py --source coingecko

# Binance
python scripts/get_bitcoin_price.py --source binance

# Coinbase
python scripts/get_bitcoin_price.py --source coinbase
```

## Supported Currencies

The script supports multiple fiat currencies including:
- USD (US Dollar)
- EUR (Euro)
- CNY (Chinese Yuan)
- GBP (British Pound)
- JPY (Japanese Yen)
- And many more...

## Data Sources

### CoinGecko API
- Free, no API key required
- Comprehensive market data
- Multiple currency support
- Rate limit: 10-50 calls/minute

### Binance API
- Real-time exchange data
- High accuracy
- Fast response
- Rate limit: 1200 requests/minute

### Coinbase API
- Reliable spot prices
- Simple interface
- No authentication required

## Output Example

```
============================================================
Bitcoin (BTC) Price Information
============================================================
Current Price:    USD 45,234.56
24h Change:       +2.34% ↑
24h High:         USD 46,123.45
24h Low:          USD 44,567.89
24h Volume:       USD 28,456,789,012
Market Cap:       USD 887,654,321,098
Last Updated:     2024-02-27 13:30:00
Source:           CoinGecko
============================================================
```

## Command-Line Options

| Option | Short | Description |
|--------|-------|-------------|
| `--currency` | `-c` | Currency code (usd, eur, cny, etc.) |
| `--compare` | | Compare prices across exchanges |
| `--watch` | `-w` | Watch mode with update interval (seconds) |
| `--source` | `-s` | Data source (coingecko, binance, coinbase) |

## Error Handling

The script handles common errors gracefully:
- Network timeouts
- API unavailability
- Invalid currency codes
- Connection failures

## For More Information

See `SKILL.md` for detailed implementation patterns, API documentation, and advanced usage examples.
