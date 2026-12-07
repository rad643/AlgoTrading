import { useEffect, useRef } from 'react';
import uPlot from 'uplot';
import 'uplot/dist/uPlot.min.css';

// Draws a uPlot chart on a <canvas>, so it stays fast with tens of thousands of points.
// `data` is uPlot's column format: [xValues, series1Values, series2Values, ...].
// `options` and `data` must keep the same identity between renders (useMemo) or the chart is rebuilt.
function UPlotChart( {options, data, aspectRatio} ) {

	const containerRef = useRef(null)

	useEffect( () => {
		const container = containerRef.current
		if (!container || !data || data[0].length === 0) return   // nothing to draw yet

		const size = (width) => ({ width, height: Math.round(width / aspectRatio) })
		const chart = new uPlot({ ...options, ...size(container.clientWidth) }, data, container)

		// keep the chart as wide as its container when the window is resized
		const observer = new ResizeObserver( (entries) => {
			const width = Math.floor(entries[0].contentRect.width)
			if (width > 0) chart.setSize(size(width))
		})
		observer.observe(container)

		return () => {
			observer.disconnect()
			chart.destroy()
		}
	}, [options, data, aspectRatio] )

	return <div ref={containerRef} className="uplot-container"/>
}

export default UPlotChart
