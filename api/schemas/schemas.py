from pydantic import BaseModel, model_validator
from sqlmodel import Field
from typing_extensions import Self


class BacktestConfig(BaseModel):
    """Request body for /run_backtest: the ExecutionState fields plus the Alpaca fetch window
    (timeframe, start, end, limit), which the route excludes before building the state.
    """

    trendMethod: bool = Field(default=False)
    symbol: str
    cashValue: float
    ticker_name: str
    timeframe: str = Field(default="1Day")
    start: str = Field(default="2024-01-16")
    end: str = Field(default="2026-01-13")
    limit: int = Field(default=1000)
    fixed_bps: float = Field(default=0.0005)
    flat_fee_per_share: float = Field(default=0.005)
    positionSizing: float = Field(default=0.2)

    @model_validator(mode="after")
    def check_time_window(self) -> Self:
        """Rejects a window whose start date comes after its end date (a 422).

        Comparing the strings is only correct because both are YYYY-MM-DD.
        """
        if self.start > self.end:
            raise ValueError("Start date must come before end")
        return self
