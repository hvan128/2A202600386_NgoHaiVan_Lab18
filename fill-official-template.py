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
ARPU      = {"C": 300_000,  "D": 200_000,  "E": 120_000}
# GIÁ THẤP HƠN — mass-market accessible cho GV phổ thông VN.
# WTP analysis: 15h saved × 70-100K/giờ = 1.05-1.5M time-value
# Opt 300K = capture 25% value (school-paid premium tier)
# Base 200K = capture 17% value, ngưỡng "ouch but pay" thực tế hơn cho GV personal pay
# Pes 120K = price floor khi có competitor free; chỉ giữ price-sensitive GV

ADOPTION  = {"C": 0.0002,   "D": 0.0065,   "E": 0.0008}
# Opt 0.02% × 1.3M TAM = 260 new/mo (capture 0.24% TAM trong 24mo — viral lan toàn ngành GD)
# Base 0.65% × 40K = 260 new/mo → active@24 = 2,393 ≈ Lab16 SOM upper 2,500
# Pes 0.08% × 40K = 32 new/mo (frozen market vì Google free tool)

TAM       = {"C": 1_300_000, "D": 40_000,  "E": 40_000}
# Opt TAM = TOÀN BỘ giáo viên VN: K12 ~1.2M + đại học ~80K + sau ĐH/giáo dục khác ~50K = 1.3M
# Base/Pes giữ niche Văn THPT+THCS = 40K (Lab16 SAM)

# Section 2: COGS components (variable cost / khách / tháng) — GIẢM
# Dùng Haiku/Sonnet mix cho mass-market thay vì Sonnet/Opus full
# API: Claude Haiku ~10-15K (Opt) → 22K Base → 30K Pes (cần model lớn hơn cho quality khi user phàn nàn)
API_COST  = {"C": 18_000,   "D": 22_000,   "E": 30_000}
HIDDEN    = {"C": 25_000,   "D": 35_000,   "E": 60_000}   # retraining + HITL nhẹ hơn cho mass tier
INFRA     = {"C": 12_000,   "D": 18_000,   "E": 25_000}

# Section 3: Customer Behavior — VN reality 10% là realistic
CHURN     = {"C": 0.05,     "D": 0.10,     "E": 0.18}
# Slide benchmark AI < 5% là target cho mature; thị trường VN 10% là realistic baseline cho early-stage

# Section 4: CAC — GIẢM vì giá thấp hơn → S&M phải scale theo
CAC       = {"C": 200_000,  "D": 300_000,  "E": 600_000}
# Mostly organic FB hội GV + content marketing; B2B chỉ với trường tư segment riêng

# Section 5: Fixed Costs / tháng — GIẢM (lean ops)
SALARY    = {"C": 60_000_000, "D": 70_000_000, "E": 60_000_000}
# Lean team: 2 dev + 1 PM + freelance designer (~40-60M)
OFFICE    = {"C": 10_000_000, "D": 15_000_000, "E": 15_000_000}
MKT_BUDGET= {"C": 10_000_000, "D": 15_000_000, "E": 10_000_000}
# Marketing budget = brand/content only (CAC×new đã capture paid)

# Section 6: Initial Investment & Cash — GIẢM
INIT_INV  = {"C": 300_000_000,    "D": 300_000_000,    "E": 300_000_000}
# Lean MVP: 2 dev × 3 tháng × 30M + setup 30M + compliance 20M + initial pilot 50M = ~290M
INIT_CASH = {"C": 2_000_000_000,  "D": 2_000_000_000,  "E": 2_000_000_000}
# 2B VND ($80K) — vừa đủ Pes Runway 16 tháng, Base reach break-even M8 còn dư ~2.5B

# Section 7: WACC
WACC      = {"C": 0.20,     "D": 0.20,     "E": 0.20}

# Section 8: Decision Note (B39, 2-3 sentences)
DECISION_NOTE = (
    "ARPU 200K (Base) ĐI TỪ WTP của GV phổ thông — capture 17% time-value (15h × 70-100K/giờ = 1.05-1.5M), "
    "ngưỡng giá mass-market accessible cho GV personal pay (anchor: Notion AI 250K, Canva Pro 320K). "
    "Churn 10% = realistic VN baseline (slide benchmark 5% là target cho mature, không phải early-stage VN). "
    "Adoption Base 0.65% × 40K TAM = 260 GV mới/tháng → active@24 = 2,393 (≈ Lab16 SOM 2,500); "
    "Opt mở TAM = toàn bộ GV VN (1.3M: K12 + ĐH + sau ĐH) với 0.02% adoption = 260/mo. "
    "Lean MVP 300M init + cash 2B vừa đủ Pes Runway 16 tháng. "
    "COGS 75K (Haiku-tier API + retraining nhẹ) verify SAU → GM 62%, đạt AI benchmark 40-60%."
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
