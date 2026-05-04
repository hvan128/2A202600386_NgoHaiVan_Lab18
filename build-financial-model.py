"""Generate NgoHaiVan_Day18.xlsx — AI Financial Model for AI Essay Grading Product (Lab16-17 idea).

Currency: VND (Vietnamese đồng). All monetary values stored as raw VND.
3 tabs: Assumptions | Unit Economics | P&L & ROI
3 scenarios: Optimistic | Base | Pessimistic
"""

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from openpyxl.formatting.rule import CellIsRule

YELLOW = PatternFill("solid", fgColor="FFF2CC")  # input cells
GREEN = PatternFill("solid", fgColor="E2EFDA")   # calculated/output
GREY = PatternFill("solid", fgColor="D9D9D9")    # section header
BLUE = PatternFill("solid", fgColor="DDEBF7")    # sub-header
RED_FILL = PatternFill("solid", fgColor="F8CBAD")
BOLD = Font(bold=True)
BOLD_WHITE = Font(bold=True, color="FFFFFF")
HEADER = PatternFill("solid", fgColor="305496")
THIN = Side(border_style="thin", color="BFBFBF")
BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)
CENTER = Alignment(horizontal="center", vertical="center", wrap_text=True)
LEFT = Alignment(horizontal="left", vertical="center", wrap_text=True)
RIGHT = Alignment(horizontal="right", vertical="center")

VND = '#,##0" ₫"'
PCT = '0.0%'
NUM = '#,##0'
RATIO = '0.00'

wb = Workbook()

# -----------------------------------------------------------------------------
# TAB 1 — ASSUMPTIONS
# -----------------------------------------------------------------------------
ws1 = wb.active
ws1.title = "1. Assumptions"

ws1.column_dimensions['A'].width = 42
for col in ['B', 'C', 'D']:
    ws1.column_dimensions[col].width = 18
ws1.column_dimensions['E'].width = 50

def section(ws, row, title):
    ws.cell(row=row, column=1, value=title).font = BOLD_WHITE
    for c in range(1, 6):
        ws.cell(row=row, column=c).fill = HEADER
    ws.cell(row=row, column=1).alignment = LEFT

def header_row(ws, row, labels):
    for i, lab in enumerate(labels):
        cell = ws.cell(row=row, column=i+1, value=lab)
        cell.font = BOLD
        cell.fill = BLUE
        cell.alignment = CENTER
        cell.border = BORDER

# Title block
ws1.cell(row=1, column=1, value="AI FINANCIAL MODEL — Day 18 Lab").font = Font(bold=True, size=14)
ws1.cell(row=2, column=1, value="Product: AI Agent chấm bài tự luận Ngữ Văn THPT (từ Lab16-17)")
ws1.cell(row=3, column=1, value="Owner: Ngô Hải Văn — 2A202600386")
ws1.cell(row=4, column=1, value="Currency: VND  |  Horizon: 24 tháng  |  Yellow cells = input")

ws1.cell(row=5, column=1, value="LUẬT CHƠI: chỉ điền vào ô MÀU VÀNG. Excel lo phần toán.").font = Font(italic=True, color="C00000")

# === Section: Macro & Initial Investment ===
r = 7
section(ws1, r, "A. MACRO & VỐN ĐẦU TƯ BAN ĐẦU")
r += 1
header_row(ws1, r, ["Khoản mục", "Giá trị", "", "", "Ghi chú / Logic PM"])
r += 1

macro_rows = [
    ("Tiền mặt khởi điểm (cash on hand)", 3_000_000_000, "Pre-seed ~ $120K (founder + angel) — buffer cho ramp 12-18 tháng"),
    ("Discount rate (WACC) / năm", 0.20, "AI startup rủi ro cao → VC kỳ vọng ≥ 20%/năm"),
    ("Số tháng forecast", 24, "2 năm: đủ thấy ramp + scenarios"),
    ("Tháng bắt đầu có doanh thu", 6, "5 tháng build MVP, tháng 6 launch pilot"),
    ("Vốn đầu tư build (lương dev+PM+design×5 tháng)", 480_000_000, "3 dev × 30M + PM 25M + design 25M × 5 tháng"),
    ("Vốn setup hạ tầng (cloud, OCR, đăng ký)", 30_000_000, "Setup Claude API + GCV OCR + domain"),
    ("Vốn compliance & pháp lý", 20_000_000, "Tư vấn dữ liệu học sinh, hợp đồng pilot"),
    ("Vốn marketing seed (pilot 50 teacher)", 50_000_000, "FB ads + outreach hội nhóm GV Văn"),
]
A_first = r
for label, val, note in macro_rows:
    ws1.cell(row=r, column=1, value=label).alignment = LEFT
    c = ws1.cell(row=r, column=2, value=val)
    c.fill = YELLOW
    c.border = BORDER
    c.alignment = RIGHT
    if isinstance(val, float) and val < 1:
        c.number_format = PCT
    elif label.startswith("Số tháng") or label.startswith("Tháng"):
        c.number_format = NUM
    else:
        c.number_format = VND
    ws1.cell(row=r, column=5, value=note).alignment = LEFT
    r += 1

# Total CapEx (sum of last 4 rows)
ws1.cell(row=r, column=1, value="→ TỔNG VỐN ĐẦU TƯ BAN ĐẦU (CapEx)").font = BOLD
total_capex_cell = f"B{r}"
ws1.cell(row=r, column=2, value=f"=SUM(B{A_first+4}:B{A_first+7})")
ws1.cell(row=r, column=2).number_format = VND
ws1.cell(row=r, column=2).fill = GREEN
ws1.cell(row=r, column=2).font = BOLD
ws1.cell(row=r, column=2).border = BORDER
r += 2

# Save key cell refs (A_first = 9 so cash=B9, wacc=B10, horizon=B11, revstart=B12)
CASH_ON_HAND = f"B{A_first}"
WACC = f"B{A_first+1}"
HORIZON = f"B{A_first+2}"
REV_START_MONTH = f"B{A_first+3}"
TOTAL_CAPEX = total_capex_cell  # captured

# === Section: 3 Scenarios — Pricing & Revenue ===
section(ws1, r, "B. 3 SCENARIOS — PRICING, COST/USER, CAC, CHURN")
r += 1
header_row(ws1, r, ["Biến số", "Optimistic", "Base", "Pessimistic", "Ghi chú / Logic PM"])
r += 1
scn_first = r

# Each tuple: (label, opt, base, pes, fmt, note)
scn_rows = [
    ("ARPU — Doanh thu / user / tháng (VND)",   500_000, 400_000, 250_000, VND,
     "WTP-DERIVED (không cost-plus): Base 400K = sweet spot 'complain but pay' với personal pay GV; capture ~27% time-saved value (1.5M/tháng). Opt 500K = school-paid + premium tier. Pes 250K = price pressure free competitor."),
    ("COGS — Chi phí / user / tháng (VND)",     110_000, 130_000, 160_000, VND,
     "API Claude + GCV OCR + hosting + retraining + HITL + compliance amortized."),
    ("CAC — Chi phí có 1 khách (VND)",          500_000, 800_000, 1_500_000, VND,
     "Mix organic (FB hội GV Văn) + B2B sales ở trường. Pes = ads kém hiệu quả."),
    ("Churn rate / tháng",                      0.025,  0.04,    0.08,    PCT,
     "AI benchmark 5%. B2B GV theo năm học → có lock-in. Pes = GV thử rồi bỏ."),
    ("New customers — tháng đầu launch",        60,     40,      18,      NUM,
     "Pilot tháng 6. Opt = viral hội GV; Base = outreach + pilot có sẵn; Pes = thị trường lạnh."),
    ("Tăng trưởng new customers / tháng",       0.18,   0.14,    0.05,    PCT,
     "Hội nhóm GV Văn lan toả (Opt). Base = ramp organic ổn định. Pes = bão hoà sớm."),
    ("OpEx vận hành / tháng — sau launch (VND)",125_000_000, 135_000_000, 145_000_000, VND,
     "3 dev + PM + design part-time + tools + office. Pes = không cắt được."),
]

for label, opt, base, pes, fmt, note in scn_rows:
    ws1.cell(row=r, column=1, value=label).alignment = LEFT
    for i, val in enumerate([opt, base, pes]):
        c = ws1.cell(row=r, column=2+i, value=val)
        c.fill = YELLOW
        c.border = BORDER
        c.alignment = RIGHT
        c.number_format = fmt
    ws1.cell(row=r, column=5, value=note).alignment = LEFT
    r += 1

# Named refs (B = Optimistic, C = Base, D = Pessimistic)
ARPU_ROW = scn_first
COGS_ROW = scn_first + 1
CAC_ROW = scn_first + 2
CHURN_ROW = scn_first + 3
NEW0_ROW = scn_first + 4
GROWTH_ROW = scn_first + 5
OPEX_ROW = scn_first + 6

r += 1
section(ws1, r, "C. DECISION NOTE (1 dòng / 1 quyết định)")
r += 1
notes = [
    ("[PRICING METHOD] Vì sao ARPU Base = 400K (KHÔNG cost-plus)?",
     "Đi từ WTP, không từ cost. JTBD: GV tiết kiệm 15h/đợt × 70-100K/giờ lương = 1.05-1.5M VND value/tháng. Sweet spot 'phàn nàn nhưng vẫn ký' = capture 27% value. Anchor: Notion AI 250K, Canva Pro 320K, side tutoring 200-500K/giờ."),
    ("Vì sao Hybrid pricing (Base 100 bài + overage)?",
     "Slide warn 'Buffet $200K': power user (200+ bài/đợt) đốt API > giá bán. Hybrid bảo vệ margin trước power user."),
    ("Vì sao COGS Base = 130K (32% revenue, GM 68%)?",
     "Tính ĐỦ hidden costs: API 35K + OCR 4K + hosting 11K + retraining 25K + HITL 30K + compliance 10K + buffer 15K. AI COGS benchmark 40-60% → ta tốt hơn nhờ pricing đúng (WTP), KHÔNG nhờ cắt cost ảo."),
    ("Vì sao CAC Base = 800K, Pes = 1.5M?",
     "Mix organic FB hội GV Văn (Lab16 access path) + B2B school. Pes: Google ra free tool tiếng Việt → ads CPC tăng 2x."),
    ("Vì sao Churn Base = 4% (thấp hơn AI benchmark 5%)?",
     "GV lock vào năm học; Lab17 PMF signal: 40% quay lại đợt sau. B2B teacher tool có seasonal lock-in."),
    ("Pricing complaint signal — khi nào cần điều chỉnh?",
     "Nếu pilot 50 GV: <50% phàn nàn giá → tăng 50K mỗi quý đến khi 30% phàn nàn vẫn ký. Nếu >70% bỏ vì giá → giảm 50K. KHÔNG ai phàn nàn = đang để tiền trên bàn."),
    ("Vì sao Pessimistic ARPU 250K + Churn 8%?",
     "Stress-test theo Top 3 biến nguy hiểm slide: ARPU pressure 38%, churn 2x. Pes là kịch bản cứu mạng → runway > 12 tháng để kịp pivot."),
]
for q, a in notes:
    ws1.cell(row=r, column=1, value="• " + q).alignment = LEFT
    ws1.cell(row=r, column=1).font = BOLD
    ws1.cell(row=r, column=2, value=a)
    ws1.merge_cells(start_row=r, start_column=2, end_row=r, end_column=5)
    ws1.cell(row=r, column=2).alignment = LEFT
    r += 1

# -----------------------------------------------------------------------------
# TAB 2 — UNIT ECONOMICS
# -----------------------------------------------------------------------------
ws2 = wb.create_sheet("2. Unit Economics")
ws2.column_dimensions['A'].width = 42
for col in ['B', 'C', 'D']:
    ws2.column_dimensions[col].width = 18
ws2.column_dimensions['E'].width = 45

ws2.cell(row=1, column=1, value="UNIT ECONOMICS — Có lãi trên từng khách không?").font = Font(bold=True, size=14)
ws2.cell(row=2, column=1, value="Tất cả công thức tham chiếu sang Tab 1. Assumptions").font = Font(italic=True)

r = 4
header_row(ws2, r, ["Chỉ số", "Optimistic", "Base", "Pessimistic", "Diễn giải / Benchmark"])
r += 1

# Helper: scenario column letter on tab1 (B=Opt, C=Base, D=Pes)
T1 = "'1. Assumptions'!"

ue_rows = [
    ("ARPU / user / tháng (VND)",
     [f"={T1}{c}{ARPU_ROW}" for c in 'BCD'],
     VND, "Average Revenue Per User"),
    ("COGS / user / tháng (VND)",
     [f"={T1}{c}{COGS_ROW}" for c in 'BCD'],
     VND, "Cost of Goods Sold per user"),
    ("Gross Margin / user / tháng (VND)",
     [f"={T1}{c}{ARPU_ROW}-{T1}{c}{COGS_ROW}" for c in 'BCD'],
     VND, "Lãi gộp tuyệt đối"),
    ("Gross Margin %",
     [f"=({T1}{c}{ARPU_ROW}-{T1}{c}{COGS_ROW})/{T1}{c}{ARPU_ROW}" for c in 'BCD'],
     PCT, "AI benchmark 40-60% (slide). SaaS 80-90%."),
    ("Churn / tháng",
     [f"={T1}{c}{CHURN_ROW}" for c in 'BCD'],
     PCT, "AI benchmark 5%/tháng"),
    ("Tuổi thọ khách (tháng) = 1/Churn",
     [f"=1/{T1}{c}{CHURN_ROW}" for c in 'BCD'],
     RATIO, "Số tháng trung bình ở lại"),
    ("LTV (VND) = GM/tháng × tuổi thọ",
     [f"=({T1}{c}{ARPU_ROW}-{T1}{c}{COGS_ROW})/{T1}{c}{CHURN_ROW}" for c in 'BCD'],
     VND, "LTV phải dùng Gross Margin, KHÔNG dùng Revenue thô"),
    ("CAC (VND)",
     [f"={T1}{c}{CAC_ROW}" for c in 'BCD'],
     VND, "Customer Acquisition Cost"),
    ("LTV / CAC ratio",
     [f"=(({T1}{c}{ARPU_ROW}-{T1}{c}{COGS_ROW})/{T1}{c}{CHURN_ROW})/{T1}{c}{CAC_ROW}" for c in 'BCD'],
     RATIO, "VC gold standard > 3.0 (Public SaaS median 4.2)"),
    ("CAC Payback (tháng)",
     [f"={T1}{c}{CAC_ROW}/({T1}{c}{ARPU_ROW}-{T1}{c}{COGS_ROW})" for c in 'BCD'],
     RATIO, "Tốt < 12 tháng cho early-stage AI"),
]

verdict_rows = {}  # remember LTV/CAC and Payback row positions
for i, (label, formulas, fmt, note) in enumerate(ue_rows):
    ws2.cell(row=r, column=1, value=label).alignment = LEFT
    for ci, f in enumerate(formulas):
        c = ws2.cell(row=r, column=2+ci, value=f)
        c.fill = GREEN
        c.border = BORDER
        c.number_format = fmt
        c.alignment = RIGHT
    ws2.cell(row=r, column=5, value=note).alignment = LEFT
    if "LTV / CAC" in label:
        verdict_rows['ltv_cac'] = r
    if "CAC Payback" in label:
        verdict_rows['payback'] = r
    r += 1

# Verdict
r += 1
ws2.cell(row=r, column=1, value="VERDICT (Base scenario):").font = BOLD
r += 1
ws2.cell(row=r, column=1, value="LTV/CAC > 3.0 ?")
ws2.cell(row=r, column=2, value=f"=IF(C{verdict_rows['ltv_cac']}>3,\"✓ ĐẠT\",\"✗ FAIL\")")
ws2.cell(row=r, column=2).font = BOLD
r += 1
ws2.cell(row=r, column=1, value="CAC Payback < 12 tháng ?")
ws2.cell(row=r, column=2, value=f"=IF(C{verdict_rows['payback']}<12,\"✓ ĐẠT\",\"✗ FAIL\")")
ws2.cell(row=r, column=2).font = BOLD

# Conditional formatting on LTV/CAC base column
ws2.conditional_formatting.add(
    f"C{verdict_rows['ltv_cac']}",
    CellIsRule(operator='greaterThan', formula=['3'], fill=GREEN),
)
ws2.conditional_formatting.add(
    f"C{verdict_rows['ltv_cac']}",
    CellIsRule(operator='lessThan', formula=['3'], fill=RED_FILL),
)
ws2.conditional_formatting.add(
    f"C{verdict_rows['payback']}",
    CellIsRule(operator='lessThan', formula=['12'], fill=GREEN),
)
ws2.conditional_formatting.add(
    f"C{verdict_rows['payback']}",
    CellIsRule(operator='greaterThan', formula=['12'], fill=RED_FILL),
)

# -----------------------------------------------------------------------------
# TAB 3 — P&L & ROI (24-month forecast for each scenario)
# -----------------------------------------------------------------------------
ws3 = wb.create_sheet("3. P&L & ROI")
ws3.column_dimensions['A'].width = 30
for i in range(2, 28):
    ws3.column_dimensions[get_column_letter(i)].width = 14

ws3.cell(row=1, column=1, value="P&L & ROI — 24 tháng forecast / 3 scenarios").font = Font(bold=True, size=14)
ws3.cell(row=2, column=1, value="Tham chiếu Tab 1.Assumptions; Tab này tự tính cohort + cumulative cash").font = Font(italic=True)

# Build a block per scenario
scenarios = [("Optimistic", 'B'), ("Base", 'C'), ("Pessimistic", 'D')]

# Layout helper
def write_scenario_block(ws, start_row, scenario_name, col_letter):
    """Write a 24-month P&L block. col_letter = scenario column on Tab1 (B/C/D)."""
    r = start_row
    # Section header
    ws.cell(row=r, column=1, value=f"=== SCENARIO: {scenario_name} ===").font = BOLD_WHITE
    for c in range(1, 27):
        ws.cell(row=r, column=c).fill = HEADER
    r += 1
    # Month header
    ws.cell(row=r, column=1, value="Tháng").font = BOLD
    for m in range(1, 25):
        c = ws.cell(row=r, column=1+m, value=m)
        c.font = BOLD
        c.fill = BLUE
        c.alignment = CENTER
        c.border = BORDER
    r += 1

    # Rows: New customers, Churned, Active customers, Revenue, COGS, Gross Profit, OpEx, Net cash, Cumulative cash
    new_row = r
    churn_row = r + 1
    active_row = r + 2
    rev_row = r + 3
    cogs_row = r + 4
    gp_row = r + 5
    opex_row = r + 6
    net_row = r + 7
    cum_row = r + 8

    labels = [
        "New customers",
        "Churned customers",
        "Active customers (EOM)",
        "Revenue (VND)",
        "COGS (VND)",
        "Gross Profit (VND)",
        "OpEx (VND)",
        "Net Cashflow (VND)",
        "Cumulative Cash (VND)",
    ]
    for i, lab in enumerate(labels):
        ws.cell(row=r+i, column=1, value=lab).font = BOLD
        ws.cell(row=r+i, column=1).alignment = LEFT

    # For each month
    for m in range(1, 25):
        col = 1 + m  # column index in worksheet
        col_lt = get_column_letter(col)
        prev_lt = get_column_letter(col - 1) if m > 1 else None

        # New customers: 0 before launch month, then ramp
        # IF(m < REV_START, 0, IF(m == REV_START, NEW0, prev_new * (1+growth)))
        if m == 1:
            new_f = (
                f"=IF({m}<{T1}{REV_START_MONTH},0,"
                f"IF({m}={T1}{REV_START_MONTH},{T1}{col_letter}{NEW0_ROW},0))"
            )
        else:
            new_f = (
                f"=IF({m}<{T1}{REV_START_MONTH},0,"
                f"IF({m}={T1}{REV_START_MONTH},{T1}{col_letter}{NEW0_ROW},"
                f"{prev_lt}{new_row}*(1+{T1}{col_letter}{GROWTH_ROW})))"
            )
        ws.cell(row=new_row, column=col, value=new_f).number_format = NUM

        # Churned customers (this month): prev_active * churn (rounded handled by Excel display)
        if m == 1:
            ws.cell(row=churn_row, column=col, value=0).number_format = NUM
        else:
            ws.cell(row=churn_row, column=col,
                    value=f"={prev_lt}{active_row}*{T1}{col_letter}{CHURN_ROW}"
                    ).number_format = NUM

        # Active = prev_active + new - churned
        if m == 1:
            ws.cell(row=active_row, column=col,
                    value=f"={col_lt}{new_row}-{col_lt}{churn_row}").number_format = NUM
        else:
            ws.cell(row=active_row, column=col,
                    value=f"={prev_lt}{active_row}+{col_lt}{new_row}-{col_lt}{churn_row}"
                    ).number_format = NUM

        # Revenue = active * ARPU
        ws.cell(row=rev_row, column=col,
                value=f"={col_lt}{active_row}*{T1}{col_letter}{ARPU_ROW}").number_format = VND

        # COGS = active * cogs/user + new * CAC (S&M lumped here for simplicity? slide separates — keep S&M in COGS to be conservative)
        # Better: COGS = active * cogs_per_user; CAC goes to OpEx as S&M
        ws.cell(row=cogs_row, column=col,
                value=f"={col_lt}{active_row}*{T1}{col_letter}{COGS_ROW}").number_format = VND

        # Gross Profit
        ws.cell(row=gp_row, column=col,
                value=f"={col_lt}{rev_row}-{col_lt}{cogs_row}").number_format = VND

        # OpEx during build phase = 0 (CapEx đã bao gồm lương dev + setup)
        # Sau launch: OpEx vận hành + S&M (CAC × new)
        opex_f = (
            f"=IF({m}<{T1}{REV_START_MONTH},0,"
            f"{T1}{col_letter}{OPEX_ROW}+{col_lt}{new_row}*{T1}{col_letter}{CAC_ROW})"
        )
        ws.cell(row=opex_row, column=col, value=opex_f).number_format = VND

        # Net cashflow = GP - OpEx; but in build phase no GP, only OpEx burn
        net_f = f"={col_lt}{gp_row}-{col_lt}{opex_row}"
        ws.cell(row=net_row, column=col, value=net_f).number_format = VND

        # Cumulative Cash: month 1 starts with (cash_on_hand - capex + net1)
        if m == 1:
            cum_f = f"={T1}{CASH_ON_HAND}-{T1}{TOTAL_CAPEX}+{col_lt}{net_row}"
        else:
            cum_f = f"={prev_lt}{cum_row}+{col_lt}{net_row}"
        ws.cell(row=cum_row, column=col, value=cum_f).number_format = VND

    return new_row, active_row, rev_row, gp_row, net_row, cum_row

# Write 3 scenario blocks stacked
roi_summary = []
current_row = 4
for name, col_letter in scenarios:
    rows = write_scenario_block(ws3, current_row, name, col_letter)
    roi_summary.append((name, col_letter, current_row, rows))
    current_row += 12  # block size

# === ROI Summary section ===
r = current_row + 1
ws3.cell(row=r, column=1, value="ROI SUMMARY").font = Font(bold=True, size=13)
for c in range(1, 6):
    ws3.cell(row=r, column=c).fill = HEADER
    ws3.cell(row=r, column=c).font = BOLD_WHITE
r += 1
header_row(ws3, r, ["Chỉ số", "Optimistic", "Base", "Pessimistic", "Ghi chú"])
r += 1

# Compute helper rows
# We need NPV, IRR, Project Payback, Min Cumulative Cash, Runway months for each scenario
# Cashflow series: month 0 = -CapEx (also include cash on hand? Standard NPV uses project CF only; we use net_row series with month 0 = -CapEx)
# We'll build NPV as: -CapEx + NPV(monthly_rate, net1..net24)

# monthly rate = (1+WACC)^(1/12)-1
ws3.cell(row=r, column=1, value="Monthly discount rate")
ws3.cell(row=r, column=2, value=f"=(1+{T1}{WACC})^(1/12)-1").number_format = PCT
mr_cell = f"B{r}"
r += 1

# Build summary metrics
def block_refs(idx):
    """Return absolute Excel range for net cashflow row of scenario idx (0,1,2)."""
    name, col_letter, block_start, (new_row, active_row, rev_row, gp_row, net_row, cum_row) = roi_summary[idx]
    net_range = f"B{net_row}:Y{net_row}"  # B..Y are months 1..24 (col index 2..25)
    cum_range = f"B{cum_row}:Y{cum_row}"
    return net_row, cum_row, net_range, cum_range

# NPV row
ws3.cell(row=r, column=1, value="NPV (VND)")
for i, (name, col_letter, _bs, rows) in enumerate(roi_summary):
    net_row = rows[4]
    net_range = f"B{net_row}:Y{net_row}"
    # NPV = -CapEx + NPV(rate, future_cashflows). CapEx happens at month 0.
    f = f"=-{T1}{TOTAL_CAPEX}+NPV({mr_cell},{net_range})"
    c = ws3.cell(row=r, column=2+i, value=f)
    c.number_format = VND
    c.fill = GREEN
ws3.cell(row=r, column=5, value="NPV > 0 ⇒ dự án đáng làm")
NPV_ROW = r
r += 1

# IRR row (annualized)
ws3.cell(row=r, column=1, value="IRR (annualized)")
for i, (name, col_letter, _bs, rows) in enumerate(roi_summary):
    net_row = rows[4]
    # Build cashflow series with month 0 = -CapEx, months 1..24 = net cashflow
    # IRR returns monthly rate; annualize: (1+m)^12 - 1
    f = (f'=IFERROR((1+IRR(CHOOSE({{1;2;3;4;5;6;7;8;9;10;11;12;13;14;15;16;17;18;19;20;21;22;23;24;25}},'
         f'-{T1}{TOTAL_CAPEX},')
    # Add 24 cell refs
    refs = ",".join([f"{get_column_letter(1+m)}{net_row}" for m in range(1, 25)])
    f += refs + ")))^12-1,\"N/A\")"
    c = ws3.cell(row=r, column=2+i, value=f)
    c.number_format = PCT
    c.fill = GREEN
ws3.cell(row=r, column=5, value="IRR > WACC (20%) ⇒ đáng làm")
r += 1

# Project Payback (first month cumulative cash >= initial investment recovered)
# Simplified: month where cumulative_cash >= cash_on_hand (we recovered the CapEx burn)
ws3.cell(row=r, column=1, value="Project Payback (tháng, từ M1)")
for i, (name, col_letter, _bs, rows) in enumerate(roi_summary):
    cum_row = rows[5]
    cum_range = f"B{cum_row}:Y{cum_row}"
    # MATCH first month where cumulative >= initial cash on hand (means CapEx fully recovered)
    f = f'=IFERROR(MATCH(TRUE,INDEX({cum_range}>={T1}{CASH_ON_HAND},0),0),"> 24")'
    c = ws3.cell(row=r, column=2+i, value=f)
    c.number_format = NUM
    c.fill = GREEN
ws3.cell(row=r, column=5, value="Benchmark dự án tech: < 24 tháng")
r += 1

# Min cumulative cash
ws3.cell(row=r, column=1, value="Min Cumulative Cash (VND)")
for i, (name, col_letter, _bs, rows) in enumerate(roi_summary):
    cum_row = rows[5]
    cum_range = f"B{cum_row}:Y{cum_row}"
    f = f"=MIN({cum_range})"
    c = ws3.cell(row=r, column=2+i, value=f)
    c.number_format = VND
    c.fill = GREEN
ws3.cell(row=r, column=5, value="Đáy tiền mặt — nếu < 0 thì cần thêm vốn")
r += 1

# Runway: months until cumulative cash <= 0; if never, > 24
ws3.cell(row=r, column=1, value="Runway (tháng đến khi cạn tiền)")
for i, (name, col_letter, _bs, rows) in enumerate(roi_summary):
    cum_row = rows[5]
    cum_range = f"B{cum_row}:Y{cum_row}"
    # First month cum_cash <= 0; if never returns >24
    f = f'=IFERROR(MATCH(TRUE,INDEX({cum_range}<=0,0),0)-1,"> 24")'
    c = ws3.cell(row=r, column=2+i, value=f)
    c.number_format = NUM
    c.fill = GREEN
ws3.cell(row=r, column=5, value="Pessimistic phải > 12 tháng (yêu cầu lab)")
RUNWAY_ROW = r
r += 1

# Active customers at month 24
ws3.cell(row=r, column=1, value="Khách hàng @ tháng 24")
for i, (name, col_letter, _bs, rows) in enumerate(roi_summary):
    active_row = rows[1]
    f = f"=Y{active_row}"
    c = ws3.cell(row=r, column=2+i, value=f)
    c.number_format = NUM
    c.fill = GREEN
ws3.cell(row=r, column=5, value="So với SOM 1,000-2,500 (Lab16)")
r += 1

# Revenue M24
ws3.cell(row=r, column=1, value="Revenue tháng 24 (VND)")
for i, (name, col_letter, _bs, rows) in enumerate(roi_summary):
    rev_row = rows[2]
    f = f"=Y{rev_row}"
    c = ws3.cell(row=r, column=2+i, value=f)
    c.number_format = VND
    c.fill = GREEN
ws3.cell(row=r, column=5, value="Run-rate hàng tháng cuối forecast")
r += 2

# === Verdict ===
ws3.cell(row=r, column=1, value="VERDICT (yêu cầu Lab18)").font = Font(bold=True, size=12)
r += 1
ws3.cell(row=r, column=1, value="Pessimistic Runway > 12 tháng ?")
ws3.cell(row=r, column=2, value=f'=IF(IFERROR(D{RUNWAY_ROW},25)>12,"✓ ĐẠT","✗ FAIL — cần cắt scope/giảm OpEx")')
ws3.cell(row=r, column=2).font = BOLD
r += 1
ws3.cell(row=r, column=1, value="Base NPV > 0 ?")
ws3.cell(row=r, column=2, value=f'=IF(C{NPV_ROW}>0,"✓ ĐẠT","✗ FAIL")')
ws3.cell(row=r, column=2).font = BOLD

# Save
out = "/Users/haivan/Documents/AIInActions/assignments/2A202600386_NgoHaiVan_Lab18/NgoHaiVan_Day18.xlsx"
wb.save(out)
print(f"Saved: {out}")
