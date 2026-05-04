# Decision Note — Day 18 Financial Model (v3 — Mass-Market Tuned)
**Ngô Hải Văn — 2A202600386**
**Sản phẩm:** AI Agent chấm bài tự luận Ngữ Văn THPT (Lab16-17)
**Template:** `Day18-AI-Product-Finance-Model.xlsx` (official, fill yellow cells)

---

## Decision Note (Tab 1 §8)

> ARPU 200K (Base) ĐI TỪ WTP của GV phổ thông VN — capture 17% time-value (15h × 70-100K/giờ = 1.05-1.5M), ngưỡng giá MASS-MARKET ACCESSIBLE cho personal pay (anchor: Notion AI 250K, Canva Pro 320K).
> Churn 10% = realistic VN baseline (slide benchmark < 5% là target mature, không phải early-stage VN).
> Adoption Base 0.65% × 40K TAM = 260 GV/tháng → active@24 = 2,393 (≈ Lab16 SOM 2,500); Optimistic mở TAM = TOÀN BỘ giáo viên VN (1.3M: K12 + đại học + sau đại học) với 0.02% adoption = 260/mo.
> Lean MVP 300M init + cash 2B vừa đủ Pes Runway 16 tháng. COGS 75K (Haiku-tier API + retraining nhẹ) verify SAU → GM 62%, đạt AI benchmark 40-60%.

---

## Bức tranh sau sửa — All Lab18 requirements PASS

### Tab 1 — Inputs (3 scenarios)

| Khoản mục | Optimistic | **Base** | Pessimistic | Đơn vị |
|---|---:|---:|---:|---|
| **ARPU** | 300,000 | **200,000** | 120,000 | VND/mo |
| Adoption rate | 0.02% | 0.65% | 0.08% | %/mo |
| **TAM** | **1,300,000** ⭐ | 40,000 | 40,000 | GV |
| API cost | 18,000 | 22,000 | 30,000 | VND |
| Hidden costs | 25,000 | 35,000 | 60,000 | VND |
| Infrastructure | 12,000 | 18,000 | 25,000 | VND |
| **→ Total COGS** | 55,000 | **75,000** | 115,000 | VND |
| **Churn** | 5% | **10%** ⭐ | 18% | %/mo |
| **CAC** | 200,000 | **300,000** | 600,000 | VND |
| Salaries | 60M | 70M | 60M | VND/mo |
| Office | 10M | 15M | 15M | VND/mo |
| Marketing budget | 10M | 15M | 10M | VND/mo |
| **Init Investment** | **300M** ⬇ | 300M | 300M | VND |
| **Initial Cash** | **2,000M** ⬇ | 2,000M | 2,000M | VND |
| WACC | 20% | 20% | 20% | /year |

⭐ = thay đổi theo feedback | ⬇ = giảm theo feedback

### Tab 2 — Unit Economics

| Metric | Optimistic | **Base** | Pessimistic | Benchmark |
|---|---:|---:|---:|---|
| Gross Margin % | 81.7% | **62.5%** | 4.2% | AI 40-60% |
| LTV | 4.9M | **1.25M** | 28K | — |
| CAC | 200K | 300K | 600K | — |
| **LTV/CAC** | 24.50 | **4.17** | 0.05 | > 3 (VC gold) |
| **CAC Payback (mo)** | 0.82 | **2.40** | 120.00 | < 12 |
| **Verdict** | ✓ HEALTHY | **✓ HEALTHY** | ✗ UNHEALTHY | — |

### Tab 3 — P&L & ROI (24 tháng)

| Metric | Optimistic | **Base** | Pessimistic |
|---|---:|---:|---:|
| Active @ M24 | 3,682 | **2,393** | 176 |
| Revenue @ M24 | 1,104M | **478M** | 21M |
| Cum Cash @ M24 | +11,970M | **+2,536M** | -783M |
| **NPV (mil VND)** | +7,841 | **+246** | -2,397 |
| **IRR (annual)** | 3,860% | **48%** | N/A |
| Project Payback | M6 | **M20** | > 24 |
| **Runway** | >= 24 | **>= 24** | **16 mo** ✓ |

### Lab18 Final Checklist

| Item | Result | Status |
|---|---|---|
| Tab 1 đầy đủ 3 cột | ✓ | ✓ |
| Base LTV/CAC > 3 | 4.17 | ✓ |
| Base CAC Payback < 12 | 2.40 mo | ✓ |
| Base NPV > 0 | +246M VND | ✓ |
| Base IRR > WACC 20% | 48% | ✓ |
| Pessimistic Runway >= 12 mo | **16 mo** | ✓ |
| Decision Note rõ ràng | WTP-derived | ✓ |
| **Final Verdict (Base)** | **✓ GO** | ✓ |

---

## Logic PM bảo vệ con số (sau khi tune)

1. **ARPU 200K Base — mass-market accessible.** WTP analysis: time-value 1.5M/tháng → capture 17% = 200K, ngưỡng "ouch but pay" cho GV personal pay ở VN. Anchor Notion AI 250K + Canva Pro 320K (cùng tier consumer SaaS).

2. **TAM Optimistic 1.3M = TOÀN BỘ giáo viên VN.** K12 ~1.2M + Đại học ~80K + sau ĐH/giáo dục khác ~50K. Optimistic case mở rộng từ Văn → các môn tự luận khác (Sử, Địa, GDCD) + đại học (chấm tiểu luận) → realistic upside khi product-market fit lan rộng.

3. **Churn 10% Base — VN baseline.** Slide benchmark AI < 5% là target cho mature global SaaS. VN early-stage mass market thực tế cao hơn: GV thử rồi quay về workflow cũ chiếm tỉ lệ lớn. 10% là **honest assumption**, không cố làm đẹp.

4. **CAC 300K Base — giảm cùng ARPU.** Khi ARPU mass-market thì CAC cũng phải scale theo (giữ LTV/CAC > 3). Mostly organic FB hội GV + content marketing (Lab16 access path).

5. **Init Investment 300M (giảm từ 500M).** Lean MVP: 2 dev × 3 tháng × 30M + setup + compliance + initial pilot = ~290M. Build nhỏ trước, scale team sau khi có traction.

6. **Cash 2B (giảm từ 3B).** Vừa đủ Pes Runway 16 tháng (yêu cầu ≥ 12), Base reach break-even M9 → cumulative dương từ M12, không thừa quá nhiều.

---

## Pricing complaint signal (giữ nguyên)

- Pilot 50 GV: < 30% phàn nàn → tăng 30K/quý đến khi 30-40% phàn nàn vẫn ký
- 30-50% phàn nàn vẫn ký → giữ giá (sweet spot)
- > 70% bỏ vì giá → giảm hoặc thêm tier rẻ hơn
- Không ai phàn nàn = đang để tiền trên bàn

---

## Hành động nếu rơi vào Pessimistic case

- **M6:** Adoption < 50% Base → cắt 1 dev (-30M lương), giảm marketing 5M
- **M12:** Churn > 12% → focus B2B trường tư (tier riêng 500K-1M/tháng)
- **M14 (gần cạn tiền):** Mở Round Seed (VN AI startup typically raise $200K-500K seed) với traction proof
- **Không bao giờ:** cắt HITL QA hay compliance — giữ niềm tin GV (Lab17 Riskiest Assumption)

---

## Files nộp

- `NgoHaiVan_Day18.xlsx` — template chính thức đã fill
- `decision-note.md` — file này
- `fill-official-template.py` — script reproducible
- `build-financial-model.py` — model self-built v1 (tham khảo)
