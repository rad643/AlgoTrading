from sqlmodel import col, select
from sqlmodel.ext.asyncio.session import AsyncSession

from api.database.models import Trade


class TradesService:
    """Reads and deletes trades, for one run or by database id."""

    def __init__(self, session: AsyncSession):
        """Keeps the request's async session."""
        self.session = session

    async def read_id(self, id: int):
        """Returns the trade with this database id, or None."""
        trade = await self.session.get(Trade, id)
        return trade

    async def read_run_number(self, backtest_run_number: int):
        """Returns every trade of one run, ordered by id; an empty list if there are none."""
        result = await self.session.exec(
            select(Trade)
            .where(Trade.run_number == backtest_run_number)
            .order_by(col(Trade.id).asc())
        )
        trades = result.all()
        return trades

    async def delete_id(self, id: int):
        """Deletes the trade with this database id. Returns True if it existed, False otherwise."""
        trade = await self.session.get(Trade, id)
        if trade:
            await self.session.delete(trade)
            await self.session.commit()
            return True
        return False

    async def delete_run_number(self, backtest_run_number: int):
        """Deletes every trade of one run. Returns True if any existed, False otherwise."""
        result = await self.session.exec(
            select(Trade).where(Trade.run_number == backtest_run_number)
        )
        trades = result.all()
        if trades:
            for trade in trades:
                await self.session.delete(trade)
            await self.session.commit()
            return True
        return False
