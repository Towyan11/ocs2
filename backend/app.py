from fastapi import FastAPI, APIRouter
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Omar Consulting Management System")

# Allow frontend running on a different origin to access the API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ===== الموارد البشرية HR =====
hr_router = APIRouter()

@hr_router.get("/employees")
def list_employees():
    return [
        {"id": 1, "name": "موظف افتراضي - كفو اتش ار", "role": "HR Coordinator"},
        {"id": 2, "name": "موظف افتراضي - كفو تدريب", "role": "Training Specialist"}
    ]

# ===== المالية Finance =====
finance_router = APIRouter()

@finance_router.get("/reports")
def finance_reports():
    return {
        "monthly_income": 500000,
        "monthly_expenses": 320000,
        "profit": 180000
    }

# ===== إدارة العملاء CRM =====
crm_router = APIRouter()

@crm_router.get("/clients")
def clients_list():
    return [
        {"id": 101, "name": "شركة ABC", "status": "نشط"},
        {"id": 102, "name": "شركة XYZ", "status": "قيد المتابعة"}
    ]

# ===== العلاقات الحكومية Gov Relations =====
gov_router = APIRouter()

@gov_router.get("/licenses")
def gov_licenses():
    return [
        {"license_id": "L-2025-001", "status": "سارية"},
        {"license_id": "L-2025-002", "status": "بانتظار التجديد"}
    ]

# ===== الذكاء الاصطناعي AI Advisor =====
ai_router = APIRouter()

@ai_router.get("/weekly_report")
def weekly_report(client_id: str):
    return {
        "client_id": client_id,
        "advisor_name": "Mr. Kafu",
        "recommendations": [
            "مراجعة النفقات وتقليل المصاريف الثابتة.",
            "زيادة الحملات التسويقية عبر المنصات الرقمية."
        ]
    }

# تسجيل الـ Routers
app.include_router(hr_router, prefix="/hr", tags=["HR"])
app.include_router(finance_router, prefix="/finance", tags=["Finance"])
app.include_router(crm_router, prefix="/crm", tags=["CRM"])
app.include_router(gov_router, prefix="/gov_relations", tags=["Gov Relations"])
app.include_router(ai_router, prefix="/ai_advisor", tags=["AI Advisor"])
