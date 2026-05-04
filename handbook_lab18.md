# Day 18 Sổ tay học viên: AI Financial Modeling & ROI

**Bài toán sống còn**
> "A great AI product can still die from running out of money. Một sản phẩm AI tuyệt vời vẫn có thể chết vì hết tiền."

---

## 0. Cách dùng sổ tay này
Dùng trong lúc làm workshop – không phải để đọc hết một lượt. Mỗi lần bí, mở đúng phần cần:

| Khi bạn cần... | Mở phần... |
| :--- | :--- |
| Hiểu mạch logic tổng thể | §1 |
| Đọc nhanh một khái niệm | §2 |
| Cách điền file Excel template | §3 |
| Chạy AI critique mô hình tài chính | §4 (Prompts) |
| Biết output gì cần có ở mỗi checkpoint | §5 (Checkpoints) |
| Xem tiêu chí chấm điểm & cách submit | §6 (Rubric & Submission) |
| Đọc tham khảo sâu hơn | §7 (References) |

* **Quy ước ngôn ngữ:** Tiếng Việt ưu tiên. Các term, công thức, prompt giữ tiếng Anh để chuẩn ngành và không lệch nghĩa khi làm việc với AI.
* **File đi kèm:** `day18_financial_model.xlsx` - template Excel với 3 tabs đã build sẵn formulas.

---

## 1. Mạch logic Day 18

Day 18 trả lời 4 câu hỏi mà bất kỳ sếp, CFO, hay nhà đầu tư nào cũng sẽ hỏi bạn về sản phẩm AI:
1. Tốn tiền vào đâu? Thu tiền kiểu gì?
2. Có lãi trên từng khách không?
3. Tổng thể dự án có đáng làm không?
4. Nếu Pessimistic xảy ra, làm gì để sống?

**Tại sao Day 18 quan trọng?**
* 90% AI startups chết trước khi tìm thấy Product-Market Fit (Y Combinator).
* Lý do số 1: hết tiền – không phải công nghệ dở.
* Day 16-17 các bạn đã build được product tốt. Day 18 đảm bảo bạn sống đủ lâu để build sản phẩm đó.

**4 blocks và đầu ra**

| Block | Câu hỏi | Output |
| :--- | :--- | :--- |
| 1. Cost & Revenue | Tốn tiền vào đâu? Thu tiền kiểu gì? | Cost structure + Revenue model |
| 2. Unit Economics | Có lãi trên từng khách không? | LTV/CAC > 3 + CAC Payback < 12 tháng |
| 3. ROI & Scenarios | Dự án có đáng làm không? | NPV > 0 + IRR > WACC + Project Payback < 24 tháng |
| 4. Live Demo & Workshop | Stress test với Pessimistic | File Excel hoàn chỉnh + Decision Note |

---

## 2. Các khái niệm chính

### 2.1 Burn Rate & Runway - 2 con số sống còn
Đây là 2 con số trên trán mỗi founder check hàng tuần, không hàng tháng.

* **Burn Rate / Tốc độ đốt tiền:** Đây là tốc độ máu chảy ra khỏi cơ thể công ty.
    * Công thức: **Burn Rate = Tiền chi ra - Tiền thu vào (mỗi tháng)**
    * Ví dụ: Thu vào 10 triệu/tháng | Chi ra 30 triệu/tháng -> Burn Rate = 20 triệu/tháng.
* **Runway / Đường băng:** Bạn có đúng ngần này tháng để cất cánh (sinh lãi) hoặc raise vòng vốn tiếp theo.[cite: 2]
    * Công thức: **Runway = Số tiền đang có / Burn Rate**[cite: 2]
    * Ví dụ: Tiền mặt 200 triệu | Burn Rate 20 triệu/tháng -> Runway = 10 tháng.[cite: 2]

> *"Running out of money is how startups die." - Tim Brady, Y Combinator Partner*[cite: 2]

### 2.2 Cost Components - 5 cục chi phí của AI startup[cite: 2]

**3 cục dễ thấy**[cite: 2]
| Cục | Ví dụ | Đặc điểm |
| :--- | :--- | :--- |
| Cloud Infrastructure | AWS, GCP, Azure | Server, storage, network |[cite: 2]
| Foundation Model API | OpenAI, Anthropic, Gemini | Trả theo token (cục mới so với SaaS truyền thống) |[cite: 2]
| R&D & Salaries | Lương dev, PM, designer | Cục to nhất early-stage |[cite: 2]

**2 cục ít người kể**[cite: 2]
| Cục | Ví dụ | Đặc điểm |
| :--- | :--- | :--- |
| Sales & Marketing | Ads, sales team, content | Phình to nhanh khi cần scale |[cite: 2]
| AI Hidden Costs | Labeling, retraining, QA, compliance | Cục giết startup AI |[cite: 2]

**AI Hidden Costs chi tiết** (Quy tắc vàng: Không tính 4 thứ này vào COGS từ đầu, bạn sẽ lỗ nặng khi scale)[cite: 2]
| Hidden cost | Mô tả | Quy tắc tham khảo |
| :--- | :--- | :--- |
| Data Labeling | Thuê người đọc log, dạy lại AI khi nó "sủa" nhầm | 5-15% chi phí vận hành |[cite: 2]
| Model Retraining | Model "ngu" đi theo thời gian (drift), phải retrain định kỳ | ~20% chi phí build ban đầu mỗi năm |[cite: 2]
| Human-in-the-loop | Nhân sự kiểm tra output AI trước khi giao khách | Tùy product, có thể 10-30% COGS |[cite: 2]
| Compliance & Security | Kiểm định an toàn dữ liệu, ISO, SOC2, GDPR | One-time 100-500M cho B2B enterprise |[cite: 2]

### 2.3 AI vs SaaS - Cú sốc về biên lợi nhuận[cite: 2]
Hệ quả: Bạn không thể áp dụng playbook giá của SaaS lên AI mà không bị lỗ. Pricing và unit economics phải được thiết kế lại từ đầu.[cite: 2]

| Chỉ số | SaaS truyền thống | AI Product | Lý do |
| :--- | :--- | :--- | :--- |
| **COGS** | 10-20% revenue | 40-60% revenue | Server cost thấp, marginal cost ~0 (SaaS) vs API & compute đắt theo mỗi request (AI) |[cite: 2]
| **Gross Margin**| 80-90% | 40-60% | |[cite: 2]

### 2.4 Revenue Models - 4 cách thu tiền[cite: 2]

| Model | Cách thu | Khi nào dùng | Ví dụ |
| :--- | :--- | :--- | :--- |
| **SaaS / MRR** | Phí cố định mỗi tháng | Khi value rõ và sử dụng đều đặn | Notion AI, Linear |[cite: 2]
| **Consumption** | Dùng bao nhiêu trả bấy nhiêu | Infrastructure-level, API products | OpenAI API, AWS |[cite: 2]
| **Transactional**| Hoa hồng trên giao dịch | Marketplace, payment | Stripe, Upwork |[cite: 2]
| **Hybrid** | Base fee + Overage charge | Khuyến nghị mặc định cho AI | ChatGPT Plus, GitHub Copilot |[cite: 2]

* **Lưu ý:** Y Combinator thích MRR nhất vì doanh thu predictable (dự đoán được).[cite: 2]
* **Tại sao Hybrid an toàn nhất cho AI?** Power users cắm chatbot chạy 24/7 đốt API, Hybrid pricing bảo vệ margin bằng cách bắt họ trả tương xứng với cost họ tạo ra.[cite: 2]

### 2.5 Unit Economics - Kinh tế đơn vị[cite: 2]

* **CAC (Customer Acquisition Cost):** CAC = Tổng tiền Sales & Marketing / Số khách hàng mới[cite: 2]
    * *Lưu ý:* Tổng tiền phải tính cả lương sales, marketing team, tools, agency fees.[cite: 2]
* **LTV (Customer Lifetime Value):** LTV = ARPU x Gross Margin x Số tháng ở lại[cite: 2]
    * *Lỗi phổ biến:* Tính LTV bằng doanh thu thay vì lãi gộp. Founder nào tính sai sẽ bị VC loại ngay.[cite: 2]
* **Churn Rate:** % khách rời đi mỗi tháng. (Số tháng ở lại = 1 / Churn Rate).[cite: 2]
    * Benchmark Churn "tốt": B2B SaaS (< 2%), B2C SaaS (< 5%), AI product (< 5%).[cite: 2]

**LTV/CAC Ratio - Tiêu chuẩn vàng VC**[cite: 2]
| Vùng Ratio | Ý nghĩa |
| :--- | :--- |
| **Đỏ (< 1)** | Đốt tiền – bỏ 1 đồng marketing thu về < 1 đồng |[cite: 2]
| **Vàng (1-2)**| Sống ngắc ngoải – đủ trả marketing, không đủ trả lương |[cite: 2]
| **Xanh (> 3)** | Tiêu chuẩn vàng - VC ready |[cite: 2]
*(Median của public SaaS hiện nay là 4.2:1)*[cite: 2]

**CAC Payback Period:** Bao lâu thu hồi lại tiền marketing từ Gross Margin?[cite: 2]
* **< 12 tháng:** Tốt cho early-stage[cite: 2]
* **12 – 18 tháng:** Chấp nhận nếu LTV/CAC cao[cite: 2]
* **> 18 tháng:** Cảnh báo – cần dòng tiền dồi dào[cite: 2]

### 2.6 ROI Metrics - Đánh giá tổng thể dự án[cite: 2]

* **NPV (Net Present Value):** Tổng dòng tiền tương lai (đã chiết khấu) - Vốn đầu tư ban đầu.[cite: 2]
    * Nguyên tắc: **NPV > 0 -> Dự án đáng làm.**[cite: 2]
* **IRR (Internal Rate of Return):** Tốc độ sinh lời nội tại của dự án.[cite: 2]
    * Nguyên tắc: **IRR > Chi phí vốn (WACC) -> Dự án đáng làm.** (Thường đòi hỏi > 20% cho AI startup).[cite: 2]

| Chỉ số | CAC Payback | Project Payback |
| :--- | :--- | :--- |
| **Phạm vi** | 1 khách hàng | Toàn dự án |[cite: 2]
| **Hỏi** | Bao lâu thu hồi vốn marketing 1 khách? | Bao lâu thu hồi vốn build MVP, lương team? |[cite: 2]
| **Ví dụ** | 100K CAC, 10K lãi/tháng -> 10 tháng | 500M build, 50M lãi/tháng -> 10 tháng |[cite: 2]
| **Benchmark**| < 12 tháng | < 24 tháng |[cite: 2]

### 2.7 & 2.8 Scenarios & Sensitivity Analysis[cite: 2]

**3 Kịch bản:**[cite: 2]
1. **Optimistic:** Vẽ giấc mơ (pitch nhà đầu tư).[cite: 2]
2. **Base:** Dựa trên benchmark (lập plan và budget thực tế).[cite: 2]
3. **Pessimistic:** Cứu mạng, stress test (Ví dụ: Google ra tool free, CAC tăng gấp đôi). **Đây mới là kịch bản cứu mạng bạn.**[cite: 2]

**3 Biến nguy hiểm nhất trong AI SaaS:** (Thử chỉnh xấu đi 20% để xem dòng tiền sụp đổ ra sao)[cite: 2]
* **Adoption Rate:** Khách không mua nhiều như dự kiến.[cite: 2]
* **ARPU:** Không bán được giá cao.[cite: 2]
* **Churn Rate:** Khách dùng 1 tháng rồi bỏ.[cite: 2]

---

## 3. Hướng dẫn dùng file Excel template[cite: 2]
*Chỉ điền vào ô MÀU VÀNG.*[cite: 2]

### 3.1 Tab 1: Assumptions[cite: 2]
8 sections cần điền:[cite: 2]
* **Sec 1 (Product & Pricing):** Điền ARPU, Adoption rate, TAM (cần có nguồn).[cite: 2]
* **Sec 2 (COGS):** API cost, Hidden costs (~30-40% API cost), Infrastructure.[cite: 2]
* **Sec 3 (Customer Behavior):** Monthly Churn Rate.[cite: 2]
* **Sec 4 (CAC):** Nhớ tính cả lương sales team.[cite: 2]
* **Sec 5 (Fixed Costs):** Salaries, Office, Marketing budget.[cite: 2]
* **Sec 6 (Initial Investment):** Vốn đầu tư ban đầu, Tiền mặt ban đầu.[cite: 2]
* **Sec 7 (Discount Rate):** Annual WACC (20% standard).[cite: 2]
* **Sec 8 (Decision Note):** Viết 2-3 câu "Tại sao tôi chọn ARPU và CAC như trên?".[cite: 2]

### 3.2 Tab 2: Unit Economics[cite: 2]
Tự động tính. Đảm bảo ở cột Base: **LTV/CAC > 3** và **CAC Payback < 12 tháng** (Verdict: HEALTHY). Nếu đỏ, quay lại Tab 1 điều chỉnh bằng cách thay đổi business model, đừng "bịa" số đẹp.[cite: 2]

### 3.3 Tab 3: P&L & ROI[cite: 2]
* Cột Base cần đạt: NPV > 0, IRR > WACC, Project Payback < 24 tháng (Verdict: GO).[cite: 2]
* Cột Pessimistic: **Runway phải >= 12 tháng**.[cite: 2]

---

## 4. Prompts cho Vibe Coding (English-only)[cite: 2]

### 4.1 Financial Model Stress-Test Prompt (Prompt chính)[cite: 2]
```text
Act as a ruthless CFO and a skeptical Series A investor.
Review my financial model assumptions for an AI product below.
Do NOT rewrite my assumptions. Perform a stress test:
1. ASSUMPTION REALISM
For each input, evaluate if it is realistic for an early-stage AI startup in the given market. Flag any assumption that is too optimistic compared to industry benchmarks. Cite specific benchmarks where possible (Bessemer, KeyBanc, YC data).
2. HIDDEN COST GAPS
Identify any AI-specific cost categories I may have underestimated:
Data labeling costs | Model retraining frequency and cost | Human-in-the-loop QA | Compliance and security
Estimate what realistic numbers should be for my product type.
3. UNIT ECONOMICS RED FLAGS
Calculate LTV/CAC and CAC Payback from my numbers.
Identify if any input is propping up unrealistic ratios.
Specifically check if I'm using Revenue (wrong) or Gross Margin (correct) in my LTV calculation.
4. SCENARIO STRESS TEST
Take my Base case and apply a 20% adverse shock to:
Adoption Rate | ARPU | Churn Rate
What month would the company run out of cash?
Is my Pessimistic case realistic, or too soft?
5. PRICING MODEL FIT
Given my product type, is SaaS / Consumption / Hybrid the right model?
What pricing structure would protect margin against power users?
Be direct, highly critical, and provide specific examples for your critiques. Do not be encouraging. Find the problems before investors do.
[Paste your Tab 1 Assumptions here]
4.2 Hidden Costs Discovery Prompt
[cite: 2]
Plaintext
I am building an AI product with these characteristics:
Product type: [describe what the AI does]
Target user: [B2B SME / B2C / Enterprise]
AI capability: [text generation / classification / RAG / agentic / etc.]
Expected scale at month 12: [number of users / requests per day]
List ALL hidden cost categories specific to this product that founders typically underestimate or forget. For each:
1. Cost category name
2. Why it exists for this product type specifically
3. Realistic monthly cost estimate at the scale described
4. How this cost scales with growth (linear / sub-linear / step function)
5. Industry benchmark or reference if available
Focus on costs OUTSIDE of: Foundation model API fees, Cloud infrastructure, Salaries, Office and admin
I want the costs that will surprise me when I scale.
4.3 Pricing Model Validation Prompt
[cite: 2]
Plaintext
My AI product details:
What it does: [describe]
Target user: [B2B / B2C, segment, geography]
Core value delivered: [the main thing the user gets]
Usage pattern: [low usage occasional / heavy daily variable burst]
Unit cost per usage: [API cost or compute cost per request]
Recommend the optimal pricing model:
1. Should I use SaaS (flat MRR), Consumption, Transactional, or Hybrid?
2. Why this model fits this product specifically?
3. What pricing tiers would you suggest?
4. How should I protect against power users in this model?
5. What is the risk of this pricing model in the worst case scenario?
Compare against 2-3 real AI products with similar usage patterns and explain how they price.
Be specific about numbers if you can. Use VND if Vietnam market, USD otherwise.
4.4 Pessimistic Scenario Builder Prompt
[cite: 2]
Plaintext
I have a Base case financial model for an AI product with these key inputs:
ARPU: [number] per month | Adoption rate: [X%] of TAM per month | Monthly Churn: [X%] | CAC: [number] | Total monthly fixed cost: [number] | Initial cash: [number]
Build me a realistic Pessimistic scenario by answering:
1. What 3 external events could trigger this Pessimistic case?
2. For each input above, what is a realistic Pessimistic value? Apply realistic adverse shocks, not random 20% reductions. Justify each shock with reasoning.
3. Under this Pessimistic case, in which month does cash run out if no action is taken?
4. List 5 concrete actions the founder could take in month 1 to extend runway by at least 6 months. Rank by impact.
Be specific. Numbers, not vague advice.
4.5 Decision Note Quality Check Prompt
[cite: 2]
Plaintext
I wrote this Decision Note to defend my financial assumptions:
"[paste your Decision Note here]"
Evaluate it as a Series A investor reading 50 pitch decks today:
1. Does it answer "WHY this number, not another"?
2. Does it cite any market evidence, comparable, or customer interview?
3. Could a competitor founder write the same Decision Note with their own numbers? (If yes, it's too generic)
4. What is the single weakest claim in this note that I would push back on first?
5. Suggest one specific edit that would make this note 10x more defensible.
Be brutally honest. I would rather hear it from you now than from an investor who never replies again.
5. Checkpoints – Output yêu cầu
[cite: 2]
Checkpoint 1 (15 phút đầu): Tab 1 hoàn thành cả 3 cột, có số, Pessimistic có Churn và CAC cao hơn Base ít nhất 1.5x, Hidden Costs >= 30% API cost.[cite: 2]

Checkpoint 2 (5 phút sau): Tab 2 đạt benchmark (LTV/CAC > 3, CAC Payback < 12 tháng). Nếu không đạt, phải chỉnh Business Model.[cite: 2]

Checkpoint 3 (10 phút cuối): Tab 3 sống được Pessimistic (Runway >= 12 tháng hoặc có Note giải thích cách raise vốn).[cite: 2]

Final Checklist (Trước 13:00):

[cite: 2]

[ ] 1. Tab 1 đầy đủ số 3 cột.[cite: 2]

[ ] 2. Tab 2 Base LTV/CAC > 3 & Payback < 12.[cite: 2]

[ ] 3. Tab 3 Base NPV > 0, IRR > 20%.[cite: 2]

[ ] 4. Tab 3 Pessimistic Runway >= 12 tháng.[cite: 2]

[ ] 5. Decision Note rõ ràng.[cite: 2]

6. Rubric & Submission
[cite: 2]
Nộp: Trước 13:00 trực tiếp trên LMS. Tên file: [Tên]_Day18.xlsx. (Làm toàn bộ trong lớp sáng nay).[cite: 2]

Rubric (100 điểm):

[cite: 2]

Assumption Realism (30đ): Số có logic, nguồn rõ ràng.[cite: 2]

AI Cost Awareness (25đ): Có đủ Hidden Costs.[cite: 2]

Unit Economics Quality (20đ): LTV dùng Gross margin, Ratio khỏe.[cite: 2]

Scenario Stress-Test (15đ): Pessimistic là shock thật sự.[cite: 2]

Decision Note Quality (10đ): Defendable, không chung chung.[cite: 2]

Lưu ý: Đừng bịa số đẹp. AI dùng để stress-test chứ không phải để viết hộ.[cite: 2]

7. References
[cite: 2]
Core readings: YC - Why Startups Die (Tim Brady); Bessemer State of the Cloud Reports; KeyBanc Capital Markets SaaS Survey; a16z - The New Business of AI.[cite: 2]

Further reading: The Lean Startup (Eric Ries); The SaaS Bible (Patrick Campbell); Venture Deals (Brad Feld); The 40% Rule for PMF (Sean Ellis).[cite: 2]

Quick reference - Các câu chốt Day 18:

[cite: 2]

"Running out of money is how startups die."[cite: 2]

"AI có COGS cao hơn SaaS -> biên lợi nhuận mỏng hơn rất nhiều."[cite: 2]

"Hidden Costs là cục giết startup AI."[cite: 2]

"LTV phải dùng Gross Margin, không phải Revenue."[cite: 2]

"LTV/CAC > 3 là tiêu chuẩn vàng VC, không phải > 1."[cite: 2]

"Pessimistic case mới là cái cứu mạng bạn – không phải Optimistic case."[cite: 2]

"Mô hình tài chính không phải để đẹp – để biết khi nào cần đổi hướng. Excel không nói dối."[cite: 2]

Chúc các bạn không hết tiền. From product -> to numbers -> to survival.

[cite: 2]