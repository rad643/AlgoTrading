from sqlalchemy import text
from sqlmodel import select
from sqlmodel.ext.asyncio.session import AsyncSession

from api.database.models import Summary


class SummaryService:
    """Reads and deletes run summaries."""

    def __init__(self, session: AsyncSession):
        """Keeps the request's async session."""
        self.session = session

    async def read_all(self):
        """Returns every run summary."""
        result = await self.session.exec(select(Summary))
        summary = result.all()
        return summary

    async def read(self, id: int):
        """Returns the summary with this id, or None."""
        summary = await self.session.get(Summary, id)
        return summary

    async def delete_id(self, id: int):
        """first delete all rows in all tables that depend on the corresponding summary row,
        so you can afterwards delete the 1 summary row that all those other table rows depended on"""
        if await self.session.get(Summary, id) is None:
            return False
        for table in ("log_events", "trades", "equities", "drawdowns", "prices"):
            await self.session.execute(
                text(f"DELETE FROM {table} WHERE run_number = :id"), {"id": id}
            )
        await self.session.execute(
            text("DELETE FROM summary WHERE id = :id"), {"id": id}
        )
        await self.session.commit()
        return True

    async def delete_all(self):
        """Deletes all the summary rows in the table.
        Since all other tables depend on the summary table, by deleting all summary rows
        all other rows in all of the other 5 tables will also be deleted"""
        await self.session.execute(
            text(
                "TRUNCATE TABLE log_events, summary, trades, equities, drawdowns, prices RESTART IDENTITY CASCADE"
            )
        )
        await self.session.commit()
