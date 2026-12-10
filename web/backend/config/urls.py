import json
from pathlib import Path
from django.contrib import admin
from django.urls import path
from django.http import JsonResponse

DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "dashboard_data.json"

def index(request):
    return JsonResponse({"status": "running", "api_url": "/api/dashboard/"})

def get_dashboard_data(request):
    if not DATA_FILE.exists():
        return JsonResponse({"error": "dashboard_data.json 파일이 없습니다. 노트북 추출 셀을 먼저 실행해 주세요."}, status=404)
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)
    return JsonResponse(data, json_dumps_params={'ensure_ascii': False})

urlpatterns = [
    path('', index),
    path('admin/', admin.site.urls),
    path('api/dashboard/', get_dashboard_data),
]