from fastapi import APIRouter, HTTPException, status

from api.router.dependencies import StatisticsServiceDep

router_statistics = APIRouter(tags=["statistics"])


@router_statistics.get("/final_equity/{id}")
async def get_final_equity_id(id: int, statistics_service: StatisticsServiceDep):
    """Returns the run's final equity; 404 if the run does not exist."""

    final_equity = await statistics_service.final_equity(id)
    if final_equity is not None:
        return final_equity
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Given id number {id} doesn't exist",
    )


@router_statistics.get("/total_net_profit/{id}")
async def get_total_net_profit_id(id: int, statistics_service: StatisticsServiceDep):
    """Returns the run's total net profit (0 or null are valid values); 404 if the run does not exist."""

    if await statistics_service.final_equity(id) is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Given id number {id} doesn't exist",
        )
    return await statistics_service.total_net_profit(id)


@router_statistics.get("/return_pct/{id}")
async def get_return_pct_id(id: int, statistics_service: StatisticsServiceDep):
    """Returns the run's return % (0 or null are valid values); 404 if the run does not exist."""

    if await statistics_service.final_equity(id) is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Given id number {id} doesn't exist",
        )
    return await statistics_service.return_pct(id)


@router_statistics.get("/sharpe_ratio/{id}")
async def get_sharpe_ratio_id(id: int, statistics_service: StatisticsServiceDep):
    """Returns the run's Sharpe ratio (0 or null are valid values); 404 if the run does not exist."""

    if await statistics_service.final_equity(id) is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Given id number {id} doesn't exist",
        )
    return await statistics_service.sharpe_ratio(id)


@router_statistics.get("/annualized_pct/{id}")
async def get_annualized_pct_id(id: int, statistics_service: StatisticsServiceDep):
    """Returns the run's annualized return % (0 or null are valid values); 404 if the run does not exist."""

    if await statistics_service.final_equity(id) is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Given id number {id} doesn't exist",
        )
    return await statistics_service.annualized_pct(id)


@router_statistics.get("/maximum_drawdown/{id}")
async def get_mdd_id(id: int, statistics_service: StatisticsServiceDep):
    """Returns the run's maximum drawdown % (0 or null are valid values); 404 if the run does not exist."""

    if await statistics_service.final_equity(id) is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Given id number {id} doesn't exist",
        )
    return await statistics_service.mdd(id)


@router_statistics.get("/calmar_ratio/{id}")
async def get_calmar_ratio_id(id: int, statistics_service: StatisticsServiceDep):
    """Returns the run's Calmar ratio (0 or null are valid values); 404 if the run does not exist."""

    if await statistics_service.final_equity(id) is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Given id number {id} doesn't exist",
        )
    return await statistics_service.calmar_ratio(id)


@router_statistics.get("/total_trades/{id}")
async def get_total_trades_id(id: int, statistics_service: StatisticsServiceDep):
    """Returns the run's number of trades (0 or null are valid values); 404 if the run does not exist."""

    if await statistics_service.final_equity(id) is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Given id number {id} doesn't exist",
        )
    return await statistics_service.total_trades(id)


@router_statistics.get("/winning_trades/{id}")
async def get_winning_trades_id(id: int, statistics_service: StatisticsServiceDep):
    """Returns the run's number of winning trades (0 or null are valid values); 404 if the run does not exist."""

    if await statistics_service.final_equity(id) is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Given id number {id} doesn't exist",
        )
    return await statistics_service.winning_trades(id)


@router_statistics.get("/losing_trades/{id}")
async def get_losing_trades_id(id: int, statistics_service: StatisticsServiceDep):
    """Returns the run's number of losing trades (0 if none); 404 if the run does not exist."""

    if await statistics_service.final_equity(id) is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Given id number {id} doesn't exist",
        )
    return await statistics_service.losing_trades(id)


@router_statistics.get("/win_rate/{id}")
async def get_win_rate_id(id: int, statistics_service: StatisticsServiceDep):
    """Returns the run's win rate %; 404 if the run does not exist."""

    win_rate = await statistics_service.win_rate(id)
    if win_rate is not None:
        return win_rate
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Given id number {id} doesn't exist",
    )


@router_statistics.get("/profit_factor/{id}")
async def get_profit_factor_id(id: int, statistics_service: StatisticsServiceDep):
    """Returns the run's profit factor (null when undefined); 404 if the run does not exist."""

    if await statistics_service.final_equity(id) is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Given id number {id} doesn't exist",
        )
    return await statistics_service.profit_factor(id)


@router_statistics.get("/expectancy/{id}")
async def get_expectancy_id(id: int, statistics_service: StatisticsServiceDep):
    """Returns the run's expectancy per trade (null when undefined); 404 if the run does not exist."""

    if await statistics_service.final_equity(id) is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Given id number {id} doesn't exist",
        )
    return await statistics_service.expectancy(id)


@router_statistics.get("/average_win/{id}")
async def get_average_win_id(id: int, statistics_service: StatisticsServiceDep):
    """Returns the run's average win; 404 if the run does not exist."""

    average_win = await statistics_service.average_win(id)
    if average_win is not None:
        return average_win
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Given id number {id} doesn't exist",
    )


@router_statistics.get("/average_loss/{id}")
async def get_average_loss_id(id: int, statistics_service: StatisticsServiceDep):
    """Returns the run's average loss; 404 if the run does not exist."""

    average_loss = await statistics_service.average_loss(id)
    if average_loss is not None:
        return average_loss
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Given id number {id} doesn't exist",
    )


@router_statistics.get("/payoff_ratio/{id}")
async def get_payoff_ratio_id(id: int, statistics_service: StatisticsServiceDep):
    """Returns the run's payoff ratio (null when undefined); 404 if the run does not exist."""

    if await statistics_service.final_equity(id) is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Given id number {id} doesn't exist",
        )
    return await statistics_service.payoff_ratio(id)


@router_statistics.get("/starting_cash/{id}")
async def get_starting_cash_id(id: int, statistics_service: StatisticsServiceDep):
    """Returns the run's starting cash; 404 if the run does not exist."""

    starting_cash = await statistics_service.starting_cash(id)
    if starting_cash is not None:
        return starting_cash
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Given id number {id} doesn't exist",
    )


@router_statistics.get("/total_commission/{id}")
async def get_total_commission_id(id: int, statistics_service: StatisticsServiceDep):
    """Returns the run's total commission; 404 if the run does not exist."""

    total_commission = await statistics_service.total_commission(id)
    if total_commission is not None:
        return total_commission
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Given id number {id} doesn't exist",
    )


@router_statistics.get("/total_slippage_cost/{id}")
async def get_total_slippage_cost_id(id: int, statistics_service: StatisticsServiceDep):
    """Returns the run's total slippage cost; 404 if the run does not exist."""

    total_slippage_cost = await statistics_service.total_slippage_cost(id)
    if total_slippage_cost is not None:
        return total_slippage_cost
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Given id number {id} doesn't exist",
    )
