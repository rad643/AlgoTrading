from sqlmodel import col, select
from sqlmodel.ext.asyncio.session import AsyncSession

from api.database.models import Prices


class PricesService:
    """Reads and deletes price rows, for one run or by database id."""

    def __init__(self, session: AsyncSession):
        """Keeps the request's async session."""
        self.session = session

    async def read_id(self, id: int):
        """Returns the price row with this database id, or None."""
        price = await self.session.get(Prices, id)
        return price

    async def read_run_number(self, backtest_run_number: int):
        """Returns every price row of one run, ordered by day; an empty list if there are none."""
        result = await self.session.exec(
            select(Prices)
            .where(Prices.run_number == backtest_run_number)
            .order_by(col(Prices.day).asc())
        )
        prices = result.all()
        return prices

    async def read_chart(self, backtest_run_number: int):
        """Returns only the fields the price chart draws (day, closing_price, average) for every row of one run,
        ordered by day; an empty list if there are none."""
        result = await self.session.exec(
            select(Prices.day, Prices.closing_price, Prices.average)
            .where(Prices.run_number == backtest_run_number)
            .order_by(col(Prices.day).asc())
        )
        return [
            {"day": day, "closing_price": closing_price, "average": average}
            for day, closing_price, average in result.all()
        ]

    async def delete_id(self, id: int):
        """Deletes the price row with this database id. Returns True if it existed, False otherwise."""
        price = await self.session.get(Prices, id)
        if price:
            await self.session.delete(price)
            await self.session.commit()
            return True
        return False

    async def delete_run_number(self, backtest_run_number: int):
        """Deletes every price row of one run. Returns True if any existed, False otherwise."""
        result = await self.session.exec(
            select(Prices).where(Prices.run_number == backtest_run_number)
        )
        prices = result.all()
        if prices:
            for price in prices:
                await self.session.delete(price)
            await self.session.commit()
            return True
        return False
