from sqlmodel import col, select
from sqlmodel.ext.asyncio.session import AsyncSession

from api.database.models import Equities


class EquitiesService:
    """Reads and deletes equity rows, for one run or by database id."""

    def __init__(self, session: AsyncSession):
        """Keeps the request's async session."""
        self.session = session

    async def read_id(self, id: int):
        """Returns the equity row with this database id, or None."""
        equities = await self.session.get(Equities, id)
        return equities

    async def read_run_number(self, backtest_run_number: int):
        """Returns every equity row of one run, ordered by day; an empty list if there are none."""
        result = await self.session.exec(
            select(Equities)
            .where(Equities.run_number == backtest_run_number)
            .order_by(col(Equities.day).asc())
        )
        equities = result.all()
        return equities

    async def read_chart(self, backtest_run_number: int):
        """Returns only the fields the equity curve chart draws (day, equity) for every row of one run,
        ordered by day; an empty list if there are none."""
        result = await self.session.exec(
            select(Equities.day, Equities.equity)
            .where(Equities.run_number == backtest_run_number)
            .order_by(col(Equities.day).asc())
        )
        return [{"day": day, "equity": equity} for day, equity in result.all()]

    async def delete_id(self, id: int):
        """Deletes the equity row with this database id. Returns True if it existed, False otherwise."""
        equity = await self.session.get(Equities, id)
        if equity:
            await self.session.delete(equity)
            await self.session.commit()
            return True
        return False

    async def delete_run_number(self, backtest_run_number: int):
        """Deletes every equity row of one run. Returns True if any existed, False otherwise."""
        result = await self.session.exec(
            select(Equities).where(Equities.run_number == backtest_run_number)
        )
        equities = result.all()
        if equities:
            for equity in equities:
                await self.session.delete(equity)
            await self.session.commit()
            return True
        return False
