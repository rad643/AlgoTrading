from sqlmodel import col, select
from sqlmodel.ext.asyncio.session import AsyncSession

from api.database.models import LogEvent


class LogEventsService:
    """Reads and deletes log events, for one run or by database id."""

    def __init__(self, session: AsyncSession):
        """Keeps the request's async session."""
        self.session = session

    async def read_id(self, id: int):
        """Returns the log event with this database id, or None."""
        log_event = await self.session.get(LogEvent, id)
        return log_event

    async def read_run_number(self, backtest_run_number: int):
        """Returns every log event of one run, ordered by id; an empty list if there are none."""
        result = await self.session.exec(
            select(LogEvent)
            .where(LogEvent.run_number == backtest_run_number)
            .order_by(col(LogEvent.id).asc())
        )
        log_events = result.all()
        return log_events

    async def delete_id(self, id: int):
        """Deletes the log event with this database id. Returns True if it existed, False otherwise."""
        log_event = await self.session.get(LogEvent, id)
        if log_event:
            await self.session.delete(log_event)
            await self.session.commit()
            return True
        return False

    async def delete_run_number(self, backtest_run_number: int):
        """Deletes every log event of one run. Returns True if any existed, False otherwise."""
        result = await self.session.exec(
            select(LogEvent).where(LogEvent.run_number == backtest_run_number)
        )
        log_events = result.all()
        if log_events:
            for event in log_events:
                await self.session.delete(event)
            await self.session.commit()
            return True
        return False
