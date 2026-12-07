import { memo, useMemo } from 'react';
import UPlotChart from './UPlotChart';
import { darkAxis } from './chartAxis';

// colour mirrors the --loss token in index.css
const LOSS = "#ef4444";

const OPTIONS = {
	scales: { x: { time: false } },
	series: [
		{ label: "Day", value: (u, day) => day == null ? "—" : `Day ${day}` },
		{
			label: "Drawdown",
			stroke: LOSS,
			width: 2,
			fill: "rgba(239, 68, 68, 0.35)",
			points: { show: false },
			value: (u, value) => value == null ? "—" : `${value.toFixed(2)}%`,
		},
	],
	axes: [
		darkAxis("Trading day"),
		darkAxis("Drawdown (%)", (value) => `${value.toFixed(1)}%`),
	],
}

function Drawdowns( {drawdowns} ) {

	// uPlot wants columns: [days, drawdown %] — every point is kept
	const data = useMemo( () => [
		drawdowns.map( (row) => row.day ),
		drawdowns.map( (row) => row.drawdown_pct ),
	], [drawdowns] )

	return(
			<>
				<div className="drawdown_series_chart">
					<h1>Drawdown Series Chart</h1>

					<UPlotChart options={OPTIONS} data={data} aspectRatio={5}/>

				</div>
			</>
	)
}

// memo: only redraw when this chart's own data changes, not on every dashboard update
export default memo(Drawdowns)
