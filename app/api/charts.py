from typing import List, Optional
from fastapi import APIRouter, Depends, Query

from app.auth import get_current_user
from app.schemas.budget import CategorySummaryResponse, MonthlyTotalsPoint
from app.crud.budget import get_category_summary, get_monthly_totals

router = APIRouter()


@router.get("/api/charts/monthly-totals", response_model=List[MonthlyTotalsPoint])
async def monthly_totals(
    user: str = Depends(get_current_user),
):
    return get_monthly_totals()


@router.get("/api/charts/category-summary", response_model=CategorySummaryResponse)
async def category_summary(
    months: Optional[int] = Query(None, ge=1, le=120),
    user: str = Depends(get_current_user),
):
    return get_category_summary(months)
