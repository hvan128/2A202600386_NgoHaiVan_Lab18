"""Fill the official Day 18 finance model template with values for AI Văn grading product.

Methodology: ARPU đi từ WTP (không cost-plus). Cost kiểm tra SAU để đảm bảo GM > AI benchmark.
Sweet-spot pricing = "phàn nàn nhưng vẫn ký" (signal điều chỉnh giá).
"""

from openpyxl import load_workbook
from pathlib import Path

SRC = "/Users/haivan/Documents/AIInActions/assignments/2A202600386_NgoHaiVan_Lab18/Day18-AI-Product-Finance-Model.xlsx"
DST = "/Users/haivan/Documents/AIInActions/assignments/2A202600386_NgoHaiVan_Lab18/NgoHaiVan_Day18.xlsx"

# ============================================================================
# Inputs by scenario (col C = Optimistic, D = Base, E = Pessimistic)
# ============================================================================
# Section 1: Product & Pricing — ARPU đi từ WTP của giáo viên Văn
#   Time-saved value: 15h/đợt × 70-100K/giờ lương = 1.05-1.5M VND/tháng
#   Sweet spot "phàn nàn nhưng vẫn ký" capture 27-33% value
ARPU      = {"C": 500_000,  "D": 400_000,  "E": 250_000}
ADOPTION  = {"C": 0.005,    "D": 0.003,    "E": 0.0005}
# Base 0.3%/mo × 40K TAM = 120 new/mo → 24-mo cumulative ~2,880 (≈ Lab16 SOM upper 2,500)
# Defensible: viral hội GV Văn FB ~10K members + Zalo tổ bộ môn → 120/mo at scale từ M3
# Opt 0.5% = 200/mo (viral fully realized)
# Pes 0.05% = 20/mo (Google free tool freezes market)
TAM       = {"C": 40_000,   "D": 40_000,   "E": 40_000}    # Lab16 SAM = ~40K GV Văn THPT+THCS

# Section 2: COGS components (variable cost / khách / tháng)
#   API: Claude Sonnet ~25K (Opt scale discount) → 35K Base → 50K Pes (cần Opus)
#   Hidden: retraining + HITL + compliance amortized
#   Infra: GCV OCR + hosting allocate per user
API_COST  = {"C": 30_000,   "D": 35_000,   "E": 50_000}
HIDDEN    = {"C": 40_000,   "D": 60_000,   "E": 100_000}
INFRA     = {"C": 25_000,   "D": 30_000,   "E": 40_000}

# Section 3: Customer Behavior
CHURN     = {"C": 0.025,    "D": 0.04,     "E": 0.08}     # AI benchmark < 5%

# Section 4: CAC
#   Mix organic FB hội GV Văn (Lab16 access path) + B2B trường tư
CAC       = {"C": 500_000,  "D": 800_000,  "E": 1_500_000}

# Section 5: Fixed Costs / tháng
#   Pes ASSUMES proactive cut (slide "Good case": cắt 1 dev, giảm marketing → kéo dài runway)
SALARY    = {"C": 80_000_000,  "D": 100_000_000, "E": 80_000_000}
OFFICE    = {"C": 15_000_000,  "D": 20_000_000,  "E": 20_000_000}
MKT_BUDGET= {"C": 20_000_000,  "D": 30_000_000,  "E": 25_000_000}
# IMPORTANT: tránh double-count với CAC×new (đã capture paid acquisition).
# Marketing budget ở đây = BRAND/CONTENT only (1 content writer + light brand ads).

# Section 6: Initial Investment & Cash
INIT_INV  = {"C": 500_000_000,    "D": 500_000_000,    "E": 500_000_000}
INIT_CASH = {"C": 3_000_000_000,  "D": 3_000_000_000,  "E": 3_000_000_000}

# Section 7: WACC
WACC      = {"C": 0.20,     "D": 0.20,     "E": 0.20}

# Section 8: Decision Note (B39, 2-3 sentences)
DECISION_NOTE = (
    "ARPU 400K (Base) ĐI TỪ WTP, KHÔNG cost-plus: GV Văn tiết kiệm 15h/đợt × 70-100K/giờ lương "
    "= 1.05-1.5M VND time-value/tháng → giá đặt ở 'phàn nàn nhưng vẫn ký' (capture ~27% value), "
    "neo theo Notion AI 250K + Canva Pro 320K + side tutoring 200-500K/giờ. "
    "Adoption 0.3%/tháng = 120 GV mới/tháng (24-mo cumulative ~2,880 ≈ Lab16 SOM upper 2,500), "
    "khả thi nhờ Lab16 access path: hội FB GV Văn ~10K members + Zalo tổ bộ môn. "
    "CAC 800K = mix organic FB ~500K + B2B trường tư ~1.5M; Marketing budget 30M chỉ là brand/content "
    "(tránh double-count với CAC×new đã capture paid acquisition). "
    "COGS 125K verify SAU → Gross Margin 69% vượt AI benchmark 40-60% nhờ pricing đúng giá trị. "
    "Pes Runway 16 tháng nhờ proactive cut 1 dev (slide 'Good case'); Pes adoption 0.05% giả định Google free tool."
)

# ============================================================================
# Apply
# ============================================================================
wb = load_workbook(SRC)
ws = wb["1. Assumptions"]

mapping = [
    (7,  ARPU),
    (8,  ADOPTION),
    (9,  TAM),
    (12, API_COST),
    (13, HIDDEN),
    (14, INFRA),
    (18, CHURN),
    (22, CAC),
    (25, SALARY),
    (26, OFFICE),
    (27, MKT_BUDGET),
    (31, INIT_INV),
    (32, INIT_CASH),
    (35, WACC),
]
for row, vals in mapping:
    for col, v in vals.items():
        ws[f"{col}{row}"] = v

ws["B39"] = DECISION_NOTE

# Make sure Tab3 scenario selector is "Base"
wb["3. P&L & ROI"]["C4"] = "Base"

wb.save(DST)
print(f"Saved: {DST}")
