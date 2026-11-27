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

    async def delete(self, id: int):
        """Deletes the summary with this id. Returns True if it existed, False otherwise."""
        summary = await self.session.get(Summary, id)
        if summary:
            await self.session.delete(summary)
            await self.session.commit()
            return True
        return False
