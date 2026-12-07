# Backtest & Execution Audit (Section D)

Goal: distinguish **theoretical** (as backtested) from **executable** (what could have been obtained) performance. For each item: rule/assumption found -> realistic? -> effect on result -> status.

## Logic and event ordering
- Entry/exit rules: decision time vs execution time (signal at bar close, fill at next open? same bar?). Any fill at a price that was not tradable (e.g. the bar's close used as both signal and fill).
- SL/TP: how triggered (bid vs ask side; stops on candle high/low vs tick), both SL and TP inside one bar -> **intrabar ambiguity**: which was first? Check the tester's assumption (pessimistic/optimistic/random/tick data). Quantify count of ambiguous bars and the effect of the worst-case ordering.
- Trailing/breakeven logic updated on the same bar it uses.
- Gaps: stops fill at the gap price, not the stop price; weekend/news gaps; check worst loss vs planned risk.
- Order types: stop vs limit fills (limit fills assume queue priority), market orders on spike bars.

## Costs and frictions
- Spread: constant vs variable, bid/ask applied correctly to long/short entries and exits, spread widening at rollover/news/illiquid sessions. Commission (per lot/side, round trip), swap/financing (sign, triple-swap day), slippage (size, volatility, direction-dependent), fees, taxes if relevant.
- Sensitivity test: recompute net expectancy for cost levels varied by a stated range; report the break-even cost (cost at which expectancy = 0). Cost values must come from the user's actual account/broker or be labelled assumptions.
- Latency/execution delay: signal-to-fill delay; result with delay of n bars/ticks. Rejections/requotes, partial fills, liquidity limits vs size, market impact for larger size, stop execution slippage.

## Account and contract mechanics
- Contract specs (broker-specific): contract size, tick size, tick value, digits, min/max/step lot, margin, leverage, stop level/freeze level, commission model. Not provided => UNKNOWN; never use generic values silently.
- Lot sizing and risk calculation: is risk per trade computed with the correct tick value and stop distance, in the account currency (cross-currency conversion)? Fixed fractional vs martingale/grid/averaging: flag exposure growth, hidden tail risk, unrealized loss ignored in closed-trade stats (check equity vs balance drawdown).
- Balance/equity accounting: floating PnL, intra-trade drawdown, compounding, reinvestment assumptions; results in pips vs money consistent.
- Margin & stop-out: margin level during worst concurrent exposure, stop-out level of the broker, hedged positions, overnight/weekend leverage changes.

## Tester-specific traps
- MT4/MT5: "every tick" vs "control points"/OHLC modeled ticks, variable spread from history vs fixed, history quality %, real-tick vs generated ticks, different broker servers.
- Python/vectorized backtests: position shift omitted/doubled, returns computed from unshifted signals, no cost on position changes, lack of per-trade costs, rebalancing assumed free, fills at close.
- TradingView/Pine: strategy properties (commission, slippage, "calculate on every tick/bar close", `process_orders_on_close`), repainting, bar magnifier.
- Overlapping trades/position pyramiding allowed unintentionally; multiple instruments sharing one account margin.

Output: table of assumptions with Realistic? / Effect / Status, a "theoretical vs executable" bridge (what changes net result and by how much, computed or labelled unquantified).
