# AI-Powered Portfolio Optimization System

This package contains a complete scaffold for an AI-powered portfolio optimization system:
- FastAPI backend (data ingestion, optimization endpoints, PostgreSQL)
- Dash frontend (interactive dashboard)
- Docker Compose to run Postgres + backend + frontend
- Includes common finance/data libraries: pandas, yfinance, pandas-datareader, numpy, scipy, scikit-learn, statsmodels, plotly, dash, etc.

## How to run (local, with Docker)
1. Install Docker and Docker Compose.
2. From the project root run:
   ```bash
   docker-compose up --build
   ```
3. Frontend dashboard: http://localhost:8050
   Backend API (docs): http://localhost:8000/docs

## Notes
- Database credentials are set in docker-compose.yml (user: `portfolio_user`, pass: `changeme`, db: `portfolio`).
- The backend includes a seeder to add example tickers and to fetch historical prices via `yfinance`.
- The RL training code is included as a placeholder; heavy RL libraries are optional.

