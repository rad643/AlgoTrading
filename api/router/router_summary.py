from fastapi import APIRouter, HTTPException, status

from api.router.dependencies import SummaryServiceDep

router_summary = APIRouter(tags=["summary"])


@router_summary.get("/summary")
async def summary(summary_service: SummaryServiceDep):
    """Returns every run summary; empty list if there are none."""

    summary = await summary_service.read_all()
    return summary


@router_summary.get("/summary/{id}")
async def get_summary(id: int, summary_service: SummaryServiceDep):
    """Returns one run summary by id; 404 if it does not exist."""

    summary = await summary_service.read(id)
    if summary:
        return summary
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Id number {id} doesn't exist",
    )


@router_summary.delete("/summary/{id}")
async def delete_summary(id: int, summary_service: SummaryServiceDep):
    """Deletes one run summary by id; 404 if it does not exist."""

    summary = await summary_service.delete_id(id)
    if summary:
        return {"message": f"Summary with id number {id} has been deleted"}
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Id number {id} doesn't exist",
    )


@router_summary.delete("/summaries")
async def delete_summaries(summary_service: SummaryServiceDep):
    """Deletes all summary rows, hence deleting all other rows in all of the other tables"""
    await summary_service.delete_all()
    return {"message": "All backtest runs have been deleted"}
