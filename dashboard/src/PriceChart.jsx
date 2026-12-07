import { memo, useMemo } from 'react';
import UPlotChart from './UPlotChart';
import { darkAxis } from './chartAxis';

// colours mirror the tokens in index.css (--accent, --profit, --loss)
const ACCENT = "#3b82f6";
const AVERAGE = "#f59e0b";
const PROFIT = "#22c55e";
const LOSS = "#ef4444";

const formatPrice = (u, value) => value == null ? "—" : value.toFixed(2)

// ▲ for a buy (pointing up) or ▼ for a sell (pointing down), centred on (x, y) in canvas pixels
function drawTriangle(ctx, x, y, size, pointsUp, colour) {
	const tip = pointsUp ? -size : size
	ctx.beginPath()
	ctx.moveTo(x, y + tip)
	ctx.lineTo(x + size, y - tip * 0.85)
	ctx.lineTo(x - size, y - tip * 0.85)
	ctx.closePath()
	ctx.fillStyle = colour
	ctx.fill()
}

// one ▲ per trade entry and one ▼ per trade exit, at the executed price, drawn on top of the lines
function drawTradeMarkers(u, trades) {
	const ctx = u.ctx
	const size = 6 * pixelRatio()
	ctx.save()
	ctx.beginPath()
	ctx.rect(u.bbox.left, u.bbox.top, u.bbox.width, u.bbox.height)   // stay inside the plot area
	ctx.clip()
	for (const trade of trades) {
		drawTriangle(ctx, u.valToPos(trade.entry_day, "x", true), u.valToPos(trade.entry_price, "y", true), size, true, PROFIT)
		if (trade.exit_day != null && trade.exit_price != null) {
			drawTriangle(ctx, u.valToPos(trade.exit_day, "x", true), u.valToPos(trade.exit_price, "y", true), size, false, LOSS)
		}
	}
	ctx.restore()
}

// uPlot draws at the screen's pixel density, so marker sizes are scaled the same way
function pixelRatio() {
	return typeof window !== "undefined" ? window.devicePixelRatio || 1 : 1
}

function Prices( {prices, trades} ) {

	// uPlot wants columns: [days, closes, averages] — every point is kept
	const data = useMemo( () => [
		prices.map( (row) => row.day ),
		prices.map( (row) => row.closing_price ),
		prices.map( (row) => row.average ),
	], [prices] )

	const options = useMemo( () => {
		// make sure the trade markers fit, since they are at executed prices, not closing prices
		const tradePrices = trades.flatMap( (trade) => [trade.entry_price, trade.exit_price] ).filter( (p) => p != null )

		return {
			scales: {
				x: { time: false },
				y: {
					range: (u, dataMin, dataMax) => {
						const low = Math.min(dataMin, ...tradePrices)
						const high = Math.max(dataMax, ...tradePrices)
						const pad = (high - low) * 0.05 || 1
						return [low - pad, high + pad]
					},
				},
			},
			series: [
				{ label: "Day", value: (u, day) => day == null ? "—" : `Day ${day}` },
				{ label: "Close", stroke: ACCENT, width: 2, points: { show: false }, value: formatPrice },
				{ label: "Running average", stroke: AVERAGE, width: 2, points: { show: false }, value: formatPrice },
			],
			axes: [
				darkAxis("Trading day"),
				darkAxis("Price ($)", (value) => Math.round(value).toLocaleString()),
			],
			hooks: { draw: [ (u) => drawTradeMarkers(u, trades) ] },
		}
	}, [trades] )

	return(
			<>
				<div className="price_chart">
					<h1>
						Price Chart
						<span className="chart-marker-legend">
							<span className="buy-marker">▲ Buy</span>
							<span className="sell-marker">▼ Sell</span>
						</span>
					</h1>

					<UPlotChart options={options} data={data} aspectRatio={3.5}/>

				</div>
			</>
	)
}

// memo: only redraw when this chart's own data changes, not on every dashboard update
export default memo(Prices)
