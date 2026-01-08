from fastapi import APIRouter, Query
from services.services_loganalyzer import LogAnalyzer

router = APIRouter()

@router.get("/logs")
def get_logs(level: str = Query(..., description="info, error, or warning")):
    analyzer = LogAnalyzer()
    return analyzer.analyze(level)






