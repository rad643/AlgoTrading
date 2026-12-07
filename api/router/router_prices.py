from fastapi import APIRouter, HTTPException, status

from api.router.dependencies import PricesServiceDep

router_prices = APIRouter(tags=["prices"])


@router_prices.get("/price_id/{id}")
async def get_price_id(id: int, prices_service: PricesServiceDep):
    """Returns one price row by database id; 404 if it does not exist."""

    price = await prices_service.read_id(id)
    if price:
        return price
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Given id number {id} doesn't exist",
    )


@router_prices.get("/prices_backtest_run_number/{backtest_run_number}")
async def get_prices_backtest_run_number(
    backtest_run_number: int, prices_service: PricesServiceDep
):
    """Returns the price series of one run; empty list if the run has none."""

    return await prices_service.read_run_number(backtest_run_number)


@router_prices.delete("/price_id/{id}")
async def delete_price(id: int, prices_service: PricesServiceDep):
    """Deletes one price row by database id; 404 if it does not exist."""

    price = await prices_service.delete_id(id)
    if price:
        return {"message": f"Price with id number {id} has been deleted"}
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Given id number {id} doesn't exist",
    )


@router_prices.delete("/prices_backtest_run_number/{backtest_run_number}")
async def delete_prices(backtest_run_number: int, prices_service: PricesServiceDep):
    """Deletes the price series of one run; succeeds even if the run has none."""

    await prices_service.delete_run_number(backtest_run_number)
    return {
        "message": f"Prices with backtest run number {backtest_run_number} have been deleted"
    }


@router_prices.get("/prices_chart/{backtest_run_number}")
async def get_prices_chart(backtest_run_number: int, prices_service: PricesServiceDep):
    """Returns only the fields the price chart draws, for every row of one run; empty list if none."""

    return await prices_service.read_chart(backtest_run_number)
