import { memo, useMemo } from 'react';
import UPlotChart from './UPlotChart';
import { darkAxis } from './chartAxis';

// colour mirrors the --accent token in index.css
const ACCENT = "#3b82f6";

const OPTIONS = {
	scales: { x: { time: false } },
	series: [
		{ label: "Day", value: (u, day) => day == null ? "—" : `Day ${day}` },
		{
			label: "Portfolio equity",
			stroke: ACCENT,
			width: 2,
			fill: "rgba(59, 130, 246, 0.25)",
			points: { show: false },
			value: (u, value) => value == null ? "—" : value.toFixed(2),
		},
	],
	axes: [
		darkAxis("Trading day"),
		darkAxis("Equity ($)", (value) => Math.round(value).toLocaleString()),
	],
}

function Equities( {equities} ) {

	// uPlot wants columns: [days, equities] — every point is kept
	const data = useMemo( () => [
		equities.map( (row) => row.day ),
		equities.map( (row) => row.equity ),
	], [equities] )

	return(
			<>
				<div className="equity_chart">
					<h1>Equity Curve Chart</h1>

					<UPlotChart options={OPTIONS} data={data} aspectRatio={5}/>

				</div>
			</>
	)
}

// memo: only redraw when this chart's own data changes, not on every dashboard update
export default memo(Equities)
