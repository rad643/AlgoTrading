from sqlmodel import col, select
from sqlmodel.ext.asyncio.session import AsyncSession

from api.database.models import Drawdowns


class DrawdownsService:
    """Reads and deletes drawdown rows, for one run or by database id."""

    def __init__(self, session: AsyncSession):
        """Keeps the request's async session."""
        self.session = session

    async def read_id(self, id: int):
        """Returns the drawdown row with this database id, or None."""
        drawdowns = await self.session.get(Drawdowns, id)
        return drawdowns

    async def read_run_number(self, backtest_run_number: int):
        """Returns every drawdown row of one run, ordered by day; an empty list if there are none."""
        result = await self.session.exec(
            select(Drawdowns)
            .where(Drawdowns.run_number == backtest_run_number)
            .order_by(col(Drawdowns.day).asc())
        )
        drawdowns = result.all()
        return drawdowns

    async def read_chart(self, backtest_run_number: int):
        """Returns only the fields the drawdown chart draws (day, drawdown_pct) for every row of one run,
        ordered by day; an empty list if there are none."""
        result = await self.session.exec(
            select(Drawdowns.day, Drawdowns.drawdown_pct)
            .where(Drawdowns.run_number == backtest_run_number)
            .order_by(col(Drawdowns.day).asc())
        )
        return [
            {"day": day, "drawdown_pct": drawdown_pct}
            for day, drawdown_pct in result.all()
        ]

    async def delete_id(self, id: int):
        """Deletes the drawdown row with this database id. Returns True if it existed, False otherwise."""
        drawdown = await self.session.get(Drawdowns, id)
        if drawdown:
            await self.session.delete(drawdown)
            await self.session.commit()
            return True
        return False

    async def delete_run_number(self, backtest_run_number: int):
        """Deletes every drawdown row of one run. Returns True if any existed, False otherwise."""
        result = await self.session.exec(
            select(Drawdowns).where(Drawdowns.run_number == backtest_run_number)
        )
        drawdowns = result.all()
        if drawdowns:
            for drawdown in drawdowns:
                await self.session.delete(drawdown)
            await self.session.commit()
            return True
        return False
