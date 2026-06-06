from pydantic import BaseModel
from typing import Dict, Any, List, Optional

class AssetCreate(BaseModel):
    ticker: str
    name: Optional[str] = None

class PortfolioCreate(BaseModel):
    name: str
    weights: Dict[str, float]

class BacktestOut(BaseModel):
    portfolio_id: int
    metrics: Dict[str, Any]
