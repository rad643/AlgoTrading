import { useState, useEffect } from "react";
import Summary from "./Summary";
import LogEvents from "./LogEvents";
import Trades from "./Trades"; 
import Equities from "./EquityCurve";
import Drawdowns from "./DrawdownSeriesChart";
import Prices from "./PriceChart";
import BacktestParameters from "./BacktestParameters";
import PerformanceStatistics from "./PerformanceStatistics";
import KpiCards from "./KpiCards";
import { API_URL } from "./config";

export default function Dashboard() { 

    const [summaries,setSummaries] = useState([]);
		const [logEvents,setLogEvents] = useState([]);
		const [trades,setTrades] = useState([]);
		const [equities, setEquities] = useState([]);
		const [drawdowns, setDrawdowns] = useState([]);
		const [prices, setPrices] = useState([]);
		const [finalEquity, setFinalEquity] = useState([]);
		const [totalNetProfit, setTotalNetProfit] = useState([]);
		const [returnPct, setReturnPct] = useState([]);
		const [sharpeRatio, setSharpeRatio] = useState([]);
		const [annualizedPct, setAnnualizedPct] = useState([]);
		const [mdd, setMdd] = useState([]);
		const [calmarRatio, setCalmarRatio] = useState([]);
		const [totalTrades, setTotalTrades] = useState([]);
		const [winningTrades, setWinningTrades] = useState([]);
		const [losingTrades, setLosingTrades] = useState([]);
		const [winRate, setWinRate] = useState([]);
		const [profitFactor, setProfitFactor] = useState([]);
		const [expectancy, setExpectancy] = useState([]);
		const [averageWin, setAverageWin] = useState([]);
		const [averageLoss, setAverageLoss] = useState([]);
		const [payoffRatio, setPayoffRatio] = useState([]);
		const [startingCash, setStartingCash] = useState([]);
		const [totalCommission, setTotalCommission] = useState([]);
		const [totalSlippageCost, setTotalSlippageCost] = useState([]);
    const [error,setError] = useState("");
    const [loading,setLoading] = useState(true);
		const [logEventRowRunNumber, setlogEventRowRunNumber] = useState(0)
		const [tradeRowRunNumber, setTradeRowRunNumber] = useState(0)

    async function fetchSummaries() {

			const summaryUrl = `${API_URL}/summary`

			try{

				const response = await fetch(summaryUrl);
				if(response.status >= 400){
					throw new Error(`Response status: ${response.status}`);
				}
				const result = await response.json(); 
				setSummaries(result)

			} catch (error) {
					setError(error)

			} finally {
					setLoading(false)
			}
		
		};

		async function fetchLogEvents(summaryRow, indexRow) {

			const url = `${API_URL}/log_events_backtest_run_number/${summaryRow.id}`

			try{

				const response = await fetch(url);
				if(response.status >= 400){
					throw new Error(`Response status: ${response.status}`);
				}
				const result = await response.json(); 
				setLogEvents(result)
				setlogEventRowRunNumber(indexRow+1)

			} catch (error) {
					setError(error)

			} finally {
					setLoading(false)
			}
		
		};

		async function fetchTrades(summaryRow, indexRow) {

			const url = `${API_URL}/trades_backtest_run_number/${summaryRow.id}`

			try{

				const response = await fetch(url);
				if(response.status >= 400){
					throw new Error(`Response status: ${response.status}`);
				}
				const result = await response.json(); 
				setTrades(result)
				setTradeRowRunNumber(indexRow+1)

			} catch (error) {
					setError(error)

			} finally {
					setLoading(false)
			}
		
		};

		async function fetchEquities(summaryRow) {

			const url = `${API_URL}/equities_chart/${summaryRow.id}`

			try{

				const response = await fetch(url);
				if(response.status >= 400){
					throw new Error(`Response status: ${response.status}`);
				}
				const result = await response.json(); 
				setEquities(result)

			} catch (error) {
					setError(error)

			} finally {
					setLoading(false)
			}
		
		};

		async function fetchDrawdowns(summaryRow) {

			const url = `${API_URL}/drawdowns_chart/${summaryRow.id}`

			try{

				const response = await fetch(url);
				if(response.status >= 400){
					throw new Error(`Response status: ${response.status}`);
				}
				const result = await response.json(); 
				setDrawdowns(result)

			} catch (error) {
					setError(error)

			} finally {
					setLoading(false)
			}
		
		};

		async function fetchPrices(summaryRow) {

			const url = `${API_URL}/prices_chart/${summaryRow.id}`

			try{

				const response = await fetch(url);
				if(response.status >= 400){
					throw new Error(`Response status: ${response.status}`);
				}
				const result = await response.json(); 
				setPrices(result)

			} catch (error) {
					setError(error)

			} finally {
					setLoading(false)
			}
		
		};

		async function fetchFinalEquity(summaryRow) {

			const url = `${API_URL}/final_equity/${summaryRow.id}`

			try{

				const response = await fetch(url);
				if(response.status >= 400){
					throw new Error(`Response status: ${response.status}`);
				}
				const result = await response.json(); 
				setFinalEquity(result)

			} catch (error) {
					setError(error)

			} finally {
					setLoading(false)
			}
		
		};

		async function fetchTotalNetProfit(summaryRow) {

			const url = `${API_URL}/total_net_profit/${summaryRow.id}`

			try{

				const response = await fetch(url);
				if(response.status >= 400){
					throw new Error(`Response status: ${response.status}`);
				}
				const result = await response.json(); 
				setTotalNetProfit(result)

			} catch (error) {
					setError(error)

			} finally {
					setLoading(false)
			}
		
		};

		async function fetchReturnPct(summaryRow) {

			const url = `${API_URL}/return_pct/${summaryRow.id}`

			try{

				const response = await fetch(url);
				if(response.status >= 400){
					throw new Error(`Response status: ${response.status}`);
				}
				const result = await response.json(); 
				setReturnPct(result)

			} catch (error) {
					setError(error)

			} finally {
					setLoading(false)
			}
		
		};
		
		async function fetchSharpeRatio(summaryRow) {

			const url = `${API_URL}/sharpe_ratio/${summaryRow.id}`

			try{

				const response = await fetch(url);
				if(response.status >= 400){
					throw new Error(`Response status: ${response.status}`);
				}
				const result = await response.json(); 
				setSharpeRatio(result)

			} catch (error) {
					setError(error)

			} finally {
					setLoading(false)
			}
		
		};

		async function fetchAnnualizedPct(summaryRow) {

			const url = `${API_URL}/annualized_pct/${summaryRow.id}`

			try{

				const response = await fetch(url);
				if(response.status >= 400){
					throw new Error(`Response status: ${response.status}`);
				}
				const result = await response.json(); 
				setAnnualizedPct(result)

			} catch (error) {
					setError(error)

			} finally {
					setLoading(false)
			}
		
		};

		async function fetchMdd(summaryRow) {

			const url = `${API_URL}/maximum_drawdown/${summaryRow.id}`

			try{

				const response = await fetch(url);
				if(response.status >= 400){
					throw new Error(`Response status: ${response.status}`);
				}
				const result = await response.json(); 
				setMdd(result)

			} catch (error) {
					setError(error)

			} finally {
					setLoading(false)
			}

		};

		async function fetchCalmarRatio(summaryRow) {

			const url = `${API_URL}/calmar_ratio/${summaryRow.id}`

			try{

				const response = await fetch(url);
				if(response.status >= 400){
					throw new Error(`Response status: ${response.status}`);
				}
				const result = await response.json();
				setCalmarRatio(result)

			} catch (error) {
					setError(error)

			} finally {
					setLoading(false)
			}

		};

		async function fetchTotalTrades(summaryRow) {

			const url = `${API_URL}/total_trades/${summaryRow.id}`

			try{

				const response = await fetch(url);
				if(response.status >= 400){
					throw new Error(`Response status: ${response.status}`);
				}
				const result = await response.json();
				setTotalTrades(result)

			} catch (error) {
					setError(error)

			} finally {
					setLoading(false)
			}

		};

		async function fetchWinningTrades(summaryRow) {

			const url = `${API_URL}/winning_trades/${summaryRow.id}`

			try{

				const response = await fetch(url);
				if(response.status >= 400){
					throw new Error(`Response status: ${response.status}`);
				}
				const result = await response.json();
				setWinningTrades(result)

			} catch (error) {
					setError(error)

			} finally {
					setLoading(false)
			}

		};

		async function fetchLosingTrades(summaryRow) {

			const url = `${API_URL}/losing_trades/${summaryRow.id}`

			try{

				const response = await fetch(url);
				if(response.status >= 400){
					throw new Error(`Response status: ${response.status}`);
				}
				const result = await response.json();
				setLosingTrades(result)

			} catch (error) {
					setError(error)

			} finally {
					setLoading(false)
			}

		};

		async function fetchWinRate(summaryRow) {

			const url = `${API_URL}/win_rate/${summaryRow.id}`

			try{

				const response = await fetch(url);
				if(response.status >= 400){
					throw new Error(`Response status: ${response.status}`);
				}
				const result = await response.json();
				setWinRate(result)

			} catch (error) {
					setError(error)

			} finally {
					setLoading(false)
			}

		};

		async function fetchProfitFactor(summaryRow) {

			const url = `${API_URL}/profit_factor/${summaryRow.id}`

			try{

				const response = await fetch(url);
				if(response.status >= 400){
					throw new Error(`Response status: ${response.status}`);
				}
				const result = await response.json();
				setProfitFactor(result)

			} catch (error) {
					setError(error)

			} finally {
					setLoading(false)
			}

		};

		async function fetchExpectancy(summaryRow) {

			const url = `${API_URL}/expectancy/${summaryRow.id}`

			try{

				const response = await fetch(url);
				if(response.status >= 400){
					throw new Error(`Response status: ${response.status}`);
				}
				const result = await response.json();
				setExpectancy(result)

			} catch (error) {
					setError(error)

			} finally {
					setLoading(false)
			}

		};

		async function fetchAverageWin(summaryRow) {

			const url = `${API_URL}/average_win/${summaryRow.id}`

			try{

				const response = await fetch(url);
				if(response.status >= 400){
					throw new Error(`Response status: ${response.status}`);
				}
				const result = await response.json();
				setAverageWin(result)

			} catch (error) {
					setError(error)

			} finally {
					setLoading(false)
			}

		};

		async function fetchAverageLoss(summaryRow) {

			const url = `${API_URL}/average_loss/${summaryRow.id}`

			try{

				const response = await fetch(url);
				if(response.status >= 400){
					throw new Error(`Response status: ${response.status}`);
				}
				const result = await response.json();
				setAverageLoss(result)

			} catch (error) {
					setError(error)

			} finally {
					setLoading(false)
			}

		};

		async function fetchPayoffRatio(summaryRow) {

			const url = `${API_URL}/payoff_ratio/${summaryRow.id}`

			try{

				const response = await fetch(url);
				if(response.status >= 400){
					throw new Error(`Response status: ${response.status}`);
				}
				const result = await response.json();
				setPayoffRatio(result)

			} catch (error) {
					setError(error)

			} finally {
					setLoading(false)
			}

		};

		async function fetchStartingCash(summaryRow) {

			const url = `${API_URL}/starting_cash/${summaryRow.id}`

			try{

				const response = await fetch(url);
				if(response.status >= 400){
					throw new Error(`Response status: ${response.status}`);
				}
				const result = await response.json();
				setStartingCash(result)

			} catch (error) {
					setError(error)

			} finally {
					setLoading(false)
			}

		};

		async function fetchTotalCommission(summaryRow) {

			const url = `${API_URL}/total_commission/${summaryRow.id}`

			try{

				const response = await fetch(url);
				if(response.status >= 400){
					throw new Error(`Response status: ${response.status}`);
				}
				const result = await response.json();
				setTotalCommission(result)

			} catch (error) {
					setError(error)

			} finally {
					setLoading(false)
			}

		};

		async function fetchTotalSlippageCost(summaryRow) {

			const url = `${API_URL}/total_slippage_cost/${summaryRow.id}`

			try{

				const response = await fetch(url);
				if(response.status >= 400){
					throw new Error(`Response status: ${response.status}`);
				}
				const result = await response.json();
				setTotalSlippageCost(result)

			} catch (error) {
					setError(error)

			} finally {
					setLoading(false)
			}

		};

		// a click on a Summary row loads everything shown for that run
		function selectRun(summaryRow, indexRow) {

			fetchLogEvents(summaryRow, indexRow)
			fetchTrades(summaryRow, indexRow)
			fetchEquities(summaryRow)
			fetchDrawdowns(summaryRow)
			fetchPrices(summaryRow)
			fetchFinalEquity(summaryRow)
			fetchTotalNetProfit(summaryRow)
			fetchReturnPct(summaryRow)
			fetchSharpeRatio(summaryRow)
			fetchAnnualizedPct(summaryRow)
			fetchMdd(summaryRow)
			fetchCalmarRatio(summaryRow)
			fetchTotalTrades(summaryRow)
			fetchWinningTrades(summaryRow)
			fetchLosingTrades(summaryRow)
			fetchWinRate(summaryRow)
			fetchProfitFactor(summaryRow)
			fetchExpectancy(summaryRow)
			fetchAverageWin(summaryRow)
			fetchAverageLoss(summaryRow)
			fetchPayoffRatio(summaryRow)
			fetchStartingCash(summaryRow)
			fetchTotalCommission(summaryRow)
			fetchTotalSlippageCost(summaryRow)

		};
		// eslint-disable-next-line react-hooks/set-state-in-effect
		useEffect( () => { fetchSummaries() } , [] );

		async function clearSummaryRows() {

			const summariesUrl = `${API_URL}/summaries`

			try{

				const response = await fetch(summariesUrl, { method: "DELETE" });  // wipes every run in the database
				if(response.status >= 400){
					throw new Error(`Response status: ${response.status}`);
				}

				setSummaries( [] )
				setLogEvents( [] )
				setTrades( [] )
				setEquities( [] )
				setDrawdowns( [] )
				setPrices( [] )

			} catch (error) {
					setError(error)
			}

		};

		function addRun(summaryRow) { 

			setSummaries( [...summaries , summaryRow] )

		};

		if (loading) return <p>Loading...</p>;
  	if (error) return <p>A network error was encountered</p>;

    return(
        <>

				<div className="layout">

					<BacktestParameters clearSummaryRows={clearSummaryRows}
															addRun={addRun}
					/>

					<PerformanceStatistics finalEquity={finalEquity}
										   totalNetProfit={totalNetProfit}
										   returnPct={returnPct}
										   sharpeRatio={sharpeRatio}
										   annualizedPct={annualizedPct}
										   mdd={mdd}
										   calmarRatio={calmarRatio}
										   totalTrades={totalTrades}
										   winningTrades={winningTrades}
										   losingTrades={losingTrades}
										   winRate={winRate}
										   profitFactor={profitFactor}
										   expectancy={expectancy}
										   averageWin={averageWin}
										   averageLoss={averageLoss}
										   payoffRatio={payoffRatio}
										   startingCash={startingCash}
										   totalCommission={totalCommission}
										   totalSlippageCost={totalSlippageCost}
					/>

					<div className="results">
						<h1>Backtest results</h1>

						<KpiCards trades={trades}
								  equities={equities}
								  finalEquity={finalEquity}
								  totalNetProfit={totalNetProfit}
								  returnPct={returnPct}
								  totalTrades={totalTrades}
								  winningTrades={winningTrades}
								  losingTrades={losingTrades}
								  winRate={winRate}
						/>

						<Summary summaries={summaries}
										 onSelectRun={selectRun}
						/>
						<Prices prices={prices}
										trades={trades}
						/>
						<Equities equities={equities}
						/>
						<Drawdowns drawdowns={drawdowns}
						/>
						<LogEvents logEvents={logEvents}
											 logEventRowRunNumber={logEventRowRunNumber}
						/>
						<Trades trades={trades}
										tradeRowRunNumber={tradeRowRunNumber}
						/>

					</div>

				</div>

        </>
    )
}