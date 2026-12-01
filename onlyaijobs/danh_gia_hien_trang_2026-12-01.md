# OnlyAIJobs - Đánh Giá Hiện Trạng (01/12/2026)

> **Ngày đánh giá:** 01/12/2026 · **Site:** onlyaijobs.eu
> **Nguồn:** kiểm tra trực tiếp bằng `curl`: `llms-full.txt` (1.050 tin, 295 công ty), 8 sitemap, mẫu 80 trang tin đang mở, toàn bộ 57 bài blog EN/NL, trang giá, form đăng tin. Không có quyền truy cập GA4, Search Console hay admin.
> **Kế hoạch hành động dựa trên đánh giá này:** [`digital_marketing_plan_full.md`](./digital_marketing_plan_full.md) · [`digital_marketing_plan_brief.md`](./digital_marketing_plan_brief.md)

---

## Kết luận

Site **đủ tin nhưng thiếu người biết đến**. Nền tảng kỹ thuật và mô hình doanh thu đã có. Bài toán hiện tại là kéo người dùng về và biến nhà tuyển dụng đang dùng miễn phí thành khách trả tiền.

**5 vấn đề lớn nhất:**

| # | Vấn đề | Hệ quả |
|---|---|---|
| 1 | **Bấm Apply phải đăng nhập.** Popup đăng nhập (`employee-login-required`) hiện ra thay vì đưa thẳng tới trang công ty | Tạo được tài khoản người tìm việc, nhưng có thể làm rơi ứng viên. Ít click tới nhà tuyển dụng thì nhà tuyển dụng không có lý do mua credit |
| 2 | **Thân bài blog nằm trong `<iframe srcdoc>`** ở cả 57/57 bài EN/NL | Crawler AI không chạy JavaScript (GPTBot, ClaudeBot, PerplexityBot) chỉ thấy chuỗi HTML đã escape. Google cũng không chắc gán nội dung iframe cho trang. Đăng thêm bài lên template này mang lại ít giá trị SEO/GEO |
| 3 | **Blog không có schema `BlogPosting`/`Article`**, `og:type` = `website`, hreflang không nối các bản dịch | Bài không được nhận diện là bài viết; bản EN và NL của cùng một bài không liên kết với nhau |
| 4 | **0/69 tin có schema mang `baseSalary`**, dù nhiều mô tả tin có ghi lương | Mất lợi thế hiển thị và lọc theo lương trong Google for Jobs |
| 5 | **11/80 tin đang mở (14%) thiếu `JobPosting`**; trang thành phố mỏng vẫn cho index; `/pages/*` trả 404; không có `sameAs` hay link mạng xã hội | Mất hiển thị trên Google for Jobs, kéo chất lượng toàn site xuống |

---

## 1. Những gì đang hoạt động tốt

| Hạng mục | Hiện trạng |
|---|---|
| Truy cập của bot | Googlebot và bot AI nhận 200. `robots.txt` cho `Allow: /`, chỉ chặn portal, API, apply |
| Trang chi tiết tin | 200, có canonical riêng |
| `JobPosting` schema | Có ở khoảng 86% tin đang mở |
| Phân trang | `?page=2` tự canonical |
| Ngôn ngữ | NL (mặc định), EN, DE, FR; hreflang đủ nl, en, de, fr, x-default |
| Trang cho nhà tuyển dụng | `/for-employers` (bảng giá + FAQ), `/add-a-vacancy` (form, không cần tài khoản theo FAQ) |
| Mô hình doanh thu | Tin đầu miễn phí; **1 credit €20, 2 credit €35, 5 credit €85** (chưa VAT) |
| Tài khoản người tìm việc | Đăng ký (có Google sign-in), lưu tin, nhận job alert |
| Trang tự sinh | ~195 trang thành phố, 11 danh mục, trang công ty |
| `llms.txt` / `llms-full.txt` | Nội dung thật; `llms-full.txt` liệt kê toàn bộ tin và công ty, cập nhật hằng ngày. Tài sản GEO hiếm có |
| Đo lường | GTM `GTM-KTJ8LF7D` có trên trang. HTML đã gắn sẵn `data-track`: `apply_button_clicked` (kèm `data-track-job-id`, `data-track-signed-in`), `for_employer_button_clicked`, `job_seeker_button_clicked`, `google_signin_clicked`, `locked_content_clicked` |

---

## 2. Phía cung (tin và nhà tuyển dụng)

| Chỉ số | Giá trị |
|---|---|
| Tin đang hiển thị | **1.050** (106 trang phân trang; sitemap có 4.200 URL tin = 1.050 × 4 ngôn ngữ) |
| Độ mới (mẫu 80 tin đang mở) | 41 tin tháng 11-12, 23 tin tháng 10, 5 tin tháng 9, 11 tin không có ngày vì thiếu schema |
| Công ty có tin đang mở | **295**, trong đó **145 ở Hà Lan** (sitemap còn 322 trang công ty) |
| Quốc gia | **NL 338** (~32%), DE 122, US 105, FR 84, GB 58, MY 45, AT 22, BE 13, SG 12… Hà Lan có nhiều tin nhất, gần gấp 3 nước thứ hai |
| Thành phố Hà Lan nhiều tin nhất | Utrecht 62, Amsterdam 59, Rotterdam 30, Eindhoven 25, Zwolle 10, Amersfoort 8, 's-Hertogenbosch 8, Zaltbommel 8, Diemen 6, Breda 5, Nijmegen 5, Almere 5, Amstelveen 5, Assen 5, Voorburg 5 |
| Thành phố Hà Lan có ≥ 5 tin | **15**. Den Haag chỉ có 4, Groningen dưới 5 |
| Địa điểm có ≥ 5 tin (toàn site) | **37** trên 195 thành phố trong sitemap |
| Nhà tuyển dụng tiêu biểu | Booking.com, Mistral AI, Axelera AI, Copaco, Sweco, Randstad Professional, Merantix, Ciklum, Cegeka |
| Loại hình | Full-time, Part-time, Internship, Freelance, Remote (đã có bộ lọc) |

**Nhận xét:** site trên thực tế đã là job board AI quốc tế, Hà Lan là thị trường lớn nhất. 145 công ty Hà Lan đang có tin là danh sách khách hàng tiềm năng tốt nhất hiện có.

---

## 3. Phía cầu (người tìm việc)

- Không có số liệu traffic (chưa có quyền GA4/GSC).
- Không có liên kết mạng xã hội trên site; schema `Organization` không có `sameAs`.
- Đã có cơ chế giữ chân: tài khoản, lưu tin, job alert.
- **Apply bắt đăng nhập.** Trang công ty cũng có phần nội dung bị khóa ("Log in om meer functies te ontdekken").
  - Mặt tốt: mỗi lượt Apply có thể sinh ra một tài khoản, là nền cho job alert.
  - Mặt xấu: người đến từ Google for Jobs hoặc quảng cáo thường bỏ đi khi gặp tường đăng nhập.
  - Trang tin vẫn công khai và schema khai `directApply: false`, nên đây là **bài toán chuyển đổi, chưa phải lỗi SEO**. Cần đo tỷ lệ từ bấm Apply tới click sang trang công ty trước khi quyết định.
- FAQ: ứng viên có hồ sơ đầy đủ có thể gửi CV qua email tới nhà tuyển dụng.

---

## 4. Lỗi SEO kỹ thuật

| # | Lỗi | Mức | Bằng chứng | Đề xuất |
|---|---|---|---|---|
| S1 | **Tin còn mở không có `JobPosting`** nhưng vẫn `index, follow` | 🔴 | 11/80 tin đang mở (14%). Ví dụ `/en/jobs/11239-data-engineer` (Cegeka), `/en/jobs/12870-medior-data-ai-consultant`: trang 200, có nút Apply, chỉ có schema Organization/WebPage/Breadcrumb | Sửa điều kiện render JSON-LD; gỡ tin hết hạn khỏi sitemap |
| S2 | **Trang thành phố mỏng vẫn cho index** | 🔴 | `aventura-us`, `zaltbommel-nl`, `assen-nl` đều `index, follow`. 780 URL thành phố (195 × 4 ngôn ngữ), chỉ 37 địa điểm có ≥ 5 tin | Dưới 3 tin: `noindex, follow` và gỡ khỏi sitemap |
| S3 | Title và meta description của tin giống nhau ở cả 4 ngôn ngữ; mô tả bản DE chưa dịch | 🟡 | 4.200 URL tin cho 1.050 tin | Theo dõi báo cáo Duplicate trong GSC |
| S4 | URL `/pages/*` cũ trả 404 | ⚪ | `/pages/about-us`, `/pages/info-for-employers`, `/pages/add-a-vacancy` | 301 về `/about-us`, `/info-for-employers`, `/add-a-vacancy` |
| S5 | Không có `sameAs` hay link mạng xã hội | ⚪ | Schema `Organization` không có `sameAs` | Thêm sau khi lập trang LinkedIn |
| S7 | **Thân bài blog nằm trong `<iframe srcdoc>`** | 🔴 | 57/57 bài EN/NL. HTML trang chỉ có H1, đoạn mô tả và ngày | Render thân bài trực tiếp trong `<article>`; nếu cần cô lập CSS thì dùng CSS có phạm vi riêng |
| S8 | **Blog không có `BlogPosting`/`Article`**, `og:type` = `website`, không có `datePublished` trong schema, hreflang chỉ trỏ về chính nó và `x-default` | 🟡 | 57 bài | Thêm `BlogPosting` (headline, datePublished, dateModified, author, publisher); nối hreflang EN ↔ NL |
| S9 | **`JobPosting` không có `baseSalary`** | 🟡 | 0/69 tin có schema | Thêm trường lương có cấu trúc vào form, xuất `baseSalary` khớp lương hiển thị |
| S10 | `validThrough` không thống nhất | ⚪ | Tin tháng 9: ngày đăng + 3 tháng; tin từ tháng 10: + 2 tháng | Thống nhất một quy tắc, gỡ schema khi tin đóng thật |
| S11 | `llms.txt` mâu thuẫn với FAQ | ⚪ | `llms.txt`: "Employers post jobs from an employer account". FAQ `/for-employers`: "Do I need an account to post a job? No." | Sửa cho khớp; công cụ AI sẽ trích câu trong `llms.txt` |

**Rủi ro nhầm thương hiệu:** aijobs.net, ai-jobs.net và aijobs.ai có tên gần giống. Cần trang About ghi rõ pháp nhân, `sameAs`, và dùng nhất quán tên "OnlyAIJobs.eu".

---

## 5. Blog trên site

| Ngôn ngữ | Số bài | Thời gian đăng | Nội dung |
|---|---|---|---|
| EN `/en/blog` | 40 | 1 bài tháng 5; 9 bài tháng 9; 24 bài tháng 10; 5 bài tháng 11; 1 bài ngày 01/12 | (a) tin tức AI toàn cầu (KPMG, Singapore, Australia, Louisiana, Hunar.AI…), 600-1.100 từ; (b) lộ trình nghề nghiệp (AI Agent Engineer, Evaluation Engineer, Inference Engineer, Physical AI, EU AI Act Engineer), 1.300-2.200 từ; (c) bài cho người mới và người chuyển ngành (CV, phỏng vấn entry-level, portfolio, Multilingual AI Trainer) |
| NL `/blog` | 17 | 16-23/10 | Bản dịch nhóm (a) và một phần nhóm (b) |
| DE `/de/blog`, FR `/fr/blog` | 18 mỗi bên | - | Chưa kiểm tra chi tiết |

**Nhận xét:**
- Mỗi ngôn ngữ có blog riêng (`/en/blog/<slug>`, `/blog/<slug>`…), nên bài tiếng Anh đăng được ở `/en/blog/`.
- Nhịp đăng dồn cục: 24 bài trong tháng 10, sau đó chỉ 6 bài trong 5 tuần.
- Phần lớn bài tin tức nói về thị trường ngoài Hà Lan, không hỗ trợ định vị "Hà Lan trước".
- Bài tin tức mau cũ; bài lộ trình nghề nghiệp (b) và bài cho người mới (c) giữ giá trị lâu, phù hợp làm trang trụ cột.
- Không bài nào lấy từ kho nội dung local. Blog trên site và kho local đang là hai luồng chạy song song, chưa có người điều phối.

---

## 6. Kho nội dung local (chưa đăng)

| Loại | Số lượng | Ghi chú |
|---|---|---|
| Bài viết tiếng Anh | 587 | `2026/september` → `december` và `extra-2026/` (decision, local, random) |
| Bài viết tiếng Hà Lan | 100 | Bản `_dutch` của 100 bài tháng 9 |
| Bài social EN / NL | 220 / 100 | |
| Độ dài (chuẩn > 2.000 từ, không tính FAQ) | Bài EN tháng 10, 11, 12: 175/175 đạt | Tháng 9 còn 35 bài EN dưới chuẩn; 100 bài NL `_dutch` và 12 bài NL `ai-vacatures-*` tháng 10 đều ngắn |
| Ngày đăng trong file | 09/2026 → 08/2027 | Ngày đã qua mà bài chưa đăng, phải đặt lại |

**Phải sửa trước khi đăng:**
1. **CTA cho nhà tuyển dụng đã cũ:** 329 file kêu gọi gửi email tới `info@onlyaijobs.eu`, trong khi site đã có form `/add-a-vacancy`. Câu "first listing free" (262 file) vẫn đúng.
2. **5 bài ghi "the platform does not send email job alerts"**: nay đã sai, trang giá nói tin được gửi "in alerts to matching job seekers".
3. **Bài thành phố cần link tới trang thành phố thật** và chỉ nên đăng khi thành phố có ≥ 5 tin. Hiện chỉ 15 thành phố Hà Lan đạt; phần lớn bài thành phố trong kho (Deventer, Rijswijk, IJmuiden, Dwingeloo…) phải chờ.
4. **Template blog (S7/S8) phải được sửa trước** khi đăng hàng loạt.
5. [`onlyaijobs_info.md`](./onlyaijobs_info.md) còn mô tả site như tháng 9 ("không có trang chi tiết tin", "đăng tin qua email", "chưa có giá"), cần cập nhật vì mọi bài mới lấy thông tin từ file này.

---

## 7. Những gì chưa biết

| Câu hỏi | Vì sao quan trọng |
|---|---|
| Traffic, số tin đã index, hiển thị trên Google for Jobs (GA4/GSC) | Mọi KPI và ngân sách đều cần số liệu nền |
| Tin đến từ đâu: crawler, đội ngũ, hay nhà tuyển dụng tự đăng, tỷ lệ bao nhiêu | Quyết định thông điệp outreach và rủi ro pháp lý |
| Bao nhiêu nhà tuyển dụng đã mua credit | Đo kinh tế đơn vị |
| Hệ thống có lưu lượt xem và click Apply theo từng tin không (`data-track-job-id` gợi ý là có thể) | Điều kiện để gửi email báo kết quả tin cho nhà tuyển dụng |
| Tường đăng nhập trước Apply có phải quyết định sản phẩm có chủ đích không | Quyết định có A/B test được không |
| Ai đang viết blog trên site | Điều kiện để gộp hai luồng nội dung thành một lịch đăng |
| Cấu hình GA4 bên trong GTM | Chưa kiểm tra được từ bên ngoài |

---

## 8. Thứ tự khắc phục đề xuất

1. **Đo lường:** xác minh GA4 và GSC; dùng `data-track` có sẵn để cài sự kiện; đo tỷ lệ Apply → click sang trang công ty.
2. **Dev:** S1 → S7 → S8 → S2 → S4 → S11 → S9 → S10 → S5 (khoảng 4-5 ngày dev).
3. **Nội dung:** chỉ đăng thử 5-10 bài cho tới khi S7/S8 xong; sửa CTA trong kho bài; cập nhật `onlyaijobs_info.md`.
4. **Nhà tuyển dụng:** liên hệ 145 công ty Hà Lan đang có tin.

---

*OnlyAIJobs.eu · Đánh giá hiện trạng ngày 01/12/2026, dựa trên kiểm tra trực tiếp site từ bên ngoài. Số liệu traffic và doanh thu chưa có.*
