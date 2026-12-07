from fastapi import APIRouter, HTTPException, status

from api.router.dependencies import DrawdownsServiceDep

router_drawdowns = APIRouter(tags=["drawdowns"])


@router_drawdowns.get("/drawdown_id/{id}")
async def get_drawdown_id(id: int, drawdowns_service: DrawdownsServiceDep):
    """Returns one drawdown row by database id; 404 if it does not exist."""

    drawdown = await drawdowns_service.read_id(id)
    if drawdown:
        return drawdown
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Given id number {id} doesn't exist",
    )


@router_drawdowns.get("/drawdowns_backtest_run_number/{backtest_run_number}")
async def get_drawdowns_backtest_run_number(
    backtest_run_number: int, drawdowns_service: DrawdownsServiceDep
):
    """Returns the drawdown series of one run; empty list if the run has none."""

    return await drawdowns_service.read_run_number(backtest_run_number)


@router_drawdowns.delete("/drawdown_id/{id}")
async def delete_drawdown(id: int, drawdowns_service: DrawdownsServiceDep):
    """Deletes one drawdown row by database id; 404 if it does not exist."""

    drawdown = await drawdowns_service.delete_id(id)
    if drawdown:
        return {"message": f"Drawdown with id number {id} has been deleted"}
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Given id number {id} doesn't exist",
    )


@router_drawdowns.delete("/drawdowns_backtest_run_number/{backtest_run_number}")
async def delete_drawdowns(
    backtest_run_number: int, drawdowns_service: DrawdownsServiceDep
):
    """Deletes the drawdown series of one run; succeeds even if the run has none."""

    await drawdowns_service.delete_run_number(backtest_run_number)
    return {
        "message": f"Drawdowns with backtest run number {backtest_run_number} have been deleted"
    }


@router_drawdowns.get("/drawdowns_chart/{backtest_run_number}")
async def get_drawdowns_chart(
    backtest_run_number: int, drawdowns_service: DrawdownsServiceDep
):
    """Returns only the fields the drawdown chart draws, for every row of one run; empty list if none."""

    return await drawdowns_service.read_chart(backtest_run_number)
