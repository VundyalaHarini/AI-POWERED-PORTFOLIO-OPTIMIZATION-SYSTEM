# Simple seeder to add a few assets and seed price data (uses yfinance)
from sqlalchemy.orm import Session
import yfinance as yf
from models import Asset
from database import SessionLocal, engine, Base

def seed_assets(session: Session, tickers):
    for t in tickers:
        exists = session.query(Asset).filter(Asset.ticker==t).first()
        if not exists:
            session.add(Asset(ticker=t, name=t))
    session.commit()

if __name__ == '__main__':
    Base.metadata.create_all(bind=engine)
    session = SessionLocal()
    tickers = ['AAPL','MSFT','GOOG','TSLA','AMZN']
    seed_assets(session, tickers)
    print('Seeded assets:', tickers)
