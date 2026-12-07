from fastapi import APIRouter, HTTPException, status

from api.router.dependencies import EquitiesServiceDep

router_equities = APIRouter(tags=["equities"])


@router_equities.get("/equity_id/{id}")
async def get_equity_id(id: int, equities_service: EquitiesServiceDep):
    """Returns one equity row by database id; 404 if it does not exist."""

    equity = await equities_service.read_id(id)
    if equity:
        return equity
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Given id number {id} doesn't exist",
    )


@router_equities.get("/equities_backtest_run_number/{backtest_run_number}")
async def get_equities_backtest_run_number(
    backtest_run_number: int, equities_service: EquitiesServiceDep
):
    """Returns the equity curve of one run; empty list if the run has none."""

    return await equities_service.read_run_number(backtest_run_number)


@router_equities.delete("/equity_id/{id}")
async def delete_equity(id: int, equities_service: EquitiesServiceDep):
    """Deletes one equity row by database id; 404 if it does not exist."""

    equity = await equities_service.delete_id(id)
    if equity:
        return {"message": f"Equity with id number {id} has been deleted"}
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Given id number {id} doesn't exist",
    )


@router_equities.delete("/equities_backtest_run_number/{backtest_run_number}")
async def delete_equities(
    backtest_run_number: int, equities_service: EquitiesServiceDep
):
    """Deletes the equity curve of one run; succeeds even if the run has none."""

    await equities_service.delete_run_number(backtest_run_number)
    return {
        "message": f"Equities with backtest run number {backtest_run_number} have been deleted"
    }


@router_equities.get("/equities_chart/{backtest_run_number}")
async def get_equities_chart(
    backtest_run_number: int, equities_service: EquitiesServiceDep
):
    """Returns only the fields the equity curve chart draws, for every row of one run; empty list if none."""

    return await equities_service.read_chart(backtest_run_number)
