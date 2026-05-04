# Decision Note — Day 18 Financial Model
**Ngô Hải Văn — 2A202600386**
**Sản phẩm:** AI Agent chấm bài tự luận Ngữ Văn THPT (kế thừa Lab16 + Lab17)
**Template dùng:** `Day18-AI-Product-Finance-Model.xlsx` (template chính thức của bài, fill yellow cells)

---

## Decision Note (theo Tab 1 §8, 3 câu)

> ARPU 400K (Base) **đi từ WTP của giáo viên Văn**, KHÔNG cost-plus: capture ~27% time-saved value (15h × 70-100K/giờ lương = 1.05-1.5M VND/tháng), neo theo Notion AI 250K + Canva Pro 320K + side tutoring 200-500K/giờ — đặt ở mức "phàn nàn nhưng vẫn ký" (signal điều chỉnh giá).
> CAC 800K = mix organic FB hội GV Văn (Lab16 access path ~500K) + B2B trường tư (~1.5M); Pes 1.5M giả định Google ra free tool tiếng Việt → ads CPC × 2.
> COGS 125K (API+Hidden+Infra) verify SAU CÙNG → Gross Margin **68.8%** vượt AI benchmark 40-60% nhờ pricing đúng giá trị, không nhờ cắt cost ảo.

---

## Kết quả các checkpoint Lab18

### Checkpoint 1 — Tab 1 hoàn thành (3 cột)

| Section | Optimistic | Base | Pessimistic |
|---|---|---|---|
| **§1 Pricing** ARPU | 500K | 400K | 250K |
| Adoption rate | 0.5%/mo | 0.3%/mo | 0.05%/mo |
| TAM | 40,000 | 40,000 | 40,000 |
| **§2 COGS** API | 30K | 35K | 50K |
| Hidden costs | 40K | 60K | 100K |
| Infrastructure | 25K | 30K | 40K |
| → **Total COGS** | 95K | **125K** | 190K |
| **§3 Behavior** Churn | 2.5%/mo | 4%/mo | 8%/mo |
| **§4 CAC** | 500K | **800K** | 1.5M |
| **§5 Fixed/mo** Salary | 80M | 100M | 80M⚠ |
| Office | 15M | 20M | 20M |
| Marketing budget | 20M | 30M | 25M⚠ |
| **§6** Initial Inv | 500M | 500M | 500M |
| Initial Cash | 3,000M | 3,000M | 3,000M |
| **§7** WACC | 20% | 20% | 20% |

⚠ **Pes salary và marketing budget thấp hơn Base — chủ đích.** Theo slide "GOOD: Stress-test từ đầu", Pessimistic case ASSUMES founder đã chủ động cắt 1 dev (lương -20M) và cắt marketing budget xuống minimum để kéo dài runway. Đây là plan B từ tháng 1, không phải kịch bản "tăng burn khi khó khăn".

✓ Pes Churn 8% và CAC 1.5M đều cao hơn Base ≥ 1.5x (yêu cầu Checkpoint 1).
✓ Hidden costs Base 60K = 1.7× API cost 35K → đạt ngưỡng "≥ 30% API cost" của Checkpoint 1.

### Checkpoint 2 — Tab 2 Unit Economics ✓ HEALTHY (Base)

| Metric | Optimistic | Base | Pessimistic | Benchmark |
|---|---|---|---|---|
| Gross Margin | 81.0% | **68.8%** | 24.0% | AI 40-60% |
| Lifetime (mo) | 40 | **25** | 12.5 | — |
| LTV (VND) | 16.2M | **6.875M** | 750K | — |
| **LTV/CAC** | 32.40 | **8.59** | 0.50 | > 3 (VC gold) |
| **CAC Payback (mo)** | 1.23 | **2.91** | 25.00 | < 12 |
| Verdict | ✓ HEALTHY | **✓ HEALTHY** | ✗ UNHEALTHY | — |

### Checkpoint 3 — Tab 3 P&L & ROI

**Base scenario:** ✓ GO
- Active customers @ M24: ~1,874 (≈ Lab16 SOM 1,000-2,500)
- Revenue @ M24: ~750M VND/tháng (run-rate ~9B/năm)
- Cum cash @ M24: **+4,029M VND** (cash flow positive cumulative)
- **NPV: +485M VND** ✓ > 0
- **IRR: 50.3%** ✓ > WACC 20%
- Runway: **>= 24 tháng** ✓
- **Final Verdict: ✓ GO — NPV+ và IRR > WACC**

**Pessimistic scenario:**
- Active customers @ M24: ~216
- Cum cash @ M24: -1,009M (đã âm — cần raise hoặc cắt thêm)
- Runway: **16 tháng** ✓ (yêu cầu ≥ 12)
- Verdict: NO-GO (intentional stress test → biết khi nào cần raise/pivot)

---

## Methodology — Pricing đi từ WTP, KHÔNG cost-plus

### Bước 1 — Phân tích WTP (giá trị từ phía khách)

| Anchor | Giá trị | Diễn giải |
|---|---|---|
| Time saved per cycle (15h) × hourly lương GV (70-100K) | 1.05-1.5M VND/tháng | Lab16 evidence |
| Side tutoring alternative | 200-500K/giờ | 15h tự do = 3-7.5M opportunity cost |
| Reference SaaS giáo dục | 250-320K/tháng | Notion AI 250K, Canva Pro 320K |
| Coffee budget tham chiếu | 600K-1M | 30K × 20 ngày |

### Bước 2 — Đặt giá ở "complain-but-pay" sweet spot
- Personal pay sweet spot: **400K/tháng** — capture 27% value, GV "đau ví" nhưng vẫn ký.
- School-paid premium: 500K — admin ít nhạy giá.
- Floor (price pressure Pes): 250K.

### Bước 3 — KIỂM TRA cost SAU (không cost-plus)
GM 68.8% Base > AI benchmark 40-60% → pricing đúng giá trị → margin tự nhiên tốt. Nếu Pes GM 24% xảy ra → tín hiệu phải pivot, không phải tăng giá.

---

## Pricing complaint signal — khi nào điều chỉnh

**Pilot 50 GV đợt 1:**
- < 30% phàn nàn về giá → **tăng 50K** mỗi quý đến khi 30-40% phàn nàn vẫn ký.
- 30-50% phàn nàn nhưng vẫn ký → **giữ giá** (sweet spot — đang lấy đúng).
- > 70% bỏ vì giá → **giảm 50K** hoặc thêm tier rẻ hơn.
- KHÔNG ai phàn nàn = đang để tiền trên bàn → tăng giá.

---

## Hành động nếu rơi vào Pessimistic case

Theo slide "GOOD: Stress-test từ đầu":
- **Tháng 6 review:** Adoption < 50% Base → cắt 1 dev (-20M lương), giảm marketing budget xuống 25M.
- **Tháng 12 review:** Churn vẫn > 6% → focus B2B trường (CAC cao nhưng GM 70%+ với school-paid model 500-800K).
- **Tháng 14 (gần cạn tiền):** Mở Round A pitch với traction Base 800-900 paying GV làm proof.
- **Không bao giờ:** cắt HITL QA hay compliance — 2 hidden cost giữ niềm tin GV (Riskiest Assumption Lab17).

---

## Files nộp

- `NgoHaiVan_Day18.xlsx` — **template chính thức đã fill**, 3 tabs Excel formulas tự tính
- `decision-note.md` — file này
- `fill-official-template.py` — script reproducible (kebab-case)
- `build-financial-model.py` — script tạo model self-built (lab v1, để tham khảo)
