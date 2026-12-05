# Algorithmic Trading Backtesting Platform

A backtester for rule-based US equity strategies (Trend Following and Mean Reversion) on historical Alpaca bars, with a FastAPI + PostgreSQL backend that stores every run and a React dashboard to launch runs and explore the results.

> **Status:** active development. Engine, API, database and dashboard are complete and tested; deployment is next.

## Features

- Two strategies, signals on today's close and execution at the next bar's open
- Slippage and per-share commission modelling, configurable per run
- Performance metrics: net profit, return %, annualized return, Sharpe ratio, max drawdown, Calmar ratio, win rate, profit factor, expectancy, payoff ratio, total commission and slippage cost
- Every run stored in PostgreSQL (summary, trades, log events, equity curve, drawdowns, prices), with the schema managed by Alembic
- REST API to run backtests and read or delete any stored result
- React dashboard: parameter panel, runs table, KPI cards, price / equity / drawdown charts and a performance statistics panel
- 205 offline Python tests (including a golden master), React component and end-to-end tests, CI on GitHub Actions

**Stack:** Python 3.13 · pandas · FastAPI · SQLModel · PostgreSQL · Alembic · React · Vite · Recharts · pytest · Vitest · Playwright · GitHub Actions

## Quick start

```bash
git clone https://github.com/rad643/AlgoTrading.git
cd AlgoTrading
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

Create two `.env` files:

```text
.env       APCA_API_KEY_ID, APCA_API_SECRET_KEY                                  (Alpaca market data)
api/.env   POSTGRES_USER, POSTGRES_PASSWORD, POSTGRES_SERVER, POSTGRES_PORT, POSTGRES_DB
```

Then create the tables and start both apps:

```bash
alembic upgrade head
uvicorn api.main:app --reload                 # API, docs at http://127.0.0.1:8000/docs
cd dashboard && npm install && npm run dev    # dashboard at http://127.0.0.1:5173
```

## Run with Docker

The image is on Docker Hub as [`rad643/backtester-app`](https://hub.docker.com/r/rad643/backtester-app).

```bash
git clone https://github.com/rad643/AlgoTrading.git
cd AlgoTrading
cp .env.example .env            # add your Alpaca API keys
cp api/.env.example api/.env    # choose a Postgres user, password and database name
docker compose up -d
```

Open http://localhost:8000 for the dashboard and http://localhost:8000/docs for the API. Compose downloads the image, starts Postgres and creates the tables.

## Tests

```bash
pytest tests/                 # 205 Python tests, fully offline
cd dashboard && npm test      # React component tests (Vitest)
npx playwright test           # end-to-end test; needs the API and dashboard running
```

## Project structure

```text
api/            FastAPI app: routes, services, SQLModel tables, settings
engine/         per-day processing that routes to the active strategy
strategies/     Trend Following and Mean Reversion signals and execution
metrics/        performance-metric calculations
data_loading/   Alpaca bar fetching and running averages
dashboard/      React + Vite frontend
migrations/     Alembic schema migrations
tests/          pytest suite, golden master included
main.py         trading engine and standalone experiment runner
```

## Disclaimer

This project is for educational and software-development purposes only. It does not provide financial advice, and simulated backtest results should not be interpreted as evidence of future trading performance.
