from fastapi import APIRouter, HTTPException, status

from api.router.dependencies import LogEventsServiceDep

router_log_events = APIRouter(tags=["log_events"])


@router_log_events.get("/log_event_id/{id}")
async def get_log_event_id(id: int, log_events_service: LogEventsServiceDep):
    """Returns one log event by database id; 404 if it does not exist."""

    log_event = await log_events_service.read_id(id)
    if log_event:
        return log_event
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Given id number {id} doesn't exist",
    )


@router_log_events.get("/log_events_backtest_run_number/{backtest_run_number}")
async def get_log_events_run_number(
    backtest_run_number: int, log_events_service: LogEventsServiceDep
):
    """Returns the log events of one run; empty list if the run has none."""

    return await log_events_service.read_run_number(backtest_run_number)


@router_log_events.delete("/log_event_id/{id}")
async def delete_log_event(id: int, log_events_service: LogEventsServiceDep):
    """Deletes one log event by database id; 404 if it does not exist."""

    log_event = await log_events_service.delete_id(id)
    if log_event:
        return {"message": f"Log event with id number {id} has been deleted"}
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Given id number {id} doesn't exist",
    )


@router_log_events.delete("/log_events_backtest_run_number/{backtest_run_number}")
async def delete_log_events(
    backtest_run_number: int, log_events_service: LogEventsServiceDep
):
    """Deletes the log events of one run; succeeds even if the run has none."""

    await log_events_service.delete_run_number(backtest_run_number)
    return {
        "message": f"Log events with backtest run number {backtest_run_number} have been deleted"
    }
