# Crypto Price Arbitrage Tracker

仮想通貨の価格差を確認するツール。BybitとHyperliquid取引所間の価格乖離を一目で確認できます。

A tool for tracking cryptocurrency price differences between Bybit and Hyperliquid exchanges, making arbitrage opportunities visible at a glance.

## 機能 (Features)

- 🔍 複数の仮想通貨ペアの価格を同時に追跡
- 📊 Bybit と Hyperliquid の価格を比較
- 💹 価格差と割合を計算
- ⚡ リアルタイムでの継続的な監視モード
- 🎯 アービトラージの方向性を表示

## インストール (Installation)

```bash
# 依存パッケージのインストール
pip install -r crypto_tracker/requirements.txt
```

## 使い方 (Usage)

### 基本的な使用方法

デフォルトの銘柄を一度だけチェック:

```bash
python -m crypto_tracker.main
```

### 特定の銘柄を指定

```bash
python -m crypto_tracker.main --symbols BTCUSDT ETHUSDT SOLUSDT
```

### 継続的な監視モード

30秒ごとに自動更新（デフォルト）:

```bash
python -m crypto_tracker.main --watch
```

カスタム更新間隔（10秒ごと）:

```bash
python -m crypto_tracker.main --watch --interval 10
```

### 特定の銘柄を継続監視

```bash
python -m crypto_tracker.main --symbols BTCUSDT ETHUSDT --watch --interval 5
```

## コマンドラインオプション

- `--symbols`: 追跡する銘柄のリスト（Bybit形式、例: BTCUSDT ETHUSDT）
- `--watch`: 継続的な追跡モード（指定された間隔で自動更新）
- `--interval`: 更新間隔（秒単位、デフォルト: 30秒）

## 出力例

```
====================================================================================================
CRYPTO PRICE ARBITRAGE TRACKER - Bybit vs Hyperliquid
====================================================================================================
Symbol       | Bybit Price          Hyperliquid Price    | Price Difference
----------------------------------------------------------------------------------------------------
BTCUSDT      | Bybit: $  43,250.50 → Hyperliquid: $  43,285.75 | Diff:     +35.25 ( +0.08%)
ETHUSDT      | Bybit: $   2,285.30 ← Hyperliquid: $   2,280.15 | Diff:      -5.15 ( -0.23%)
SOLUSDT      | Bybit: $    102.45 → Hyperliquid: $    102.89 | Diff:      +0.44 ( +0.43%)
====================================================================================================

Tracked 3 symbols
Arrow direction (→/←) indicates arbitrage opportunity direction
→: Buy on Bybit, Sell on Hyperliquid
←: Buy on Hyperliquid, Sell on Bybit
```

## 矢印の意味

- `→` (右矢印): Bybitで買い、Hyperliquidで売る（Hyperliquidの価格が高い）
- `←` (左矢印): Hyperliquidで買い、Bybitで売る（Bybitの価格が高い）

## デフォルトで追跡される銘柄

- BTC (Bitcoin)
- ETH (Ethereum)
- SOL (Solana)
- BNB (Binance Coin)
- XRP (Ripple)
- ADA (Cardano)
- DOGE (Dogecoin)
- AVAX (Avalanche)
- MATIC (Polygon)
- LINK (Chainlink)

## 注意事項

1. **API制限**: 取引所のAPIレート制限に注意してください
2. **ネットワーク遅延**: 価格の取得には若干の遅延があります
3. **取引コスト**: 実際のアービトラージでは手数料や送金コストを考慮する必要があります
4. **シンボル形式**: Bybit形式のシンボル（BTCUSDT等）を使用してください

## トラブルシューティング

### エラー: "Unable to fetch prices"

- インターネット接続を確認してください
- 取引所のAPIが正常に動作しているか確認してください
- シンボル名が正しい形式か確認してください（Bybit形式: BTCUSDT）

### タイムアウトエラー

- `--interval` の値を大きくして、リクエストの頻度を減らしてください
- ネットワーク接続を確認してください

## ライセンス

このツールはGoogle Style Guideリポジトリの一部として提供されています。

## 免責事項

このツールは情報提供のみを目的としています。実際の取引を行う前に、必ずご自身で調査し、リスクを理解してください。投資判断は自己責任で行ってください。
