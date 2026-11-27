import datetime

from sqlmodel import Field, Relationship, SQLModel


class LogEvent(SQLModel, table=True):
    """One execution or lifecycle event of a run (BUY_EXECUTED, SELL_EXECUTED, TRADE_CLOSED, ...)."""

    __tablename__ = "log_events"
    id: int | None = Field(default=None, primary_key=True)
    run_number: int = Field(foreign_key="summary.id")
    summary: "Summary" = Relationship()
    day: int | None
    date: datetime.date | None
    ticker: str
    strategy: str
    event_type: str
    message: str
    cash: float
    equity: float
    position: int
    execution_price: float | None
    pnl: float | None
    labels: str | None


class Summary(SQLModel, table=True):
    """One row per backtest run; its id is the run's identity, referenced by every child table."""

    __tablename__ = "summary"
    id: int | None = Field(default=None, primary_key=True)
    ticker: str
    strategy: str
    starting_cash: float
    total_net_profit: float
    mdd: float
    expectancy: float | None
    payoff_ratio: float | None
    profit_factor: float | None
    sharpe_ratio: float | None
    labels: str


class Trade(SQLModel, table=True):
    """One completed trade (entry to exit), with its profit, commission and slippage cost."""

    __tablename__ = "trades"
    id: int | None = Field(default=None, primary_key=True)
    run_number: int = Field(foreign_key="summary.id")
    summary: "Summary" = Relationship()
    ticker: str
    strategy: str
    entry_day: int
    entry_price: float
    exit_day: int
    exit_price: float
    profit: float
    commission: float
    slippage_cost: float
    return_pct: float
    labels: str
    number_trades_took_place: int


class Equities(SQLModel, table=True):
    """The run's marked-to-market equity, one row per day."""

    __tablename__ = "equities"
    id: int | None = Field(default=None, primary_key=True)
    day: int
    run_number: int = Field(foreign_key="summary.id")
    summary: "Summary" = Relationship()
    ticker: str
    strategy: str
    equity: float
    labels: str


class Drawdowns(SQLModel, table=True):
    """The run's drawdown from the running equity peak, one row per day."""

    __tablename__ = "drawdowns"
    id: int | None = Field(default=None, primary_key=True)
    day: int
    run_number: int = Field(foreign_key="summary.id")
    summary: "Summary" = Relationship()
    ticker: str
    strategy: str
    equity: float
    peak_so_far: float
    drawdown: float
    drawdown_pct: float
    labels: str


class Prices(SQLModel, table=True):
    """The run's closing price and running average, one row per day."""

    __tablename__ = "prices"
    id: int | None = Field(default=None, primary_key=True)
    day: int
    date: datetime.date
    run_number: int = Field(foreign_key="summary.id")
    summary: "Summary" = Relationship()
    ticker: str
    strategy: str
    closing_price: float
    average: float | None
