// tiny equity line: x = position in the run, y = equity scaled into the box; green if the run ended up, red if down
function Sparkline( {equities} ) {

    if (!Array.isArray(equities) || equities.length < 2) return null

    const values = equities.map( (row) => row.equity )
    const min = Math.min(...values)
    const max = Math.max(...values)
    const range = max - min || 1

    const points = values.map( (value, index) => {
        const x = (index / (values.length - 1)) * 100
        const y = 30 - ((value - min) / range) * 28 - 1
        return `${x.toFixed(2)},${y.toFixed(2)}`
    }).join(" ")

    const colour = values[values.length - 1] >= values[0] ? "var(--profit)" : "var(--loss)"

    return(
        <svg className="kpi-sparkline" viewBox="0 0 100 30" preserveAspectRatio="none">
            <polyline points={points} fill="none" stroke={colour} strokeWidth="1.5" vectorEffect="non-scaling-stroke"/>
        </svg>
    )
}

// one bar per trade: height = size of its profit or loss, green for a win, red for a loss
function TradeBars( {trades} ) {

    if (!Array.isArray(trades) || trades.length === 0) return null

    const largest = Math.max(...trades.map( (trade) => Math.abs(trade.profit) )) || 1
    const width = 100 / trades.length

    return(
        <svg className="kpi-bars" viewBox="0 0 100 30" preserveAspectRatio="none">
            { trades.map( (trade, index) => {
                const height = Math.max((Math.abs(trade.profit) / largest) * 30, 1.5)
                return(
                    <rect key={trade.id ?? index}
                          x={index * width + width * 0.15}
                          y={30 - height}
                          width={width * 0.7}
                          height={height}
                          fill={trade.profit >= 0 ? "var(--profit)" : "var(--loss)"}/>
                )
            }) }
        </svg>
    )
}

function KpiCards( {trades,equities,finalEquity,totalNetProfit,returnPct,totalTrades,winningTrades,losingTrades,winRate} ) {

    const currency = (value) => value.toLocaleString("en-US", { style: "currency", currency: "USD" })

    const returnLine = typeof returnPct === "number"
        ? <span className={`kpi-sub ${returnPct >= 0 ? "profit" : "loss"}`}>
              {returnPct >= 0 ? "▲ +" : "▼ "}{returnPct.toFixed(2)}%
          </span>
        : null

    return(
        <>

        <div className="kpi-cards">

            <div className="kpi-card kpi-card-split">
                <div>
                    <span className="kpi-label">Final Equity</span>
                    <span className="kpi-value">
                        { typeof finalEquity === "number" ? currency(finalEquity) : "—" }
                    </span>
                    {returnLine}
                </div>
                <Sparkline equities={equities}/>
            </div>

            <div className="kpi-card kpi-card-split">
                <div>
                    <span className="kpi-label">Total Net Profit</span>
                    <span className={ typeof totalNetProfit === "number"
                                        ? `kpi-value ${totalNetProfit >= 0 ? "profit" : "loss"}`
                                        : "kpi-value" }>
                        { typeof totalNetProfit === "number" ? currency(totalNetProfit) : "—" }
                    </span>
                    {returnLine}
                </div>
                <Sparkline equities={equities}/>
            </div>

            <div className="kpi-card kpi-card-split">
                <div>
                    <span className="kpi-label">Total Trades</span>
                    <span className="kpi-value">
                        { typeof totalTrades === "number" ? totalTrades : "—" }
                    </span>
                    { typeof winningTrades === "number" && typeof losingTrades === "number"
                        ? <span className="kpi-sub">
                              <span className="profit">{winningTrades} W</span> · <span className="loss">{losingTrades} L</span>
                          </span>
                        : null }
                </div>
                <TradeBars trades={trades}/>
            </div>

            <div className="kpi-card kpi-card-split">
                <div>
                    <span className="kpi-label">Win Rate</span>
                    <span className="kpi-value">
                        { typeof winRate === "number" ? `${winRate.toFixed(1)}%` : "—" }
                    </span>
                </div>
                <div className="kpi-ring"
                     style={{ "--pct": typeof winRate === "number" ? winRate : 0 }}
                />
            </div>

        </div>

        </>
    )
}


export default KpiCards
