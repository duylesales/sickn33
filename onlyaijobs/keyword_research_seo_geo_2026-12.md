# OnlyAIJobs - Nghiên Cứu Từ Khóa SEO/GEO (12/2026)

**Ngày lập:** 01/12/2026 · **Thị trường chính:** Hà Lan (NL + EN) · **Thị trường thụ động:** Đức, Pháp
**Liên quan:** [`digital_marketing_plan_update_2026-12-01.md`](./digital_marketing_plan_update_2026-12-01.md) · [`extra-keywords.md`](./extra-keywords.md) (seed tháng 9) · [`google_ads_keywords_onlyaijobs.md`](./google_ads_keywords_onlyaijobs.md) · [`seo_geo_plan_onlyaijobs.md`](./seo_geo_plan_onlyaijobs.md)
**File seed cho Keyword Planner:** [`keyword_seeds_onlyaijobs_2026-12.csv`](./keyword_seeds_onlyaijobs_2026-12.csv)

---

## 0. Phương pháp và giới hạn

File này dùng 3 nguồn dữ liệu thật, thu thập ngày 01/12/2026:

| Nguồn | Cho biết gì | Không cho biết gì |
|---|---|---|
| **Dữ liệu tin của site** (`/llms-full.txt`, 1.099 tin, 364 tin ở Hà Lan) | Trang nào có đủ tin để xếp hạng cho từ khóa | Nhu cầu tìm kiếm |
| **Google Autocomplete** (khoảng 60 seed, theo ngôn ngữ và quốc gia NL/EN/DE/FR) | Cụm từ người dùng thật sự gõ, biến thể và bẫy nghĩa | Volume chính xác |
| **Kiểm tra SERP** (Web search) | Ai đang xếp hạng, đối thủ nào chiếm trang 1 | Thứ hạng chính xác theo vị trí |

> **Volume để `TBD`.** OnlyAIJobs chưa từng chạy Keyword Planner. Không điền số ước đoán. Tải file CSV seed lên Keyword Planner (Location = Netherlands, chạy Dutch rồi English) để điền cột Volume.
>
> **Cách đếm tin:** đếm theo từ khóa trong tiêu đề tin. Một tin có thể khớp nhiều vai trò. Số liệu là ảnh chụp ngày 01/12 và thay đổi hằng ngày.

---

## 1. Phát hiện chính

1. **Data Engineer là vai trò lớn nhất ở Hà Lan nhưng không có trang riêng.**
   - 124/364 tin Hà Lan (34%) có "Data Engineer" trong tiêu đề, gần gấp đôi AI Engineer (66 tin).
   - Autocomplete cho thấy người dùng gõ `data engineer vacature(s)` kèm Amsterdam, Utrecht, Rotterdam, Eindhoven, Groningen, Limburg, junior, senior.
   - Site chỉ có 11 danh mục (Machine Learning, Development…), **không có danh mục hay trang vai trò nào tên "Data Engineer"**. Đây là khoảng trống lớn nhất.
2. **Data Scientist gần như không có tin.** Chỉ 4 tin Hà Lan (7 tin toàn site), trong khi seed tháng 9 xếp `data scientist vacature` vào ưu tiên cao. **Hạ ưu tiên** cho đến khi có đủ tin.
3. **Tiêu đề trang thành phố đã khớp từ khóa.** Trang `/jobs/city/utrecht-nl` có title "AI Vacatures in Utrecht, Netherlands", khớp đúng `ai vacatures utrecht`. Nên giữ mẫu title này, chỉ đổi "Netherlands" thành "Nederland" ở bản NL.
4. **Autocomplete gợi ý các tỉnh và vùng, không chỉ thành phố:** `ai vacatures zuid holland`, `ai vacatures limburg`, `data engineer vacature limburg`. Site chưa có trang theo tỉnh.
5. **Có 4 bẫy nghĩa cần tránh** (chi tiết ở mục 4):
   - `ai banen` chủ yếu là "AI cướp việc làm"
   - `vacatures ai` dễ ra AIVD (cơ quan tình báo Hà Lan)
   - `ai stage` dễ ra "stage design"
   - `salaris ai` dễ ra "aios" (bác sĩ nội trú)
6. **Đối thủ trên SERP:**
   - Tiếng Hà Lan: Indeed NL chiếm trang 1. Theo sau là Jooble (có hiện mức lương trung bình), werkzoeken.nl, Nationale Beroepengids, consultancy.nl.
   - Tiếng Anh: Built In, aijobs.net (528 tin Hà Lan), WeAreDevelopers, Academic Positions.
   - Chưa có job board chuyên AI nào bằng tiếng Hà Lan đứng top. Đây là cơ hội của OnlyAIJobs.
7. **Rủi ro nhầm thương hiệu khi tối ưu GEO:** có nhiều tên gần giống là aijobs.net, ai-jobs.net và aijobs.ai. Tìm `site:onlyaijobs.eu` trên công cụ tìm kiếm thử nghiệm lại trả về các site đó. Cần làm rõ thực thể thương hiệu (mục 5.3).
8. **Vai trò mới có nhu cầu tìm kiếm:** `agentic ai engineer vacature`, `ai automation specialist vacature`, `ai governance jobs netherlands`, `eu ai act jobs`, `ai agent engineer`. Các vai trò này khớp với chuỗi bài nghề nghiệp đang có trên blog.

---

## 2. Nguyên tắc chọn từ khóa

| Quy tắc | Lý do |
|---|---|
| Chỉ nhắm từ khóa khi trang đích có **ít nhất 5 tin đang mở** | Trang ít tin là trang mỏng: Google khó xếp hạng, người dùng rời đi ngay |
| Bản NL viết theo cách người Hà Lan gõ: `vacature(s)`, không dùng `jobs` | Autocomplete NL toàn là `vacature`; `jobs` chỉ xuất hiện ở truy vấn tiếng Anh |
| Không đấu đầu với Indeed ở từ khóa chung (`vacatures`, `it vacatures`) | Indeed thống trị. Chọn cụm hẹp hơn: vai trò + thành phố, vai trò AI cụ thể |
| Mỗi từ khóa chỉ gắn với 1 trang | Tránh hai trang cùng site tranh nhau một từ khóa (blog và trang danh sách) |
| Từ khóa thông tin (lương, cách vào nghề) dẫn về blog, có link tới trang danh sách | Kéo traffic đầu phễu và backlink, sau đó dẫn người đọc sang trang tin |

**Thang ưu tiên:**
- 🔴 **P1:** có tín hiệu tìm kiếm và trang đích có ≥ 5 tin Hà Lan.
- 🟡 **P2:** có tín hiệu nhưng trang cần xây thêm, hoặc tin còn ít.
- ⚪ **P3:** từ khóa thông tin, hoặc thị trường thụ động.

---

## 3. Cụm từ khóa

### 3.1 NL - Vai trò (trang danh sách theo vai trò) 🇳🇱

| Từ khóa | Biến thể autocomplete | Tin NL | Trang đích | Ưu tiên | Volume |
|---|---|---|---|---|---|
| `data engineer vacature(s)` | junior, senior, data platform engineer | **124** | ❗ Cần tạo: `/vacatures/data-engineer` | 🔴 | TBD |
| `ai engineer vacature(s)` | nederland, junior, ai software engineer, ai ml engineer | **66** | ❗ Cần tạo: `/vacatures/ai-engineer` | 🔴 | TBD |
| `ai vacatures` / `ai vacatures nederland` | (từ khóa đầu) | 364 | `/jobs` (bản NL, đã có title "Zoek Artificial Intelligence vacatures") | 🔴 | TBD |
| `machine learning engineer vacature(s)` | junior, traineeship | 20 | `/jobs/category/machine-learning` | 🟡 | TBD |
| `analytics engineer vacature` | data analytics engineer, junior | 17 | ❗ Cần tạo hoặc gộp vào trang Data Engineer | 🟡 | TBD |
| `ai consultant vacature` | junior, ai business consultant, ai strategy consultant, rotterdam | 13 | ❗ Cần tạo | 🟡 | TBD |
| `ai specialist vacature` | ai automation specialist, conversational ai specialist, ai readiness specialist | 11 (automation) | ❗ Cần tạo | 🟡 | TBD |
| `ai developer vacature` | junior, ai software developer | (gộp với AI Engineer) | Trang AI Engineer | 🟡 | TBD |
| `agentic ai engineer vacature` | - | 8 | Trang AI Engineer, kèm bài blog pillar | 🟡 | TBD |
| `data scientist vacature` | utrecht, rotterdam, amsterdam, eindhoven, junior | **4** | Chưa đủ tin, chỉ viết bài blog | ⚪ | TBD |

> **Đề xuất kỹ thuật:** tạo **trang vai trò** (role pages), lọc theo tiêu đề tin, song song với 11 danh mục hiện có. Danh mục kiểu "Development" hay "Infrastructure" không khớp với cách người dùng tìm kiếm. Bắt đầu với 4 trang: Data Engineer, AI Engineer, Analytics Engineer, AI Consultant.

### 3.2 NL - Vai trò + thành phố 🇳🇱

Thành phố có đủ tin (tổng tin Hà Lan / AI Engineer / Data Engineer):

| Thành phố | Tổng | AI Eng. | Data Eng. | Từ khóa chính | Trang đích | Ưu tiên |
|---|---|---|---|---|---|---|
| Utrecht | 68 | 16 | 16 | `ai vacatures utrecht`, `data engineer vacature utrecht`, `ai engineer vacature utrecht` | `/jobs/city/utrecht-nl` | 🔴 |
| Amsterdam | 62 | 11 | 14 | `ai vacatures amsterdam`, `ai engineer vacatures amsterdam`, `data engineer vacatures amsterdam` | `/jobs/city/amsterdam-nl` | 🔴 |
| Rotterdam | 34 | 7 | 15 | `ai vacatures rotterdam`, `data engineer vacature rotterdam` | `/jobs/city/rotterdam-nl` | 🔴 |
| Eindhoven | 28 | 7 | 5 | `ai vacatures eindhoven`, `ai engineer vacature eindhoven`, `data engineer vacature eindhoven` | `/jobs/city/eindhoven-nl` | 🔴 |
| Zwolle | 10 | - | 6 | `ai vacatures zwolle` (có trong autocomplete) | `/jobs/city/zwolle-nl` | 🟡 |
| Amersfoort | 9 | - | 6 | `data engineer vacature amersfoort` | Trang thành phố | 🟡 |
| 's-Hertogenbosch | 8 | 4 | - | `ai vacatures den bosch` | Trang thành phố (kiểm tra slug "den bosch" và "'s-hertogenbosch") | 🟡 |
| Breda, Nijmegen | 5 mỗi nơi | - | - | `ai vacatures breda`, `ai vacatures nijmegen` (có trong autocomplete) | Trang thành phố | 🟡 |
| Den Haag | 4 (+5 Voorburg) | - | 5 (Voorburg) | `ai vacatures den haag` (có trong autocomplete) | Gộp Den Haag và Voorburg, hoặc dùng trang vùng | 🟡 |
| Groningen | < 3 | - | - | `ai engineer vacature groningen`, `data engineer vacature groningen` (có trong autocomplete) | **Chưa đủ tin.** Ưu tiên tìm nhà tuyển dụng ở Groningen | ⚪ |

**Trang vai trò + thành phố** (ví dụ `/vacatures/data-engineer/utrecht`): chỉ tạo khi có ≥ 5 tin. Hiện đủ điều kiện:
- **AI Engineer:** Utrecht, Amsterdam, Rotterdam, Eindhoven.
- **Data Engineer:** Utrecht, Rotterdam, Amsterdam, Zwolle, Amersfoort, Voorburg, Eindhoven.

### 3.3 NL - Tỉnh và vùng 🇳🇱

| Từ khóa | Tín hiệu | Trang đích | Ưu tiên |
|---|---|---|---|
| `ai vacatures zuid holland` | Có trong autocomplete | ❗ Cần tạo trang tỉnh (Rotterdam, Den Haag, Voorburg, Zoetermeer, Naaldwijk…) | 🟡 |
| `ai vacatures limburg`, `data engineer vacature(s) limburg`, `ai banen limburg` | Có trong autocomplete | ❗ Trang tỉnh. **Kiểm tra số tin ở Limburg trước khi tạo** | 🟡 |
| `ai vacatures brabant` | Seed tháng 9, khớp câu chuyện gốc | Trang tỉnh Noord-Brabant (Eindhoven, 's-Hertogenbosch, Breda, Tilburg, Zaltbommel) | 🟡 |
| `ai vacatures utrecht` (tỉnh) | Trùng tên thành phố | Trang thành phố là đủ | - |

> Trang tỉnh gộp nhiều thành phố nhỏ thành một trang đủ dày, thay vì có nhiều trang thành phố chỉ 1-2 tin (lỗi S2 trong kế hoạch 27/11).

### 3.4 NL/EN - Junior, stage, người mới 🇳🇱🇬🇧

| Từ khóa | Tín hiệu | Tin | Trang đích | Ưu tiên |
|---|---|---|---|---|
| `junior ai engineer vacatures`, `ai engineer vacature junior` | Có trong autocomplete | 12 junior + 16 stage/trainee (NL) | ❗ Trang lọc "junior + stage" hoặc `/jobs/type/internship` | 🟡 |
| `junior data engineer vacatures` | Có trong autocomplete | (như trên) | (như trên) | 🟡 |
| `machine learning engineer traineeship vacature` | Có trong autocomplete | Ít | Bài blog về traineeship | ⚪ |
| `ai stage amsterdam` | Có trong autocomplete | Ít | `/jobs/type/internship`, lọc Amsterdam | 🟡 |
| `ai internship netherlands`, `ai engineer internship netherlands`, `ai traineeship netherlands` | Có trong autocomplete | 16 | `/en/jobs/type/internship` | 🟡 |
| `ai student jobs amsterdam` | Có trong autocomplete | Ít | Bài blog cho sinh viên | ⚪ |

> **Tránh dùng riêng `ai stage`** vì autocomplete trả về "stage design", "stage name generator". Luôn ghép thêm vai trò hoặc thành phố.

### 3.5 NL/EN - Lương (blog) 💶

| Từ khóa | Biến thể autocomplete | Trang đích | Ưu tiên |
|---|---|---|---|
| `ai engineer salaris (nederland)` | junior, medior, senior, gemiddeld, belgie | Bài "Salaris AI engineer in Nederland 2027" | 🔴 |
| `data engineer salaris` | junior, medior, senior, lead, start salaris, gemiddeld | Bài "Salaris data engineer 2027" | 🔴 |
| `ai engineer salary netherlands` | junior, senior, average, per month, ai ml engineer | Bản EN của bài trên | 🔴 |
| `machine learning engineer netherlands salary` | Có trong autocomplete | Bài EN | 🟡 |
| `ai jobs netherlands salary` | Có trong autocomplete | Bài tổng hợp lương theo vai trò | 🟡 |

**Vì sao ưu tiên cao:**
- Có rất nhiều biến thể theo cấp bậc (junior, medior, senior), tức là nhu cầu tìm kiếm thật.
- Site có dữ liệu riêng: một số tin ghi lương dạng "4303 - 5891.67 EUR P1M".
- Jooble đang hiện mức lương trung bình ngay trên SERP, nên đây là dạng nội dung Google ưu tiên.
- Bài lương có số cụ thể và ngày cụ thể là loại dễ được công cụ AI trích dẫn nhất.

**Quy tắc:** chỉ dùng số lương lấy từ tin trên site, ghi rõ số tin và ngày lấy mẫu. Không bịa số.

### 3.6 Nhà tuyển dụng 🇳🇱🇬🇧

| Từ khóa | Biến thể autocomplete | Trang đích | Ưu tiên |
|---|---|---|---|
| `gratis vacature plaatsen` | nederland, waar, indeed, linkedin, gratis stage vacature plaatsen | `/for-employers` (bản NL), nhấn mạnh "eerste vacature gratis" | 🔴 |
| `vacature plaatsen` | indeed, linkedin, werk.nl, uwv, **op indeed kosten** | `/for-employers` + bài so sánh | 🔴 |
| `vacature plaatsen op indeed kosten`, `vacature plaatsen linkedin` | Có trong autocomplete | Bài blog "Wat kost een vacature plaatsen? Indeed vs LinkedIn vs nichesite" | 🔴 |
| `gratis stage vacature plaatsen` | Có trong autocomplete | `/add-a-vacancy`, nhấn mạnh tin Internship | 🟡 |
| `hire ai engineers`, `hiring ai engineer` | Có trong autocomplete (nhưng nhiều biến thể Ấn Độ, Dubai) | `/en/for-employers` | 🟡 |
| `post ai jobs` | Autocomplete lẫn nghĩa "post-AI job market" | ⚪ Chỉ dùng trong Ads với negative | ⚪ |

> **Kiểm tra trước khi viết:** giá đăng tin của Indeed và LinkedIn phải lấy từ trang chính thức, ghi ngày tra cứu.

### 3.7 EN - Người nước ngoài tại Hà Lan 🇬🇧

| Từ khóa | Biến thể autocomplete | Trang đích | Ưu tiên |
|---|---|---|---|
| `ai jobs netherlands` | salary, reddit, ai careers netherlands | `/en/jobs`, lọc Netherlands | 🔴 |
| `ai engineer jobs netherlands` | junior, europe, visa sponsorship | Trang AI Engineer (EN) | 🔴 |
| `data engineer jobs netherlands` | junior, azure, remote, **visa sponsorship** | Trang Data Engineer (EN) | 🔴 |
| `machine learning jobs netherlands` | machine learning engineer netherlands, deep learning jobs netherlands | `/en/jobs/category/machine-learning` | 🟡 |
| `ai jobs amsterdam`, `ai engineer jobs amsterdam` | junior, research, governance, ethics | `/en/jobs/city/amsterdam-nl` | 🔴 |
| `ai jobs eindhoven` | Có trong autocomplete | `/en/jobs/city/eindhoven-nl` | 🟡 |
| `data engineer jobs in netherlands with visa sponsorship`, `ai engineer jobs in europe with visa sponsorship` | Có trong autocomplete | Bài blog: kennismigrant, nhà tuyển dụng được IND công nhận | 🟡 |
| `english speaking jobs netherlands` | Rất rộng, nhiều nghĩa ngoài ngành | ⚪ Bỏ qua | ⚪ |

### 3.8 Vai trò mới và xu hướng (pillar blog + GEO) 🧭

Nhóm này khớp với chuỗi bài nghề nghiệp đã có trên blog.

| Từ khóa | Biến thể autocomplete | Tin (toàn site) | Bài pillar đề xuất | Ưu tiên |
|---|---|---|---|---|
| `ai agent engineer` | jobs, salary, roadmap, course, certification, intern | 53 tin agent/agentic | Bài "AI Agent Engineer in Europe" (đã có): link tới trang AI Engineer | 🔴 |
| `agentic ai jobs` | remote, salary (phần lớn biến thể là Ấn Độ) | 53 | Như trên | 🟡 |
| `ai governance jobs netherlands`, `ai governance jobs europe`, `ai ethics jobs amsterdam` | Có trong autocomplete | 7 | Bài "EU AI Act Engineer" (đã có), link tới `/jobs/category/ethics-governance` | 🟡 |
| `eu ai act jobs`, `eu ai act careers`, `eu ai act compliance jobs` | Có trong autocomplete | 7 | Như trên | 🟡 |
| `ai automation jobs netherlands`, `ai automation specialist vacature` | Có trong autocomplete | 28 automation | Bài mới "AI Automation Engineer" | 🟡 |
| `ai training jobs netherlands` | Có trong autocomplete | 0 tin trainer/annotation | Bài "Multilingual AI Trainer" (đã có). **Chưa có tin để dẫn sang** | ⚪ |
| `ai prompt engineer vacature`, `ai prompt engineer opleiding` | Có trong autocomplete | 0 tin "prompt" | Chỉ viết blog, không làm trang danh sách | ⚪ |

### 3.9 Thông tin và vào nghề (blog đầu phễu) 📚

| Từ khóa | Biến thể autocomplete | Ghi chú | Ưu tiên |
|---|---|---|---|
| `ai engineer opleiding` | hbo, online, prompt engineer | Bài "Hoe word je AI engineer" (NL) | 🟡 |
| `ai engineer worden` | - | Gộp vào bài trên | 🟡 |
| `how to get into ai jobs`, `how to get into ai engineering` | Có trong autocomplete | Bài EN cho người chuyển ngành (persona mới) | 🟡 |
| `ai banenmarkt`, `ai banen overnemen`, `ai banen verdwijnen`, `ai banenverlies` | Có trong autocomplete | **Ý định là lo ngại AI lấy mất việc**, không phải tìm việc. Viết 1 bài dữ liệu: "Welke banen creëert AI in Nederland?" dùng số tin của site. Hợp làm PR, đúng góc nhìn của OnlyAIJobs | 🟡 |

### 3.10 Đức và Pháp (thị trường thụ động) 🇩🇪🇫🇷

Site có 126 tin ở Đức (Berlin 33, Munich 12 + "München" 5, Köln 10) và 85 tin ở Pháp. Không chi tiền quảng cáo, chỉ cần title và H1 bản DE/FR khớp cách người dùng gõ.

| Thị trường | Từ khóa | Biến thể autocomplete | Việc cần làm |
|---|---|---|---|
| 🇩🇪 | `ki jobs`, `ki stellenangebote` | münchen, hamburg, berlin, homeoffice, **quereinsteiger** | Bản DE phải dùng **"KI"**, không dùng "AI". Title gợi ý: "KI Jobs in Berlin" |
| 🇩🇪 | `ai engineer jobs berlin`, `machine learning engineer jobs berlin` | junior | Trang `/de/jobs/city/berlin-de` |
| 🇩🇪 | `werkstudent ki` | ki automatisierung | Trang internship bản DE (có tin Werkstudent ở Köln) |
| 🇫🇷 | `emploi intelligence artificielle`, `ingénieur ia` | débutant, salaire, junior, emploi | Bản FR dùng "IA". Title gợi ý: "Emplois en intelligence artificielle à Paris" |

> **Lỗi dữ liệu:** "Munich" (12 tin) và "München" (5 tin) là hai tên của cùng một thành phố. Nếu sinh ra 2 trang thành phố, hai trang sẽ tranh từ khóa của nhau. Cần gộp về một trang.

### 3.11 Thương hiệu 🏷️

| Từ khóa | Ghi chú |
|---|---|
| `onlyaijobs`, `only ai jobs`, `onlyaijobs.eu` | Theo dõi trong GSC. Thương hiệu dễ bị nhầm với aijobs.net, ai-jobs.net, aijobs.ai |
| `onlyaijobs vacatures`, `onlyaijobs review` | Theo dõi sau khi có trang LinkedIn |

---

## 4. Bẫy nghĩa và từ khóa loại trừ

| Từ khóa trông hợp lý | Autocomplete thực tế | Xử lý |
|---|---|---|
| `ai banen` | overnemen, verdwijnen, vervangen, banenverlies | Không dùng làm từ khóa tìm việc. Dùng cho 1 bài thông tin (§3.9) |
| `vacatures ai` | **aivd**, aivd zoetermeer, airport | Luôn dùng `ai vacatures` hoặc tên vai trò. Negative trong Ads: `aivd`, `mivd`, `airport` |
| `ai stage` | stage design, stage name generator, stages of adoption | Luôn ghép vai trò hoặc thành phố |
| `salaris ai` | **aios** (bác sĩ nội trú), aivd | Dùng `ai engineer salaris` |
| `werken in ai` | airport, airco | Bỏ |
| `ai jobs remote` | no experience, no degree, from home | Phần lớn là việc gán nhãn dữ liệu và việc tự do online. Không khớp với kho tin. Không nhắm |
| `afstudeerstage` (riêng) | hbo rechten, bedrijfskunde, marketing, hr | Quá rộng, phải ghép `ai` hoặc `data` |
| `data engineer stage` (hl=nl) | paris, france, maroc | "stage" là từ tiếng Pháp. Bản NL dùng `data engineer stage` + tên thành phố Hà Lan |
| `hire ai engineers`, `agentic ai jobs` | india, bangalore, dubai, hyderabad | Thêm negative địa lý trong Ads. Với SEO, ghi rõ "Netherlands/Europe" trong title |
| `offre emploi ia` | iade (y tá gây mê), iae | Bản FR dùng `intelligence artificielle` hoặc `ingénieur ia` |

---

## 5. GEO (tìm kiếm bằng AI)

### 5.1 Bộ 20 câu hỏi kiểm tra hằng tháng

Hỏi trên ChatGPT, Perplexity, Gemini và Google AI Overviews. Ghi lại OnlyAIJobs có được nhắc tới hoặc trích dẫn không, và đối thủ nào được nhắc.

**🇳🇱 Tiếng Hà Lan:**
1. Wat is de beste vacaturesite voor AI-banen in Nederland?
2. Waar vind ik AI engineer vacatures in Utrecht?
3. Waar vind ik data engineer vacatures in Rotterdam?
4. Welke bedrijven in Eindhoven zoeken AI engineers?
5. Wat verdient een AI engineer in Nederland?
6. Wat verdient een junior data engineer?
7. Waar kan ik gratis een AI-vacature plaatsen?
8. Wat kost een vacature plaatsen op Indeed vergeleken met een nichesite?
9. Hoe word ik AI engineer zonder informatica-diploma?
10. Welke banen creëert AI in Nederland?

**🇬🇧 Tiếng Anh:**
11. What are the best AI job boards in Europe?
12. Where can I find AI engineer jobs in the Netherlands with visa sponsorship?
13. Which companies in Amsterdam hire machine learning engineers?
14. What is the salary of an AI engineer in the Netherlands?
15. Where should I post an AI job opening in the Netherlands?
16. What does an AI agent engineer do, and who is hiring in Europe?
17. What jobs exist around the EU AI Act?
18. Is there a job board only for AI jobs?
19. AI internships in the Netherlands for students
20. Data engineer jobs Netherlands junior

### 5.2 Nội dung dễ được AI trích dẫn

| Dạng nội dung | Vì sao | Từ khóa liên quan |
|---|---|---|
| Báo cáo dữ liệu theo quý: "AI Jobs Index NL" (số tin theo vai trò, thành phố, mức lương) | Số cụ thể, ngày cụ thể, nguồn duy nhất | §3.5, §3.9 |
| Đoạn mở đầu 2-3 câu trả lời thẳng câu hỏi trên trang thành phố và trang vai trò | AI trích đoạn ngắn có số liệu | §3.1, §3.2 |
| FAQ trên trang vai trò: lương, kỹ năng, công ty đang tuyển | Đúng dạng hỏi-đáp mà AI dùng để trả lời | §3.1 |
| Cập nhật `llms.txt`: thêm link trang vai trò, trang tỉnh, bài lương | Công cụ AI đọc file này | Tất cả |

### 5.3 Làm rõ thực thể thương hiệu

- Thêm `sameAs` (LinkedIn, và các hồ sơ khác khi có) vào schema `Organization`.
- Dùng tên thống nhất "OnlyAIJobs" ở mọi nơi, kèm mô tả ngắn: "AI-only job board, every vacancy on a map, based in the Netherlands".
- **Xin vào các bài "best AI job boards".** Các bài này được AI trích dẫn nhiều khi người dùng hỏi câu 11 và 18. Ví dụ: 365 Data Science, 100hires (European job boards), Recruiterslineup, startup.jobs (danh bạ job board). Hiện các bài này nhắc tới Welcome to the Jungle, Wellfound, aijobs.net, Built In, chưa nhắc tới OnlyAIJobs.

---

## 6. Bảng gán từ khóa vào trang (25 ưu tiên đầu)

| # | Từ khóa chính | Ngôn ngữ | Trang | Trạng thái trang | Ưu tiên |
|---|---|---|---|---|---|
| 1 | data engineer vacatures | NL | `/vacatures/data-engineer` | ❗ Tạo mới | 🔴 |
| 2 | ai engineer vacature | NL | `/vacatures/ai-engineer` | ❗ Tạo mới | 🔴 |
| 3 | ai vacatures (nederland) | NL | `/jobs` | ✅ Có | 🔴 |
| 4 | ai vacatures utrecht | NL | `/jobs/city/utrecht-nl` | ✅ Có, thêm đoạn giới thiệu | 🔴 |
| 5 | ai vacatures amsterdam | NL | `/jobs/city/amsterdam-nl` | ✅ Có, thêm đoạn giới thiệu | 🔴 |
| 6 | ai vacatures rotterdam | NL | `/jobs/city/rotterdam-nl` | ✅ Có, thêm đoạn giới thiệu | 🔴 |
| 7 | ai vacatures eindhoven | NL | `/jobs/city/eindhoven-nl` | ✅ Có, thêm đoạn giới thiệu | 🔴 |
| 8 | data engineer vacature utrecht | NL | `/vacatures/data-engineer/utrecht` | ❗ Tạo mới | 🔴 |
| 9 | data engineer vacature rotterdam | NL | `/vacatures/data-engineer/rotterdam` | ❗ Tạo mới | 🔴 |
| 10 | data engineer vacatures amsterdam | NL | `/vacatures/data-engineer/amsterdam` | ❗ Tạo mới | 🔴 |
| 11 | ai engineer vacature utrecht | NL | `/vacatures/ai-engineer/utrecht` | ❗ Tạo mới | 🔴 |
| 12 | ai engineer vacatures amsterdam | NL | `/vacatures/ai-engineer/amsterdam` | ❗ Tạo mới | 🔴 |
| 13 | gratis vacature plaatsen | NL | `/for-employers` | ✅ Có, sửa title và H1 bản NL | 🔴 |
| 14 | vacature plaatsen indeed kosten | NL | Blog so sánh chi phí | ❗ Viết mới | 🔴 |
| 15 | ai engineer salaris | NL | Blog lương AI engineer | ❗ Viết mới | 🔴 |
| 16 | data engineer salaris | NL | Blog lương data engineer | ❗ Viết mới | 🔴 |
| 17 | ai engineer salary netherlands | EN | Blog lương (EN) | ❗ Viết mới | 🔴 |
| 18 | ai jobs netherlands | EN | `/en/jobs` lọc NL | ✅ Có | 🔴 |
| 19 | data engineer jobs netherlands | EN | `/en/...data-engineer` | ❗ Tạo mới | 🔴 |
| 20 | ai jobs amsterdam | EN | `/en/jobs/city/amsterdam-nl` | ✅ Có | 🔴 |
| 21 | ai agent engineer | EN | Blog "AI Agent Engineer in Europe" | ✅ Có, thêm link tới trang AI Engineer | 🔴 |
| 22 | ai vacatures zuid holland | NL | Trang tỉnh Zuid-Holland | ❗ Tạo mới | 🟡 |
| 23 | ai vacatures brabant | NL | Trang tỉnh Noord-Brabant | ❗ Tạo mới | 🟡 |
| 24 | junior ai engineer vacatures | NL | Trang junior + stage | ❗ Tạo mới | 🟡 |
| 25 | eu ai act jobs | EN | Blog "EU AI Act Engineer" | ✅ Có | 🟡 |

---

## 7. Việc tiếp theo

| # | Việc | Người làm | Đầu ra |
|---|---|---|---|
| 1 | Tải [`keyword_seeds_onlyaijobs_2026-12.csv`](./keyword_seeds_onlyaijobs_2026-12.csv) lên Keyword Planner: Location = Netherlands, chạy Dutch rồi English. Riêng nhóm DE/FR chạy với Location = Germany / France | Marketing | Điền cột Volume ở §3 |
| 2 | Xác minh GSC, xuất báo cáo Queries 3 tháng | Marketing | Từ khóa site đang có lượt hiển thị. So với file này để tìm từ khóa đã gần top 10 |
| 3 | Tạo 4 trang vai trò (Data Engineer, AI Engineer, Analytics Engineer, AI Consultant) và các trang vai trò + thành phố đủ ≥ 5 tin | Dev | §3.1, §3.2 |
| 4 | Sửa title bản NL ("Netherlands" thành "Nederland"), bản DE ("AI" thành "KI"), gộp Munich và München | Dev | §1, §3.10 |
| 5 | Viết 4 bài: lương AI engineer, lương data engineer (NL + EN), chi phí đăng tin Indeed vs LinkedIn vs nichesite | Content | §3.5, §3.6 |
| 6 | Chạy 20 câu hỏi GEO lần đầu, lưu kết quả làm mốc | Marketing | §5.1 |
| 7 | Liên hệ 4-5 bài "best AI job boards" để xin được thêm vào | Marketing | §5.3 |
| 8 | Lặp lại phần đếm tin mỗi tháng (lệnh ở Phụ lục), cập nhật cột "Tin" và ngưỡng 5 tin | Marketing | Bảng §3 luôn đúng |

---

## Phụ lục: lệnh tái lập dữ liệu

```bash
# Tải danh sách tin
curl -s -A "Mozilla/5.0" https://onlyaijobs.eu/llms-full.txt -o llms-full.txt

# Tin Hà Lan theo vai trò
sed -n '/^## Jobs/,/^## Companies/p' llms-full.txt | grep 'Netherlands$' \
  | sed -E 's/^- \[(.*) at [^]]*\]\(.*\): (.*), Netherlands$/\1|\2/' > nl.txt
grep -ic "data engineer" nl.txt; grep -ic "ai engineer" nl.txt

# Data Engineer theo thành phố
grep -i "data engineer" nl.txt | cut -d'|' -f2 | sort | uniq -c | sort -rn | head

# Autocomplete (đổi hl/gl theo ngôn ngữ)
curl -s -G "https://suggestqueries.google.com/complete/search" \
  --data-urlencode "client=firefox" --data-urlencode "hl=nl" \
  --data-urlencode "gl=nl" --data-urlencode "q=data engineer vacature"
```

---

## Nguồn (kiểm tra SERP ngày 01/12/2026)

- [Indeed NL - ai engineer vacatures](https://nl.indeed.com/q-ai-engineer-vacatures.html)
- [Indeed NL - machine learning vacatures](https://nl.indeed.com/q-machine-learning-vacatures.html)
- [Jooble NL - vacatures AI engineer](https://nl.jooble.org/vacatures-ai-engineer)
- [werkzoeken.nl - AI Engineer](https://www.werkzoeken.nl/vacature/15446474-ai-engineer/)
- [Nationale Beroepengids - AI Engineer](https://www.nationaleberoepengids.nl/vacatures/artificial-intelligence-engineer)
- [Built In - AI jobs Netherlands](https://builtin.com/jobs/eu/netherlands/dev-engineering/search/artificial-intelligence)
- [aijobs.net - The Netherlands](https://aijobs.net/jobs/the-netherlands)
- [WeAreDevelopers - ML jobs Netherlands](https://www.wearedevelopers.com/en/jobs/ls/netherlands/machine-learning)
- [365 Data Science - Top 10 Data and AI Job Boards](https://365datascience.com/career-advice/data-and-ai-job-boards/)
- [100hires - Best European job boards for employers](https://100hires.com/european-job-boards.html)
- [Recruiterslineup - Top AI job boards](https://www.recruiterslineup.com/top-ai-job-boards/)
- [startup.jobs - job board directory](https://startup.jobs/job-boards/ai-jobs-1525)

---

*OnlyAIJobs.eu · Nghiên cứu ngày 01/12/2026 từ dữ liệu tin của site, Google Autocomplete và kiểm tra SERP. Cột Volume chờ dữ liệu Keyword Planner.*
