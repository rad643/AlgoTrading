// colours mirror the tokens in index.css (--border, --text-muted)
const BORDER = "#2a2f3a";
const MUTED = "#8b93a3";

// one dark-themed axis: `label` is the axis title, `format` turns a tick value into its text
export function darkAxis(label, format) {
	return {
		label,
		stroke: MUTED,
		labelFont: "13px system-ui, sans-serif",
		font: "12px system-ui, sans-serif",
		grid: { stroke: BORDER, width: 1, dash: [3, 3] },
		ticks: { stroke: BORDER, width: 1 },
		...(format ? { values: (u, ticks) => ticks.map(format) } : {}),
	}
}
