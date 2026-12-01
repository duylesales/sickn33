# OnlyAIJobs - Kế Hoạch Digital Marketing (Bản Đầy Đủ)

> **Phiên bản:** v2, cập nhật 01/12/2026 (v1 lập 27/11/2026) · **Phạm vi:** 12 tháng (12/2026 → 11/2027)
> **Bản tóm tắt:** [`digital_marketing_plan_brief.md`](./digital_marketing_plan_brief.md)
> **Nguồn dữ liệu:**
> - v1: kiểm tra trực tiếp onlyaijobs.eu ngày 27/11/2026 bằng `curl` (sitemap, trang danh sách, mẫu 40 trang tin, trang giá, `llms.txt`, `robots.txt`).
> - v2: kiểm tra lại ngày 01/12/2026. Gồm `llms-full.txt` (1.050 tin, 295 công ty), 8 sitemap, mẫu 80 trang tin đang mở, toàn bộ 57 bài blog EN/NL, trang giá, form đăng tin và các trang mới.
> - Không có quyền truy cập GA4, Search Console hay admin.
> **Tài liệu liên quan:** [`digital_marketing_plan_update_2026-12-01.md`](./digital_marketing_plan_update_2026-12-01.md) (đề xuất sáng 01/12, đã gộp vào bản này) · [`keyword_research_seo_geo_2026-12.md`](./keyword_research_seo_geo_2026-12.md) · [`seo-geo-audit-onlyaijobs-eu-2026-11-27.md`](./seo-geo-audit-onlyaijobs-eu-2026-11-27.md)
> **Tài liệu tháng 9/2026 (đã lỗi thời phần lớn, chỉ dùng lại phần từ khóa và mẫu quảng cáo):** [`implementation_plan.md`](./implementation_plan.md) · [`seo_geo_plan_onlyaijobs.md`](./seo_geo_plan_onlyaijobs.md) · [`paid_ads_plan.md`](./paid_ads_plan.md) · [`google_ads_keywords_onlyaijobs.md`](./google_ads_keywords_onlyaijobs.md) · [`google_ads_rsa_copy_onlyaijobs.md`](./google_ads_rsa_copy_onlyaijobs.md) · [`onlyaijobs_info.md`](./onlyaijobs_info.md)

---

## Bản v2 (01/12/2026) thay đổi gì

Hướng đi của v1 vẫn đúng: North Star, định vị, ngân sách Standard và lộ trình 12 tháng giữ nguyên. Kiểm tra lại site cho thấy **5 phát hiện mới làm thay đổi thứ tự việc cần làm**:

| # | Phát hiện ngày 01/12 | Vì sao quan trọng | Sửa ở |
|---|---|---|---|
| 1 | **Nút Apply bắt người tìm việc đăng nhập.** Trên trang tin, bấm Apply sẽ mở popup đăng nhập (`employee-login-required`) thay vì đưa thẳng tới trang công ty | Phễu người tìm việc ở v1 (§6.1) giả định Apply dẫn thẳng ra ngoài. Đây vừa là nguồn tạo tài khoản, vừa có thể làm rơi nhiều người ứng tuyển. Nếu ít click Apply tới công ty, nhà tuyển dụng sẽ không mua credit | §6.1, §8, §9.1 |
| 2 | **Nội dung bài blog nằm trong `<iframe srcdoc>`**, có ở cả 57/57 bài. Trang blog không có schema `Article`/`BlogPosting` (`og:type` = `website`) | Crawler AI không chạy JavaScript (GPTBot, ClaudeBot, PerplexityBot) chỉ thấy nội dung bài dưới dạng chuỗi HTML đã escape trong một thuộc tính. Google cũng không chắc gán nội dung iframe cho trang chứa nó. **Đăng thêm 600 bài lên một template như vậy là lãng phí** | §2.3 (S7, S8), §7.1, §7.3 |
| 3 | **Blog đã có bản riêng cho từng ngôn ngữ:** EN 40 bài, NL 17, DE 18, FR 18. Không bài nào lấy từ kho local | Câu hỏi §14 số 5 đã có lời giải: blog hỗ trợ `/en/blog/`. Nhưng đang có hai luồng nội dung song song và chưa ai điều phối | §7.3, §14 |
| 4 | **0/69 tin có schema mang `baseSalary`**, dù nhiều mô tả tin có ghi lương (ví dụ tin Cegeka: €4.000-€6.500) | Google for Jobs hiển thị và lọc theo lương. Đây là lợi thế minh bạch lương dễ làm nhất | §2.3 (S9), §7.1 |
| 5 | **4 lỗi của v1 (S1, S2, S4, S5) chưa được sửa:** 11/80 tin đang mở (14%) vẫn thiếu `JobPosting`; trang thành phố mỏng vẫn `index, follow`; `/pages/*` vẫn trả 404; vẫn không có `sameAs` hay link mạng xã hội | Phần dev của tháng 12 vẫn còn nguyên | §2.3, §7.1 |

**Số liệu cập nhật:**
- Số tin hiển thị: ~970 → **1.050**.
- Tin ở Hà Lan: 348 → **338** (32%).
- Công ty có tin đang mở: **295**, trong đó 145 ở Hà Lan.
- Thành phố trong sitemap: 195. **Chỉ 37 địa điểm có từ 5 tin trở lên.**

---

## Mục lục

0. [Bản v2 (01/12/2026) thay đổi gì](#bản-v2-01122026-thay-đổi-gì)
1. [Điều gì đã thay đổi so với kế hoạch tháng 9](#1-điều-gì-đã-thay-đổi-so-với-kế-hoạch-tháng-9)
2. [Hiện trạng chi tiết](#2-hiện-trạng-chi-tiết)
3. [Mục tiêu và KPI](#3-mục-tiêu-và-kpi)
4. [Định vị và thông điệp](#4-định-vị-và-thông-điệp)
5. [Đối tượng mục tiêu](#5-đối-tượng-mục-tiêu)
6. [Phễu chuyển đổi hai phía](#6-phễu-chuyển-đổi-hai-phía)
7. [Kế hoạch theo kênh](#7-kế-hoạch-theo-kênh)
8. [Tối ưu chuyển đổi (CRO)](#8-tối-ưu-chuyển-đổi-cro)
9. [Đo lường](#9-đo-lường)
10. [Ngân sách](#10-ngân-sách)
11. [Lộ trình 12 tháng](#11-lộ-trình-12-tháng)
12. [Phân vai và nhịp làm việc](#12-phân-vai-và-nhịp-làm-việc)
13. [Rủi ro](#13-rủi-ro)
14. [Câu hỏi cần chốt](#14-câu-hỏi-cần-chốt)
15. [Phụ lục: lệnh kiểm tra lại](#15-phụ-lục-lệnh-kiểm-tra-lại)

---

## 1. Điều gì đã thay đổi so với kế hoạch tháng 9

Kế hoạch tháng 9/2026 được viết khi site còn bị chặn và gần như trống. Từ đó đến nay site đã được làm lại gần như toàn bộ, nên **nguyên tắc "mua nguồn cung, chưa mua người tìm việc" và mốc chặn 120 tin không còn áp dụng nữa**.

| Hạng mục | 09/2026 | 27/11/2026 (01/12 nếu khác) |
|---|---|---|
| Googlebot vào được site | ❌ WAF chặn | ✅ 200 |
| `robots.txt` | Chặn mọi bot AI | ✅ `Allow: /`, chỉ chặn portal/API/apply |
| Số tin | 52 tin, đều đã cũ | ~970 tin hiển thị. **01/12: 1.050 tin** (106 trang; `llms-full.txt` liệt kê 1.050; sitemap có 4.200 URL tin = 1.050 × 4 ngôn ngữ) |
| Độ mới | 0 tin mới trong 30 ngày | **01/12, mẫu 80 tin đang mở:** 41 tin tháng 11-12, 23 tin tháng 10, 5 tin tháng 9 (11 tin không có ngày vì thiếu schema) |
| Công ty | ~40 | ~340 theo sitemap. **01/12: 295 công ty có tin đang mở** (`llms-full.txt`), sitemap còn 322 |
| Trang chi tiết từng tin | ❌ không có, sau đó trả 404 | ✅ 200, có canonical riêng |
| `JobPosting` schema | ❌ | ✅ có ở phần lớn tin (xem lỗi §2.3) |
| Canonical phân trang | Ép tất cả về trang 1 | ✅ `?page=2` tự canonical |
| hreflang | Thiếu `nl` | ✅ nl, en, de, fr, x-default |
| Ngôn ngữ | EN + NL | **NL (mặc định), EN, DE, FR** |
| Trang cho nhà tuyển dụng | Trang trắng | ✅ `/for-employers` (bảng giá), `/add-a-vacancy` (form) |
| Mô hình doanh thu | Chưa có | ✅ Tin đầu miễn phí, **1 credit €20, 2 credit €35, 5 credit €85** (chưa VAT) |
| Tài khoản người tìm việc | Không có | ✅ Đăng ký, lưu tin, nhận job alert |
| Trang thành phố / danh mục / công ty | Không có | ✅ ~200 thành phố, 11 danh mục, ~340 trang công ty |
| `llms.txt` | Trả trang admin | ✅ Nội dung thật |
| Blog | 0 bài | ~17 bài ở `/blog`. **01/12: mỗi ngôn ngữ có blog riêng: EN 40, NL 17, DE 18, FR 18** (xem §2.4) |
| Ứng tuyển | Không có | **01/12: bấm Apply phải đăng nhập tài khoản người tìm việc** (có Google sign-in). FAQ: ứng viên có hồ sơ đầy đủ có thể gửi CV qua email tới nhà tuyển dụng |
| Đo lường | Không thấy | GTM `GTM-KTJ8LF7D` có trên trang. **01/12: site đã gắn sẵn thuộc tính `data-track`**: `apply_button_clicked`, `for_employer_button_clicked`, `job_seeker_button_clicked`, `google_signin_clicked`, `locked_content_clicked`. Cấu hình GA4 bên trong vẫn chưa kiểm tra được |

**Kết luận:** OnlyAIJobs đã chuyển từ bài toán *"sửa kỹ thuật và kiếm tin"* sang bài toán *"kéo người dùng về và biến nhà tuyển dụng miễn phí thành khách trả tiền"*. Kế hoạch này được viết cho bài toán thứ hai.

> **Cần cập nhật [`onlyaijobs_info.md`](./onlyaijobs_info.md):** file này vẫn mô tả site như hồi tháng 9, ví dụ "không có trang chi tiết tin", "đăng tin qua email", "chưa có giá". Mọi bài viết mới đều lấy thông tin từ file này, nên cần sửa nó trước khi viết hoặc đăng thêm nội dung.

---

## 2. Hiện trạng chi tiết

### 2.1 Phía cung (tin và nhà tuyển dụng)

| Chỉ số | Giá trị | Ghi chú |
|---|---|---|
| Tin đang hiển thị | **1.050** (01/12) | ~970 ngày 27/11. Đếm từ `llms-full.txt` và phân trang `/jobs` |
| Công ty | **295 có tin đang mở** (01/12), trong đó **145 ở Hà Lan** | Sitemap: 1.288 URL ÷ 4 = 322. Bản đề xuất sáng 01/12 ghi 530 công ty theo trang `/companies`, có thể gồm cả công ty không còn tin. Cần đối chiếu trong admin |
| Quốc gia | `llms-full.txt` ngày 01/12 (1.050 tin): **NL 338**, DE 122, US 105, FR 84, GB 58, MY 45, AT 22, BE 13, SG 12… | Hà Lan **khoảng 1/3**, nhưng vẫn là nước có nhiều tin nhất, gần gấp 3 nước thứ hai. Site trên thực tế đã là job board quốc tế |
| Thành phố Hà Lan nhiều tin nhất (01/12) | Utrecht 62, Amsterdam 59, Rotterdam 30, Eindhoven 25, Zwolle 10, Amersfoort 8, 's-Hertogenbosch 8, Zaltbommel 8, Diemen 6, Breda 5, Nijmegen 5, Almere 5, Amstelveen 5, Assen 5, Voorburg 5 | **Chỉ 15 thành phố Hà Lan đạt ngưỡng 5 tin** để viết bài thành phố hoặc chạy quảng cáo theo vùng (§2.4, §7.3). Den Haag chỉ có 4, Groningen chưa tới 5 |
| Thành phố | 195 trang thành phố (780 URL) | Trên toàn site, chỉ 37 địa điểm có ≥ 5 tin. Phần lớn trang thành phố là trang mỏng (S2) |
| Nhà tuyển dụng tiêu biểu (thấy trong mẫu) | Booking.com, Mistral AI, Axelera AI, Copaco, Sweco, Randstad Professional, Merantix, Ciklum | Dùng làm bằng chứng xã hội trong nội dung |
| Loại hình | Full-time, Part-time, Internship, Freelance, Remote | Bộ lọc đã có |

**Chưa biết:** bao nhiêu tin do nhà tuyển dụng tự đăng, bao nhiêu do crawler hoặc đội ngũ tự thu thập. Con số này quyết định chiến lược bán hàng. Nếu phần lớn tin được thu thập, thì "340 công ty" không phải 340 khách hàng mà là **340 khách hàng tiềm năng đã có sẵn trang công ty trên site**. Đó là danh sách outreach tốt nhất hiện có (§7.6).

### 2.2 Phía cầu (người tìm việc)

- Không có số liệu traffic vì không có quyền truy cập GA4. **Việc đầu tiên của tháng 12 là lấy số liệu nền.**
- Chưa tìm thấy liên kết mạng xã hội trên site, và schema `Organization` không có trường `sameAs` (kiểm tra lại 01/12: vẫn chưa có).
- Đã có cơ chế giữ chân người dùng: tài khoản, lưu tin và job alert.
- **Mới (01/12): Apply phải đăng nhập.** Người tìm việc chưa đăng nhập bấm Apply sẽ thấy popup đăng nhập. Trang công ty cũng có phần nội dung bị khóa ("Log in om meer functies te ontdekken").
  - **Mặt tốt:** mỗi lượt Apply có thể sinh ra một tài khoản, và tài khoản là nền cho job alert.
  - **Mặt xấu:** người tìm việc đến từ Google for Jobs hoặc quảng cáo thường bỏ đi khi gặp tường đăng nhập. Nhà tuyển dụng sẽ thấy ít click tới trang của họ, và đó chính là lý do để họ mua credit.
  - Trang tin vẫn công khai và schema đã khai `directApply: false`, nên đây chủ yếu là **bài toán chuyển đổi, chưa phải lỗi SEO**. Cần đo trước khi quyết định (§8).

### 2.3 Lỗi SEO còn lại (phát hiện 27/11/2026, kiểm tra lại 01/12/2026)

| # | Lỗi | Mức | Trạng thái 01/12 | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|
| S1 | **Tin còn mở không có `JobPosting` schema** nhưng vẫn để `index, follow` | 🔴 | ❌ Chưa sửa. **11/80 tin đang mở (14%)** | 27/11: 13/78. 01/12, ví dụ `/en/jobs/11239-data-engineer` (Cegeka) và `/en/jobs/12870-medior-data-ai-consultant`: trang 200, có nút Apply, chỉ có schema Organization/WebPage/Breadcrumb. Phần lớn là tin tháng 9-10, nhưng có cả tin cuối tháng 10 | Sửa điều kiện render JSON-LD. Gỡ tin hết hạn khỏi sitemap |
| S2 | **Trang thành phố mỏng vẫn cho index** | 🟡→🔴 | ❌ Chưa sửa | `aventura-us`, `zaltbommel-nl`, `assen-nl` đều `index, follow`. 195 thành phố × 4 ngôn ngữ = 780 URL, nhưng **chỉ 37 địa điểm có ≥ 5 tin** | Dưới 3 tin thì `noindex, follow` và gỡ khỏi sitemap. Nâng mức vì tỷ lệ trang mỏng cao hơn ước tính ở v1 |
| S3 | **Title và meta description của tin giống nhau ở cả 4 ngôn ngữ; mô tả bản DE chưa dịch** | 🟡 | Chưa kiểm tra lại | Sitemap có 4.200 URL tin cho 1.050 tin. Chi tiết ở audit 27/11 §F2 | Theo dõi báo cáo "Duplicate" trong GSC. Nếu tăng, cho bản dịch của trang tin canonical về bản gốc |
| S4 | **URL `/pages/*` cũ trả 404** | ⚪ | ❌ Chưa sửa | `/pages/about-us`, `/pages/info-for-employers`, `/pages/add-a-vacancy` vẫn trả 404, không chuyển hướng | Chuyển hướng 301 về `/about-us`, `/info-for-employers`, `/add-a-vacancy` |
| S5 | Không có `sameAs` hay liên kết mạng xã hội | ⚪ | ❌ Chưa có | Schema `Organization` không có `sameAs`; trang chủ không có link LinkedIn/Instagram | Thêm sau khi lập trang LinkedIn (§7.5) |
| S6 | Blog ít bài | 🟡 | Đã khác | EN 40, NL 17, DE 18, FR 18 (§2.4) | Xem §7.3 |
| **S7** | **Nội dung bài blog nằm trong `<iframe srcdoc>`** | 🔴 | **Mới** | Cả 57/57 bài EN/NL. HTML của trang chỉ có H1, đoạn mô tả và ngày; thân bài là chuỗi HTML đã escape trong thuộc tính `srcdoc` | Render thân bài trực tiếp trong HTML của trang (thẻ `<article>`). **Đây là điều kiện để đăng kho bài local** (§7.3). Nếu dùng iframe để cô lập CSS, có thể thay bằng CSS có phạm vi riêng |
| **S8** | **Bài blog không có schema `Article`/`BlogPosting`**, `og:type` = `website`, không có `datePublished` trong schema. hreflang của bài chỉ trỏ về chính nó và `x-default`, không nối các bản dịch với nhau | 🟡 | **Mới** | Kiểm tra 57 bài | Thêm `BlogPosting` (headline, datePublished, dateModified, author, publisher). Nối hreflang giữa bản EN và bản NL của cùng một bài |
| **S9** | **Schema `JobPosting` không có `baseSalary`** | 🟡 | **Mới** | 0/69 tin có schema mang `baseSalary`, dù nhiều mô tả có ghi lương | Thêm trường lương có cấu trúc vào form đăng tin (không bắt buộc) và xuất ra `baseSalary`. Google yêu cầu lương trong schema khớp với lương hiển thị |
| **S10** | **`validThrough` không thống nhất** | ⚪ | **Mới** | Tin đăng tháng 9: ngày đăng + 3 tháng (ví dụ 23/09 → 24/12). Tin từ tháng 10: ngày đăng + 2 tháng | Thống nhất một quy tắc, và gỡ schema khi tin đóng thật |
| **S11** | **`llms.txt` mâu thuẫn với FAQ** | ⚪ | **Mới** | `llms.txt`: "Employers post jobs from an employer account". FAQ trên `/for-employers`: "Do I need an account to post a job? No." | Sửa một trong hai cho khớp. Công cụ AI sẽ trích dẫn câu trong `llms.txt` |

### 2.4 Kho nội dung có sẵn (local, chưa đăng)

| Loại | Số lượng | Ghi chú |
|---|---|---|
| Bài viết tiếng Anh | **587** | Thư mục `2026/september` → `december` và `extra-2026/` (decision, local, random) |
| Bài viết tiếng Hà Lan | **100** | Bản `_dutch` của 100 bài tháng 9 |
| Bài social tiếng Anh | 220 | Ứng với bài tháng 9, 10, 11 |
| Bài social tiếng Hà Lan | 100 | |
| Ngày đăng dự kiến trong file | 09/2026 → 08/2027 | Ngày đã qua mà bài chưa đăng, **phải đặt lại ngày** |
| Độ dài (chuẩn nội bộ > 2.000 từ, không tính FAQ) | Ngày 01/12: bài EN tháng 10, 11, 12 đạt 175/175 | Tháng 9 còn 35 bài EN dưới chuẩn. 100 bài NL `_dutch` và 12 bài NL `ai-vacatures-*` tháng 10 đều ngắn |

**Blog đang chạy trên site (01/12/2026), tách biệt với kho local:**

| Ngôn ngữ | Số bài | Thời gian đăng | Nội dung |
|---|---|---|---|
| EN `/en/blog` | 40 | 1 bài tháng 5; 9 bài tháng 9; 24 bài tháng 10; 5 bài tháng 11; 1 bài ngày 01/12 | 3 loại: (a) tin tức AI toàn cầu (KPMG, Singapore, Australia, Louisiana, Hunar.AI…), khoảng 600-1.100 từ; (b) lộ trình nghề nghiệp (AI Agent Engineer, Evaluation Engineer, Inference Engineer, Physical AI, EU AI Act Engineer), 1.300-2.200 từ; (c) bài cho người mới và người chuyển ngành (CV, phỏng vấn entry-level, portfolio, Multilingual AI Trainer) |
| NL `/blog` | 17 | 16-23/10 | Bản dịch của nhóm (a) và một phần nhóm (b) |
| DE `/de/blog`, FR `/fr/blog` | 18 mỗi bên | - | Chưa kiểm tra chi tiết |

**Nhận xét:**
- Nhịp đăng dồn cục: 24 bài trong tháng 10, sau đó chỉ 6 bài trong 5 tuần.
- Phần lớn bài tin tức nói về thị trường ngoài Hà Lan, nên không hỗ trợ định vị "Hà Lan trước" (§4.1).
- Bài tin tức mau cũ, trong khi bài lộ trình nghề nghiệp giữ giá trị lâu. Nên ưu tiên nhóm (b) và (c), và dùng chúng làm trang trụ cột (§7.3).

**4 vấn đề phải sửa trước khi đăng:**

1. **CTA cho nhà tuyển dụng đã cũ.** 329 file kêu gọi gửi email tới `info@onlyaijobs.eu`. Nay site đã có form `/add-a-vacancy`, và FAQ ghi rõ không cần tài khoản. Nên đổi CTA sang link form, vì click vào form đo được còn email thì không. Câu "first listing free" có trong 262 file và vẫn đúng.
2. **5 bài ghi "the platform does not send email job alerts".** Điều này nay đã sai, vì trang giá nói tin được gửi "in alerts to matching job seekers". Cần viết lại thành CTA "Set up a job alert".
3. **Bài về thành phố cần link tới trang thành phố thật** (ví dụ `/jobs/city/eindhoven-nl`).
   - Chỉ đăng bài về thành phố khi thành phố đó có ít nhất 5 tin đang mở. Nếu không, người đọc bấm vào sẽ thấy trang trống.
   - Ngày 01/12, chỉ 15 thành phố Hà Lan đạt ngưỡng này (§2.1). Phần lớn bài thành phố trong kho (Deventer, Rijswijk, IJmuiden, Dwingeloo…) phải chờ, hoặc link về trang tỉnh/vùng khi site có loại trang đó.
4. **(Mới, 01/12) Phải sửa template blog trước (S7).** Khi thân bài còn nằm trong iframe, đăng thêm bài không mang lại nhiều giá trị SEO/GEO. Chỉ đăng thử 5-10 bài cho tới khi dev sửa xong.

---

## 3. Mục tiêu và KPI

### 3.1 North Star

**Số nhà tuyển dụng trả phí mỗi tháng.** Đây là chỉ số duy nhất cho thấy cả hai phía cùng vận hành: nhà tuyển dụng chỉ mua credit thứ hai khi tin đầu tiên mang về ứng viên, và ứng viên chỉ đến khi có người tìm việc thật dùng site.

### 3.2 KPI theo quý (đề xuất, cần hiệu chỉnh sau khi có số liệu GA4 tháng 12)

| Chỉ số | Nền (11/2026) | Q1 (T3/2027) | Q2 (T6) | Q3 (T9) | Q4 (T11) |
|---|---|---|---|---|---|
| Tin đang hiển thị | ~970 (01/12: 1.050) | 1.200 | 1.500 | 1.800 | 2.000 |
| Số tin ở Hà Lan | 348 (01/12: 338, ~32%) | 450 | 600 | 750 | 900 |
| Thành phố Hà Lan có ≥ 5 tin (mới) | 15 (01/12) | 20 | 25 | 30 | 35 |
| Tỷ lệ tin đang mở có `JobPosting` (mới) | ~86% (01/12) | ≥ 99% | ≥ 99% | ≥ 99% | ≥ 99% |
| Tin mới do nhà tuyển dụng tự đăng/tháng | ? | 40 | 80 | 120 | 160 |
| Nhà tuyển dụng trả phí (lũy kế) | ? | 25 | 60 | 100 | 150 |
| Doanh thu credit/tháng | ? | €500 | €1.200 | €2.000 | €3.000 |
| Tỷ lệ nhà tuyển dụng đăng lại (≥ 2 tin) | ? | 15% | 25% | 30% | 35% |
| Phiên organic/tháng | ? | nền × 2 | nền × 3 | nền × 4 | nền × 5 |
| Người đăng ký job alert (lũy kế) | ? | 400 | 1.200 | 2.000 | 3.000 |
| Click "Apply" ra trang công ty/tháng | ? | 1.500 | 3.000 | 4.500 | 6.000 |
| Bài blog đã đăng (lũy kế, mọi ngôn ngữ) | 17 (01/12: EN 40 + NL 17) | 150 | 300 | 450 | 600 |
| Tỷ lệ URL tin được index (GSC) | ? | ≥ 60% | ≥ 70% | ≥ 75% | ≥ 80% |
| Hiển thị trong Google for Jobs (GSC, mục Job postings) | ? | đặt nền | +50% | +100% | +150% |

> Ô "?" là số liệu chưa có. Phải lấy từ GA4, GSC và admin trong tuần đầu tháng 12, rồi điều chỉnh lại cả bảng. Các mục tiêu trên là đề xuất, chưa dựa trên số liệu traffic thật.

### 3.3 Kinh tế đơn vị (giả định để kiểm soát chi quảng cáo)

- Giá trung bình một credit: €17-20 (gói 5 credit là €17/credit).
- **Giả định ban đầu:** một nhà tuyển dụng trả phí mua trung bình 3-4 credit trong năm đầu, tương đương €60-80 doanh thu.
- **Trần chi phí để có một nhà tuyển dụng trả phí: €60.** Vượt trần này thì dừng tăng ngân sách và sửa phễu trước (landing page, form, email onboarding).
- **Trần chi phí để có một tin miễn phí đầu tiên: €25.** Mức này chấp nhận được vì tin miễn phí vừa làm đầy kho tin vừa là bước đầu của phễu trả phí.
- Thay giả định bằng số thật sau 3 tháng, khi đã biết tỷ lệ chuyển từ tin miễn phí sang mua credit.

---

## 4. Định vị và thông điệp

### 4.1 Quyết định định vị (cập nhật)

Tháng 9 khuyến nghị chọn "việc làm AI theo vùng tại Hà Lan" (phương án B). Nay site đã có tin ở khoảng 10 nước và 4 ngôn ngữ, nên đề xuất điều chỉnh thành:

> **Sản phẩm là job board AI châu Âu. Marketing có trả tiền tập trung vào Hà Lan.**

| | Hà Lan (thị trường chính) | Đức, Pháp, các nước khác |
|---|---|---|
| Ngôn ngữ nội dung | NL + EN | Để giao diện DE/FR tự phục vụ |
| SEO | Chủ động: blog, trang thành phố, trang danh mục | Thụ động: trang tin, trang thành phố tự sinh |
| Quảng cáo | ✅ | ❌ cho tới khi Hà Lan đạt KPI Q2 |
| Outreach nhà tuyển dụng | ✅ | Chỉ với công ty đã có tin |
| Lý do | Nước có nhiều tin nhất (01/12: 338/1.050, gần gấp 3 lần nước thứ hai); câu chuyện gốc (Brabant → Randstad); có sẵn 687 bài về thị trường Hà Lan | Ngân sách nhỏ không đủ để thắng ở nhiều thị trường cùng lúc |

### 4.2 Positioning statement

> **Dành cho** kỹ sư AI, data scientist và sinh viên ngành AI tại Hà Lan,
> **OnlyAIJobs là** job board chỉ đăng việc làm AI, ML và Data, hiển thị từng tin trên bản đồ ở đúng địa chỉ,
> **khác với** LinkedIn và Indeed, nơi bạn phải lọc qua hàng nghìn tin IT chung chung và công ty trả nhiều tiền hơn thì hiện lên trước,
> **bởi vì** không ai nên phải chuyển nhà ra Randstad chỉ vì không biết có công ty AI tốt ngay gần mình.

### 4.3 Thông điệp theo phía

| Phía | Thông điệp chính | Bằng chứng dùng được |
|---|---|---|
| Người tìm việc | *"Alle AI-vacatures op de kaart, dicht bij huis."* / *"Every AI job, on the map, near you."* | 1.050 tin, ~300 công ty đang tuyển (01/12), tên công ty thật (Booking.com, Mistral AI, Axelera AI…), bản đồ theo địa chỉ, miễn phí |
| Nhà tuyển dụng | *"Je eerste AI-vacature is gratis. Alleen AI-talent, geen ruis."* | Tin đầu miễn phí; sau đó €20/tin; tin được tối ưu SEO và GEO; được gửi qua job alert tới đúng người |
| Tổ chức vùng | *"Houd AI-talent in de regio."* | Câu chuyện gốc về Brabant; dữ liệu tin theo thành phố |

### 4.4 Tagline để A/B test

1. 🇳🇱 *Werk in AI, dicht bij huis.*
2. 🇳🇱 *Je hoeft niet naar de Randstad.*
3. 🇬🇧 *AI jobs, mapped to the street.*
4. 🇬🇧 *Only AI jobs. Nothing else.*

### 4.5 Quy tắc giọng văn (giữ từ `onlyaijobs_info.md` §6)

- Thực tế, cụ thể theo địa danh. Không nói quá về quy mô ("hàng chục nghìn việc làm").
- Không bịa số liệu thị trường. Có nguồn và ngày thì nêu, không có thì bỏ.
- Bản tiếng Hà Lan phải viết lại cho người Hà Lan, không dịch từng chữ.
- Không dùng em dash trong bài viết.

---

## 5. Đối tượng mục tiêu

| Persona | Mô tả | Nỗi đau | Kênh chính | CTA |
|---|---|---|---|---|
| **A. Sinh viên, mới tốt nghiệp** | Ngành AI/Data/Econometrics tại TU/e, TU Delft, UvA, Tilburg/JADS, Fontys | Không biết công ty AI nào ở gần, tưởng phải lên Amsterdam | Instagram, TikTok, career service của trường, study association | Tìm Internship hoặc stage trên bản đồ; đăng ký job alert |
| **B. Kỹ sư AI/ML có kinh nghiệm** | 3-10 năm, đang cân nhắc đổi việc | LinkedIn nhiều recruiter spam, tin không liên quan | Google (SEO), LinkedIn, newsletter | Job alert theo danh mục và thành phố |
| **C. Hiring manager, recruiter** | SME và scale-up tuyển 1-10 vị trí AI/năm | Indeed/LinkedIn đắt, nhận nhiều hồ sơ không phù hợp | Google Ads, LinkedIn ABM, email trực tiếp | Đăng tin đầu miễn phí → mua credit |
| **D. Tổ chức vùng** | Brainport Eindhoven, các tỉnh, gemeente, science park, hogeschool | Nhân tài trẻ rời khỏi vùng | Gặp trực tiếp, PR địa phương | Hợp tác: trang vùng, báo cáo dữ liệu |
| **E. Người chuyển ngành sang AI** (mới, v2) | Dịch giả, giáo viên, nhân viên văn phòng, kỹ sư ngành khác muốn vào AI | Không biết bắt đầu từ đâu, CV không có kinh nghiệm AI | SEO (bài hướng dẫn), LinkedIn | Bài hướng dẫn → job alert cho tin Internship, Freelance, Junior |

**Ưu tiên ngân sách:**
- C trước, vì mang doanh thu.
- B sau, vì nuôi traffic cho C.
- A theo mùa: tháng 1-3 tìm stage, tháng 6-9 mùa tốt nghiệp.
- D bằng thời gian, không bằng tiền.
- **E chỉ bằng nội dung, chưa chi tiền quảng cáo.** Blog trên site đã nhắm nhóm này (bài CV, phỏng vấn entry-level, Multilingual AI Trainer), nhưng số tin Junior/Internship ở Hà Lan còn ít.

---

## 6. Phễu chuyển đổi hai phía

### 6.1 Người tìm việc

| Bước | Hành vi | Kênh kéo về | Chỉ số |
|---|---|---|---|
| Nhận biết | Tìm "AI vacatures Eindhoven" hoặc thấy tin trong Google for Jobs | SEO, Google for Jobs, social, Meta | Lượt hiển thị, phiên mới |
| Cân nhắc | Xem danh sách, bản đồ, lọc theo thành phố/danh mục | Trang danh mục, thành phố | `filter_used`, số trang/phiên |
| Chuyển đổi 1 | Bấm Apply (đã có `data-track="apply_button_clicked"`) | Trang tin | `apply_click` |
| Chuyển đổi 2 (**v2: bắt buộc trước khi ứng tuyển**) | Đăng nhập hoặc tạo tài khoản (Google hoặc email) | Popup đăng nhập khi bấm Apply | `google_signin_clicked`, `job_alert_signup` |
| Chuyển đổi 3 | Được chuyển tới trang công ty, hoặc gửi CV qua email | Sau khi đăng nhập | `job_outbound_click` |
| Chuyển đổi 4 | Lưu tin, đăng ký job alert | Banner job alert trên trang danh sách và trang tin | `job_alert_signup`, `job_saved` |
| Quay lại | Mở email job alert, quay lại site | Email | Tỷ lệ mở, phiên từ email |

> **Điểm cần đo đầu tiên (v2):** tỷ lệ từ `apply_click` sang `job_outbound_click`. Nếu dưới khoảng 40-50%, tường đăng nhập đang làm rơi phần lớn ứng viên. Khi đó nên thử phương án ở §8. Ngưỡng này là giả định để ra quyết định, chưa phải số liệu ngành.

### 6.2 Nhà tuyển dụng

| Bước | Hành vi | Kênh kéo về | Chỉ số |
|---|---|---|---|
| Nhận biết | Thấy quảng cáo hoặc nhận email; thấy công ty mình đã có trang trên site | Google Ads, LinkedIn, outreach | Click, tỷ lệ trả lời email |
| Cân nhắc | Đọc `/for-employers` (bảng giá + FAQ) | Landing page | Thời gian trên trang |
| Chuyển đổi 1 | Gửi tin đầu miễn phí qua `/add-a-vacancy` | Form | `vacancy_submitted` |
| Chuyển đổi 2 | Tạo tài khoản, mua credit | Employer portal | `credit_purchase` (kèm giá trị €) |
| Giữ chân | Đăng tin thứ 2, thứ 3 | Email báo kết quả: "tin của bạn có X lượt xem, Y click Apply" | Tỷ lệ đăng lại |

> **Đòn bẩy lớn nhất của phía nhà tuyển dụng là email báo kết quả tin.** Nhà tuyển dụng chỉ mua credit khi thấy tin miễn phí có hiệu quả. Một email tự động sau 7 ngày, ghi số lượt xem và số click Apply, cùng link mua credit, có thể quan trọng hơn mọi chiến dịch quảng cáo. Cần đội dev xác nhận site có lưu số liệu lượt xem và click theo từng tin không.

---

## 7. Kế hoạch theo kênh

### 7.1 SEO kỹ thuật 🥇 (tháng 12, việc của dev)

| Ưu tiên | Việc | Lỗi | Công sức ước tính |
|---|---|---|---|
| 0 | Xác minh GSC cho domain, nộp `index-sitemap.xml`, theo dõi báo cáo Job postings và báo cáo Duplicate (việc của marketing, làm song song với dev) | S3 | 1 giờ |
| 1 | Sửa điều kiện render `JobPosting` cho ~14% tin còn mở đang thiếu schema (01/12: 11/80); gỡ tin hết hạn và tin đã xóa khỏi sitemap. Toàn bộ danh sách lỗi template ở [`seo-geo-audit-onlyaijobs-eu-2026-11-27.md`](./seo-geo-audit-onlyaijobs-eu-2026-11-27.md) §J | S1 | 0,5-1 ngày |
| **2 (v2)** | **Đưa thân bài blog ra khỏi `<iframe srcdoc>`, render thẳng trong HTML trang** | S7 | 0,5-1 ngày |
| **3 (v2)** | Thêm schema `BlogPosting`, `og:type=article` và hreflang nối các bản dịch của cùng một bài | S8 | 0,5 ngày |
| 4 | Ngưỡng index cho trang thành phố và danh mục: dưới 3 tin thì `noindex, follow` và gỡ khỏi sitemap | S2 | 0,5 ngày |
| 5 | Chuyển hướng 301 cho `/pages/*` cũ | S4 | 1 giờ |
| 6 (v2) | Sửa câu về tài khoản trong `llms.txt` cho khớp FAQ | S11 | 15 phút |
| 7 (v2) | Thêm trường lương (min, max, đơn vị) vào form đăng tin và xuất `baseSalary` | S9 | 1 ngày |
| 8 | Thống nhất `validThrough` (đang lẫn +2 và +3 tháng), không để ngày đó lùi về quá khứ khi tin còn mở | S10 | Kiểm tra + 1 giờ |
| 9 | Thêm `sameAs` vào schema `Organization` sau khi có trang LinkedIn | S5 | 15 phút |

**Thứ tự cho dev trong tháng 12 (v2):** S1 → S7 → S8 → S2 → S4 → S11 → S9 → S10 → S5 (đúng thứ tự bảng trên). Lý do: S1 ảnh hưởng tới Google for Jobs, nguồn traffic lớn nhất của job board. S7 và S8 chặn toàn bộ kế hoạch nội dung. Tổng công sức khoảng 4-5 ngày dev, khớp với ước tính "~5 ngày tháng 12" ở §12.

### 7.2 SEO trang tự sinh (programmatic) 🥇

Site đã có 3 loại trang tự sinh. Việc cần làm là **làm dày** các trang này, không phải tạo thêm.

| Loại trang | Hiện có | Cần thêm |
|---|---|---|
| `/jobs/city/<city>` | Danh sách tin | Đoạn giới thiệu 80-150 từ cho 20 thành phố Hà Lan có nhiều tin nhất (công ty AI tiêu biểu, ngành mạnh, khoảng cách tới ga tàu). Lấy ý từ bài city trong kho có sẵn |
| `/jobs/category/<category>` | Danh sách tin | Đoạn mô tả vai trò, kỹ năng thường gặp, link tới bài hướng dẫn nghề nghiệp tương ứng |
| `/companies/<company>` | Mô tả công ty và tin | Nút "Is this your company? Claim your profile and post your first job free" dẫn tới form. Đây là landing page outreach có sẵn cho ~300 công ty đang có tin |

**Từ khóa:**
- **v2:** dùng [`keyword_research_seo_geo_2026-12.md`](./keyword_research_seo_geo_2026-12.md) làm nguồn chính.
- Ưu tiên cụm tiếng Hà Lan theo mẫu `ai vacatures <stad>`, `machine learning vacature <stad>`, `afstudeerstage ai`.
- **Thêm `data engineer vacature <stad>`:** Data Engineer là vai trò có nhiều tin nhất ở Hà Lan, nhưng site chưa có trang riêng cho vai trò này.
- **Hạ ưu tiên `data scientist vacature`:** chỉ có vài tin.
- Chạy Keyword Planner bằng file seed để thay các ô volume còn ghi `TBD`.
- [`google_ads_keywords_onlyaijobs.md`](./google_ads_keywords_onlyaijobs.md) và [`extra-keywords.md`](./extra-keywords.md) chỉ dùng tham khảo.

**Trang tự sinh mới nên có (v2):**
- Trang vai trò `Data Engineer`, vì 11 danh mục hiện có không có mục này.
- Trang tỉnh/vùng (Noord-Brabant, Zuid-Holland, Limburg…), vì autocomplete có gợi ý theo tỉnh. Trang tỉnh còn gom được tin của các thành phố nhỏ, nên không còn là trang mỏng.

### 7.3 Nội dung / Blog 🥇

**Mục tiêu:** đăng khoảng 600 bài trong 12 tháng từ kho 687 bài có sẵn, có kiểm soát chất lượng.

**v2: gộp hai luồng nội dung thành một.** Hiện có hai luồng chạy độc lập: blog trên site do một người khác viết (tin tức, lộ trình nghề nghiệp) và kho local (bài thành phố, quyết định nghề nghiệp, bài cho nhà tuyển dụng). Đề xuất phân vai như sau:

| Vai trò | Lấy từ | Link tới |
|---|---|---|
| **Trang trụ cột (pillar)** | Bài lộ trình nghề nghiệp đang có trên site (AI Agent Engineer, Evaluation, Inference, Physical AI, EU AI Act) | `/jobs/category/<cat>` tương ứng |
| **Bài vệ tinh** | Kho local: bài nghề nghiệp, bài thành phố, bài quyết định | Trang trụ cột và `/jobs/city/<city>` |
| **Bài cho nhà tuyển dụng** | Kho local (bài 41-50 tháng 11 và tháng 12) | `/for-employers`, `/add-a-vacancy` |
| **Tin tức** | Giảm xuống tối đa 1-2 bài/tuần, và phải có góc nhìn Hà Lan hoặc EU | Trang danh sách |

**Quy tắc:**
- Trước khi đăng một bài local, kiểm tra xem site đã có bài cùng chủ đề chưa, để hai bài không tranh từ khóa của nhau.
- Một người giữ lịch đăng chung cho cả hai luồng.

**Nhịp đăng:**

| Giai đoạn | Nhịp | Lý do |
|---|---|---|
| Tháng 12 (v2) | **Chỉ 5-10 bài thử nghiệm cho tới khi sửa xong S7/S8.** Sau đó 1 bài/ngày | Không đổ nội dung lên một template crawler AI khó đọc. Theo dõi tỷ lệ index trước khi tăng |
| T1-T3/2027 | 1-2 bài/ngày (~40-50 bài/tháng) | Chỉ tăng nếu ≥ 50% bài tháng 12 đã được index sau 6 tuần |
| T4-T11/2027 | ~50 bài/tháng | Đều đặn, không đăng dồn hàng loạt |

> **Vì sao không đăng hết 687 bài trong một tháng:** Google xem việc đăng hàng loạt nội dung trên quy mô lớn, giá trị thấp là spam (chính sách "scaled content abuse"). Nhịp đều, mỗi bài gắn với trang có tin thật, an toàn hơn và cho phép đo được bài nào thực sự đem lại traffic.

**Thứ tự ưu tiên khi chọn bài:**
1. **Bài cho nhà tuyển dụng (Persona C)**, ví dụ các bài 41-50 tháng 11 và 41-50 tháng 12: liên quan trực tiếp tới doanh thu.
2. **Bài thành phố Hà Lan** có ít nhất 5 tin đang mở: link chéo với `/jobs/city/<city>`.
3. **Bài nghề nghiệp theo danh mục** (MLOps, data engineer, computer vision…): link với `/jobs/category/<cat>`.
4. **Bài Decision và Local** (`extra-2026/`): dùng để mở rộng nội dung.
5. **Bài thành phố ngoài Hà Lan** (Lisbon, Munich…): đăng sau cùng, phù hợp với định vị §4.1.

**Checklist trước khi đăng mỗi bài:**
- [ ] Đổi CTA email `info@onlyaijobs.eu` thành link `/add-a-vacancy` (bài cho nhà tuyển dụng) hoặc link job alert (bài cho người tìm việc)
- [ ] Sửa câu "does not send email job alerts" (5 file)
- [ ] Đặt lại `datePublished` theo ngày đăng thật
- [ ] Link nội bộ tới ít nhất 1 trang thành phố hoặc danh mục đang có tin
- [ ] Kiểm tra lại các con số và mốc pháp lý (thuế, 30%-regeling, AI Act) nếu bài viết đã lâu
- [ ] Không có em dash
- [ ] (v2) Thân bài > 2.000 từ không tính FAQ; từ khóa chính có trong Title, H1 và headline
- [ ] (v2) Không trùng chủ đề với bài đã có trên `/en/blog` hoặc `/blog`
- [ ] (v2) Bài nói về việc làm cho người tìm việc: nhắc rằng Apply cần tài khoản miễn phí, để người đọc không bất ngờ

**Kỹ thuật (đã trả lời 01/12):** blog có bài riêng cho từng ngôn ngữ (`/en/blog/<slug>`, `/blog/<slug>`, `/de/blog/`, `/fr/blog/`), nên 587 bài tiếng Anh đăng được ở `/en/blog/`. Còn thiếu hreflang nối các bản dịch (S8).

**Nội dung dữ liệu riêng (nam châm backlink, mỗi quý 1 lần):**
- **"OnlyAIJobs AI Jobs Index - Nederland Q1 2027":** số tin AI theo thành phố, theo danh mục, tỷ lệ remote/hybrid, các công ty tuyển nhiều nhất. Tất cả lấy từ chính dữ liệu của site, nên đây là dữ liệu không ai khác có.
- Dùng cho PR (§7.7), bài LinkedIn và gửi tổ chức vùng.

### 7.4 GEO / tìm kiếm bằng AI 🥈

- `llms.txt` đã có và viết tốt, có link tới trang giá và `/info-for-employers`.
  - Bổ sung: link form `/add-a-vacancy` và 5-10 trang thành phố lớn nhất (Utrecht, Amsterdam, Rotterdam, Eindhoven, Zwolle).
  - Sửa câu về tài khoản nhà tuyển dụng (S11).
- `llms-full.txt` liệt kê toàn bộ tin và công ty, cập nhật hằng ngày. Đây là tài sản GEO hiếm có, nên giữ.
- **Rủi ro nhầm thương hiệu:** aijobs.net, ai-jobs.net và aijobs.ai có tên gần giống. Cần trang About ghi rõ pháp nhân, `sameAs` và nhắc tên đầy đủ "OnlyAIJobs.eu" một cách nhất quán (chi tiết ở file nghiên cứu từ khóa §5.3).
- Mỗi tháng kiểm tra 10 câu hỏi mục tiêu trên ChatGPT, Perplexity và Google AI Overviews, ghi lại OnlyAIJobs có được nhắc tới hoặc trích dẫn không. Ví dụ:
  - "Where can I find AI jobs in Eindhoven?"
  - "Beste vacaturesite voor AI-banen in Nederland"
  - "Gratis AI vacature plaatsen"
  - "Machine learning jobs Netherlands job board"
- Bài báo cáo dữ liệu (§7.3) là loại nội dung được công cụ AI trích dẫn nhiều nhất, vì có con số cụ thể và ngày cụ thể.

### 7.5 Social 🥈

| Kênh | Persona | Nhịp | Nội dung |
|---|---|---|---|
| **LinkedIn company page** (tạo mới) | B, C, D | 3 bài/tuần | 1 bài "Nieuwe AI-vacatures deze week in <regio>" (lấy từ dữ liệu tin) · 1 bài lấy từ kho 320 bài social · 1 bài cho nhà tuyển dụng hoặc số liệu |
| **LinkedIn cá nhân của founder/team** | C, D | 2 bài/tuần | Câu chuyện xây dựng sản phẩm, dữ liệu thị trường. Trên LinkedIn, tài khoản cá nhân thường có độ phủ cao hơn trang công ty |
| **Instagram** | A | 2 bài/tuần, từ T2/2027 | Carousel "5 AI-bedrijven in Brabant die je niet kent", "Stage zoeken in AI" |
| **TikTok** | A | Thử nghiệm 8 tuần vào mùa tốt nghiệp (T5-T6) | Video ngắn, quay tự nhiên. Dừng nếu không có traction |
| **Reddit, Slack/Discord cộng đồng data NL** | B | Tham gia, không quảng cáo | Trả lời câu hỏi về thị trường AI Hà Lan, chỉ link khi thật sự hữu ích |

Bài social có sẵn đang theo quy ước icon (xem diary 14/09 và 16/09). Phải đổi CTA giống như bài blog.

### 7.6 Outreach nhà tuyển dụng 🥇 (kênh có chi phí trên mỗi khách hàng thấp nhất)

**Danh sách có sẵn:**
- Ngày 27/11 ước tính khoảng 340 công ty đã có trang trên site.
- **Ngày 01/12, `llms-full.txt` liệt kê 295 công ty có tin đang mở, trong đó 145 ở Hà Lan.**
  - **Đợt 1 nên là 145 công ty Hà Lan này**, vì họ đang tuyển và tin của họ đang hiển thị.
  - Trang `/companies` có thể còn nhiều công ty hơn (bản đề xuất sáng 01/12 ghi 530), gồm cả công ty không còn tin. Nhóm này dùng cho đợt 2.
- Lấy danh sách: tải `https://onlyaijobs.eu/llms-full.txt`, lọc mục `## Companies` theo "Netherlands". Mỗi dòng đã có tên công ty, thành phố, số tin đang mở và website.

| Phân nhóm | Thông điệp | Mục tiêu |
|---|---|---|
| Công ty có tin do crawler hoặc đội ngũ thu thập | *"Your AI vacancy is already on OnlyAIJobs and on our map. Claim your company page and post your next role directly. Your first one is free."* | Biến công ty thành tài khoản employer |
| Công ty đã tự đăng tin miễn phí | Email kèm kết quả tin (lượt xem, click) + ưu đãi gói 5 credit | Mua credit |
| Agency tuyển dụng AI/Data | Đề nghị đăng số lượng lớn, gói enterprise (đã có dòng "custom hiring plans, enterprise packages" trên trang giá) | Đăng số lượng lớn |
| Công ty Hà Lan đang tuyển AI trên kênh khác nhưng chưa có trên site | Lời mời ngắn 3 câu | Tin miễn phí đầu tiên |

**Nhịp:** 50 email/tuần, theo dõi phản hồi trong CRM (Google Sheet là đủ lúc đầu). Gắn UTM `utm_medium=outreach`.

**Lưu ý GDPR:** email B2B gửi tới địa chỉ công việc vẫn phải có lý do hợp pháp (thường là lợi ích hợp pháp), có cách từ chối nhận thư và phải liên quan đến công việc của người nhận. Không mua danh sách email.

### 7.7 Đối tác và PR 🥈

| Đối tác | Đề xuất | Giai đoạn |
|---|---|---|
| Brainport Eindhoven, các tỉnh Noord-Brabant/Gelderland, gemeente | Trang "AI-vacatures in <regio>" dùng chung; báo cáo AI Jobs Index theo vùng | Q1-Q2 |
| Career service của TU/e, Tilburg/JADS, Fontys, Avans | Link trên portal sinh viên; bài "Afstudeerstage AI" | Q1 (mùa tìm stage) và Q3 (mùa tốt nghiệp) |
| Study association (GEWIS, Asterix, Thalia…) | Tài trợ nhỏ cho sự kiện, đổi lại logo và link | Q1-Q3 |
| Meetup AI/ML ở Eindhoven, Amsterdam, Utrecht | Tài trợ đồ ăn uống hoặc slot giới thiệu 2 phút | Q2-Q4 |
| Báo công nghệ và báo địa phương NL (Emerce, Computable, Eindhovens Dagblad…) | Gửi AI Jobs Index mỗi quý như một câu chuyện dữ liệu | Từ Q1 |
| Aggregator việc làm (Jooble, Adzuna, Careerjet…) | Gửi feed XML miễn phí để tin xuất hiện ở đó và kéo traffic về. Kiểm tra điều kiện của từng bên | Q2 |

Tên các study association và tờ báo chỉ là ví dụ, cần kiểm tra trước khi liên hệ.

### 7.8 Quảng cáo trả phí 🥈

**Điều kiện bắt buộc trước khi chi tiền:** GA4 đã ghi nhận đủ 6 sự kiện trong §9.1 và đã chạy ổn định ít nhất 1 tuần.

| Chiến dịch | Kênh | Persona | Ngôn ngữ | €/tháng (Standard) | KPI chính | Bắt đầu |
|---|---|---|---|---|---|---|
| `OAJ-Employer-Search-NL` | Google Ads | C | NL | 300 | Chi phí/tin miễn phí ≤ €25 | T1/2027 |
| `OAJ-Employer-Search-EN` | Google Ads | C | EN | 150 | Như trên | T1/2027 |
| `OAJ-Brand` | Google Ads | Tất cả | NL+EN | 50 | Bảo vệ thương hiệu | T1/2027 |
| `OAJ-Seeker-Search-NL` | Google Ads | B | NL | 100 | Chi phí/đăng ký job alert | T2/2027 |
| `LI-Employer-ABM` | LinkedIn | C | NL+EN | 400 | Chi phí/nhà tuyển dụng trả phí ≤ €60 | T1/2027 |
| `META-Seeker-NL` | Meta | A, B | NL | 300 | Chi phí/đăng ký job alert | T2/2027 |
| `META-Retargeting` | Meta | B, C | NL+EN | 100 | Quay lại để đăng ký hoặc đăng tin | T4/2027 |
| Thử nghiệm (Reddit hoặc TikTok) | - | A, B | EN/NL | 100 | Dừng sau 60 ngày nếu không đạt | T2/2027 |
| **Tổng** | | | | **€1.500** | | |

**Chi tiết từng kênh:**
- **Google Ads cho nhà tuyển dụng:** từ khóa và mẫu quảng cáo dùng lại [`google_ads_keywords_onlyaijobs.md`](./google_ads_keywords_onlyaijobs.md) và [`google_ads_rsa_copy_onlyaijobs.md`](./google_ads_rsa_copy_onlyaijobs.md). Cập nhật đích đến thành `/for-employers` và thêm thông điệp giá "€20 per job after your free first post". Không đặt giá thầu cho từ khóa chung kiểu `vacatures`.
- **LinkedIn ABM:** tải danh sách ~300 công ty đang có tin trên site (01/12: 295) cùng ~200 công ty tương tự lên Matched Audiences. Nhắm chức danh Recruiter, Talent Acquisition, HR Manager, Engineering Manager, CTO.
- **Meta:** quảng cáo việc làm có thể bị xếp vào Special Ad Category "Employment", khi đó tùy chọn nhắm theo tuổi, giới tính và bán kính bị giới hạn. Kiểm tra khi tạo chiến dịch. **Không nhắm theo độ tuổi** kể cả khi hệ thống cho phép, để tránh rủi ro phân biệt đối xử trong tuyển dụng. Chỉ chạy ở 5 thành phố Hà Lan có nhiều tin nhất. Mẫu quảng cáo dùng câu chuyện "Je hoeft niet naar de Randstad".
- **Không chạy** Display, Performance Max (chưa có đủ dữ liệu chuyển đổi), X/Twitter, hay quảng cáo ngoài Hà Lan.

**Quy tắc tăng hoặc giảm ngân sách:**
- Một chiến dịch đạt KPI 4 tuần liên tiếp → tăng 20%.
- Vượt KPI gấp đôi trong 3 tuần → dừng, sửa landing page hoặc mẫu quảng cáo, rồi chạy lại.
- Xem search term mỗi ngày trong 14 ngày đầu, sau đó mỗi tuần.

### 7.9 Email 🥇 (kênh giữ chân rẻ nhất)

| Luồng | Đối tượng | Nội dung | Tần suất |
|---|---|---|---|
| Job alert | Người tìm việc đã đăng ký | Tin mới theo danh mục và thành phố đã chọn | Hằng ngày hoặc hằng tuần, người dùng tự chọn |
| Chào mừng người tìm việc | Mới đăng ký | 3 email: cách dùng bản đồ, cách lưu tin, bài hướng dẫn nghề nghiệp phù hợp | Ngày 0, 3, 10 |
| Onboarding nhà tuyển dụng | Vừa gửi tin miễn phí | Xác nhận tin đã duyệt → báo kết quả sau 7 ngày → ưu đãi credit ở ngày 21 | Ngày 0, 7, 21 |
| Nhắc tin sắp hết hạn | Nhà tuyển dụng | "Your job expires in 7 days. Renew for 1 credit." | Trước khi hết hạn 7 ngày |
| Newsletter nhà tuyển dụng | Mọi employer | AI Jobs Index, mẹo viết JD | Hằng tháng |

Cần đội dev xác nhận: hệ thống gửi email nào đang chạy, và có xuất được danh sách để dùng trong công cụ email marketing không.

---

## 8. Tối ưu chuyển đổi (CRO)

| Ưu tiên | Việc | Trang |
|---|---|---|
| 🔴 (v2) | **Đo, rồi mới quyết định về tường đăng nhập trước Apply.** Trong 4 tuần đầu sau khi GA4 chạy, so `apply_button_clicked` với `job_outbound_click`. Nếu tỷ lệ thấp, A/B test một trong hai phương án: (a) cho Apply thẳng tới trang công ty, rồi mới mời đăng ký job alert; (b) giữ đăng nhập nhưng chỉ cần một bước Google hoặc email, ghi rõ "free, 10 seconds". Nhà tuyển dụng trả tiền vì có ứng viên, không phải vì có tài khoản người tìm việc | `/jobs/<id>` |
| 🔴 | Đặt ô đăng ký job alert ngay trên trang danh sách và trang tin, không bắt người dùng tạo tài khoản đầy đủ trước | `/jobs`, `/jobs/<id>` |
| 🟡 (v2) | Thêm nhãn và bộ lọc "Salary shown", đi cùng S9. Nhắc nhà tuyển dụng ghi lương trong form đăng tin | `/jobs`, form |
| 🔴 | Thêm nút "Claim this company / post your first job free" trên trang công ty | `/companies/<slug>` |
| 🔴 | Đưa con số thật lên trang chủ và `/for-employers`: "1.000+ AI-vacatures, ~300 bedrijven" (tự cập nhật theo số thật) | Trang chủ, `/for-employers` |
| 🟡 | Đưa logo 6-8 nhà tuyển dụng nổi bật lên `/for-employers` (cần xin phép nếu dùng logo) | `/for-employers` |
| 🟡 | Ẩn hoặc gộp các danh mục có ít tin | Bộ lọc |
| 🟡 | Kiểm tra form `/add-a-vacancy` trên điện thoại; mục tiêu là dưới 2 phút để hoàn tất | Form |
| ⚪ | A/B test tagline (§4.4) trên trang chủ | Trang chủ |

---

## 9. Đo lường

### 9.1 Sự kiện GA4 (cài qua GTM `GTM-KTJ8LF7D`)

| Sự kiện | Phía | Định nghĩa | Đánh dấu là key event |
|---|---|---|---|
| `vacancy_submitted` | Nhà tuyển dụng | Gửi thành công form `/add-a-vacancy` | ✅ |
| `employer_signup` | Nhà tuyển dụng | Tạo tài khoản employer | ✅ |
| `credit_purchase` | Nhà tuyển dụng | Mua credit, kèm `value` (€) và `currency` | ✅ (chính) |
| `job_alert_signup` | Người tìm việc | Đăng ký job alert hoặc tạo tài khoản | ✅ |
| `job_outbound_click` | Người tìm việc | Bấm Apply ra trang của công ty | ✅ |
| `job_saved` | Người tìm việc | Lưu tin | - |

**Không bao giờ cộng gộp chuyển đổi của hai phía** thành một con số "conversions". Mỗi báo cáo phải tách riêng nhà tuyển dụng và người tìm việc.

**v2: dùng thuộc tính `data-track` site đã có.** Ngày 01/12, HTML đã gắn sẵn các thuộc tính sau. Trong GTM chỉ cần tạo trigger "Click: data-track = …" và đẩy sang GA4:

| `data-track` có sẵn | Thuộc tính đi kèm | Sự kiện GA4 tương ứng |
|---|---|---|
| `apply_button_clicked` | `data-track-job-id`, `data-track-signed-in` | `apply_click` (sự kiện thứ 7, không phải key event; dùng để đo tường đăng nhập ở §6.1) |
| `google_signin_clicked` | - | Bước trung gian của `job_alert_signup` / `employer_signup` |
| `for_employer_button_clicked` | - | Phễu nhà tuyển dụng, bước nhận biết |
| `job_seeker_button_clicked` | - | Phễu người tìm việc |
| `locked_content_clicked` | - | Đo nội dung bị khóa trên trang công ty |

`vacancy_submitted`, `credit_purchase` và `job_outbound_click` vẫn cần dev đẩy vào `dataLayer`, vì chúng xảy ra sau khi gửi form hoặc chuyển trang.

### 9.2 Quy ước UTM (giữ như kế hoạch tháng 9)

```
utm_source   = google | linkedin | meta | tiktok | reddit | newsletter | partner | outreach
utm_medium   = cpc | paid-social | email | referral | social
utm_campaign = oaj-<side>-<channel>-<lang>      ví dụ oaj-employer-google-nl
utm_content  = <adgroup>-<asset>
```

`<side>` là `employer` hoặc `seeker`. Bắt buộc với mọi link.

### 9.3 Dashboard và nhịp báo cáo

| Nhịp | Nội dung | Nguồn |
|---|---|---|
| Hằng tuần (thứ Hai) | Tin mới, nhà tuyển dụng mới, doanh thu credit, chi phí quảng cáo và chi phí trên mỗi chuyển đổi, đăng ký job alert | GA4, admin, các nền tảng quảng cáo |
| Hằng tháng | Phiên organic, tỷ lệ index, báo cáo Job postings trong GSC, top 20 bài blog, kết quả kiểm tra GEO, tỷ lệ đăng lại | GSC, GA4 |
| Hằng quý | So sánh KPI §3.2, điều chỉnh ngân sách và kênh | Tổng hợp |

Dashboard đề xuất dùng Looker Studio (miễn phí), kết nối GA4, GSC và Google Sheet chứa số liệu admin.

---

## 10. Ngân sách

### 10.1 Ba phương án (đề xuất, chưa VAT)

| Hạng mục / tháng | Lean | **Standard (khuyến nghị)** | Growth |
|---|---|---|---|
| Google Ads | €250 | €600 | €1.100 |
| LinkedIn | €150 | €400 | €800 |
| Meta | €100 | €400 | €700 |
| Thử nghiệm (Reddit/TikTok) | €0 | €100 | €200 |
| **Tổng quảng cáo** | **€500** | **€1.500** | **€2.800** |
| Công cụ (SEO tool, email, design) | €100 | €200 | €250 |
| Tài trợ, đối tác, sự kiện | €0 | €150 | €400 |
| Biên tập và cập nhật nội dung có sẵn (thuê ngoài hoặc nội bộ) | nội bộ | €400 | €800 |
| **Tổng / tháng** | **~€600** | **~€2.250** | **~€4.250** |
| **Tổng 12 tháng** (tháng 12 chỉ setup, không chạy quảng cáo; Standard tăng dần theo §10.2) | ~€6.700 | ~€24.700 | ~€48.000 |

### 10.2 Lịch giải ngân (Standard)

| Tháng | Quảng cáo | Ghi chú |
|---|---|---|
| T12/2026 | €0 | Setup đo lường, sửa lỗi SEO, chuẩn bị nội dung |
| T1/2027 | €900 | Chỉ chạy chiến dịch nhắm nhà tuyển dụng: Google €500 + LinkedIn €400 |
| T2-T3/2027 | €1.400 | Thêm `OAJ-Seeker-Search-NL` €100, `META-Seeker-NL` €300, thử nghiệm €100 |
| T4-T11/2027 | €1.500 | Thêm `META-Retargeting` €100; điều chỉnh theo quy tắc §7.8 |

> Doanh thu credit dự kiến (§3.2) chưa bù được chi phí marketing trong năm đầu. Đó là điều bình thường với một marketplace đang trong giai đoạn xây hai phía. Cần chốt trước mức lỗ chấp nhận được, và điểm hòa vốn mong muốn (ví dụ tháng 18 hoặc 24).

---

## 11. Lộ trình 12 tháng

### Tháng 12/2026 - Nền tảng

**Tuần 1:**
- [ ] Lấy số liệu nền từ GA4, GSC, admin (traffic, số employer tự đăng, số đã mua credit)
- [ ] Cập nhật [`onlyaijobs_info.md`](./onlyaijobs_info.md) theo hiện trạng mới

**Tuần 1-2:**
- [ ] Cài 6 sự kiện GA4 (§9.1), tận dụng `data-track` có sẵn. Kiểm tra bằng DebugView
- [ ] Dev sửa theo thứ tự ở §7.1: S1 → S7 → S8 → S2 → S4 → S11

**Tuần 2:**
- [ ] Tạo LinkedIn company page, thêm `sameAs`
- [ ] Viết lại CTA trong kho bài (script thay hàng loạt `info@` → link form, kiểm tra bằng tay 20 bài mẫu)
- [ ] (v2) Gặp người đang viết blog trên site, chốt lịch đăng chung và phân vai pillar/vệ tinh (§7.3)

**Tuần 2-4:**
- [ ] (v2) Đăng 5-10 bài thử nghiệm (bài cho nhà tuyển dụng + bài về 4 thành phố lớn: Utrecht, Amsterdam, Rotterdam, Eindhoven). Chỉ tăng lên 1 bài/ngày sau khi S7/S8 đã sửa
- [ ] Gửi outreach đợt 1: **145 công ty Hà Lan có tin đang mở** (§7.6)

**Tuần 4:**
- [ ] Dựng tài khoản Google Ads, LinkedIn Campaign Manager và Meta, kèm conversion tracking

### Quý 1/2027 (T1-T3) - Phía nhà tuyển dụng

- [ ] Bật `OAJ-Employer-Search-NL/EN`, `OAJ-Brand`, `LI-Employer-ABM` (T1)
- [ ] Bật `OAJ-Seeker-Search-NL` và `META-Seeker-NL` (T2)
- [ ] Đưa email onboarding nhà tuyển dụng và email báo kết quả tin vào hoạt động (§7.9)
- [ ] Outreach 50 email/tuần
- [ ] Đăng 40-50 bài blog/tháng; viết đoạn giới thiệu cho 20 trang thành phố
- [ ] Phát hành **AI Jobs Index NL Q4 2026** (tháng 1), gửi báo chí và tổ chức vùng
- [ ] Liên hệ career service của 3 trường (mùa tìm stage)
- [ ] **Cuối tháng 3:** đánh giá chi phí trên mỗi nhà tuyển dụng trả phí, thay giả định kinh tế đơn vị (§3.3) bằng số thật

### Quý 2/2027 (T4-T6) - Phía người tìm việc

- [ ] Bật `META-Retargeting`
- [ ] Ký hợp tác đầu tiên với tổ chức vùng hoặc trường đại học
- [ ] Thử TikTok hoặc Instagram cho mùa tốt nghiệp (T5-T6)
- [ ] Gửi feed XML cho 2-3 aggregator
- [ ] AI Jobs Index Q1 2027
- [ ] Tài trợ 2 meetup

### Quý 3/2027 (T7-T9) - Mở rộng

- [ ] Nếu Hà Lan đạt KPI Q2: thử Google Ads tiếng Đức cho nhà tuyển dụng ở 3 thành phố DE có nhiều tin nhất (€200/tháng, 8 tuần)
- [ ] Cân nhắc vùng Flanders: cùng ngôn ngữ NL, có thể dùng lại nội dung
- [ ] Mùa tốt nghiệp: chiến dịch "Je eerste AI-baan, dicht bij huis"
- [ ] AI Jobs Index Q2 2027

### Quý 4/2027 (T10-T11) - Tối ưu và tổng kết

- [ ] Báo cáo năm: "AI-banenmarkt Nederland 2027" (nam châm backlink lớn nhất trong năm)
- [ ] Đánh giá toàn bộ kênh, cắt kênh dưới KPI, lập kế hoạch 2028
- [ ] Đánh giá gói enterprise và đăng tin nổi bật nếu nhu cầu từ agency đủ lớn

---

## 12. Phân vai và nhịp làm việc

| Vai trò | Trách nhiệm | Thời gian ước tính |
|---|---|---|
| Marketing lead | Kế hoạch, ngân sách, báo cáo tuần, đối tác | 1 ngày/tuần |
| Content / SEO | Biên tập và đăng bài, trang thành phố, GSC, GEO | 2 ngày/tuần |
| Paid ads | Google, LinkedIn, Meta, search term, báo cáo | 0,5 ngày/tuần |
| Sales / outreach | 50 email/tuần, theo dõi phản hồi, agency | 1 ngày/tuần |
| Dev (Manifera) | Sửa S1-S11 theo thứ tự §7.1, sự kiện GA4, email tự động, feed XML | ~5 ngày trong tháng 12, sau đó 1-2 ngày/tháng |

**Họp tuần (30 phút, thứ Hai):** 5 con số (tin mới, employer mới, doanh thu credit, đăng ký job alert, chi phí quảng cáo), 1 việc đã làm tốt, 1 việc cần sửa.

---

## 13. Rủi ro

| Rủi ro | Mức | Giảm thiểu |
|---|---|---|
| Chạy quảng cáo khi chưa đo được chuyển đổi | 🔴 | Điều kiện bắt buộc ở §7.8 |
| Tin do crawler thu thập bị nhà tuyển dụng phản đối, hoặc phát sinh vấn đề bản quyền nội dung | 🔴 | Làm rõ nguồn tin (§14 câu 3); có quy trình gỡ tin nhanh; outreach theo hướng "claim your page" |
| Đăng nội dung hàng loạt bị Google đánh giá là spam | 🟡 | Nhịp đăng ở §7.3; dừng tăng nếu tỷ lệ index dưới 50% |
| Trang mỏng và trùng lặp (S2, S3) kéo chất lượng toàn site xuống | 🟡 | Ngưỡng index; theo dõi báo cáo Duplicate trong GSC |
| Tin hết hạn vẫn hiển thị trên Google for Jobs | 🟡 | `validThrough` đúng; gỡ tin đóng khỏi sitemap (S1) |
| Doanh thu €20/tin không đủ bù chi phí quảng cáo | 🟡 | Trần €60/nhà tuyển dụng trả phí; ưu tiên outreach và email vì rẻ hơn quảng cáo |
| Dàn trải ra nhiều nước | 🟡 | Chỉ chi tiền ở Hà Lan cho tới khi đạt KPI Q2 |
| Nhắm quảng cáo việc làm theo tuổi hoặc giới tính | 🟡 | Không nhắm theo tuổi hoặc giới tính; tuân thủ Special Ad Category của Meta |
| Không có người phụ trách cố định | 🟡 | Chốt vai trò ở §12 trước tháng 12 |
| (v2) Tường đăng nhập trước Apply làm giảm số click tới nhà tuyển dụng, dẫn tới ít người mua credit | 🔴 | Đo ở §6.1, A/B test ở §8 |
| (v2) Đăng bài lên template blog dạng iframe, khiến công tạo nội dung không thành traffic | 🔴 | Sửa S7/S8 trước khi đăng hàng loạt |
| (v2) Hai luồng blog tranh từ khóa của nhau | 🟡 | Một lịch đăng chung, kiểm tra trùng chủ đề (§7.3) |

---

## 14. Câu hỏi cần chốt

| # | Câu hỏi | Chặn việc gì | Hạn |
|---|---|---|---|
| 1 | **Ngân sách 12 tháng: Lean, Standard hay Growth?** | §7.8, §10 | Tuần 1 T12 |
| 2 | **Ai phụ trách từng vai trò ở §12?** | Mọi việc | Tuần 1 T12 |
| 3 | **Tin trên site đến từ đâu, tỷ lệ bao nhiêu (crawler, đội ngũ, employer tự đăng)?** | Thông điệp outreach, rủi ro pháp lý | Tuần 1 T12 |
| 4 | Số liệu GA4/GSC hiện tại: traffic, số tin đã index, số employer đã mua credit? | Toàn bộ KPI §3.2 | Tuần 1 T12 |
| 5 | ~~Blog có hỗ trợ bài riêng cho từng ngôn ngữ (`/en/blog/`) không?~~ **Đã trả lời 01/12: có.** Câu hỏi mới: **ai đang viết blog trên site, và có gộp với kho local thành một lịch đăng không?** | Đăng 587 bài tiếng Anh | Tuần 2 T12 |
| 6 | Hệ thống có lưu lượt xem và click Apply theo từng tin không? (`data-track-job-id` cho thấy có thể đo theo từng tin) | Email báo kết quả cho nhà tuyển dụng | Tuần 2 T12 |
| 7 (v2) | Dev có thể bỏ iframe ở template blog (S7) trong tháng 12 không? | Toàn bộ §7.3 | Tuần 1 T12 |
| 8 (v2) | Tường đăng nhập trước Apply là quyết định sản phẩm có chủ đích không? Có được A/B test không? | §6.1, §8 | Tuần 2 T12 |
| 9 | Mức lỗ chấp nhận được, và mục tiêu hòa vốn? | Quy mô ngân sách năm 2 | T1/2027 |
| 10 | Pháp nhân, người sáng lập, năm thành lập để đưa lên trang About? | E-E-A-T, PR | T1/2027 |

---

## 15. Phụ lục: lệnh kiểm tra lại

```bash
UA="GPTBot/1.0"; B=https://onlyaijobs.eu

# Bot có vào được không
for ua in "Googlebot/2.1" "Mozilla/5.0 Chrome/128.0" "GPTBot/1.0"; do
  curl -s -o /dev/null -w "$ua: %{http_code}\n" -A "$ua" $B/; done

# Số tin (trang cuối của phân trang) và số URL tin trong sitemap
curl -s -A "$UA" $B/jobs | grep -oE 'page=[0-9]+' | sort -t= -k2 -n -u | tail -1
curl -s -A "$UA" $B/sitemaps/sitemap-1.xml | grep -c '<loc>'

# Tin có JobPosting không (S1)
curl -s -A "$UA" $B/jobs/11926-data-analytics-engineer-ii | grep -c '"JobPosting"'

# Trang thành phố mỏng (S2)
curl -s -A "$UA" $B/jobs/city/aventura-us | grep -oE '<meta name="robots"[^>]*>'

# URL cũ (S4)
curl -s -o /dev/null -w "%{http_code}\n" -A "$UA" $B/pages/info-for-employers

# Trang giá
curl -s -A "$UA" $B/en/for-employers | grep -oE '€ *[0-9]+' | head

# (v2) Tin và công ty theo quốc gia, từ llms-full.txt
curl -s -A "$UA" $B/llms-full.txt | awk '/^## Jobs/{j=1;next}/^## /{j=0}j' \
  | grep '^- ' | sed -E 's/.*\): //' | awk -F', ' '{print $NF}' | sort | uniq -c | sort -rn | head
curl -s -A "$UA" $B/llms-full.txt | grep -cE 'Netherlands\. [0-9]+ open job'

# (v2) Blog còn dùng iframe không (S7) và có schema BlogPosting không (S8)
curl -s -A "$UA" $B/en/blog/ai-agent-engineer-career-roadmap-europe | grep -c 'id="content-frame"'
curl -s -A "$UA" $B/en/blog/ai-agent-engineer-career-roadmap-europe | grep -c '"BlogPosting"\|"Article"'

# (v2) Apply có bắt đăng nhập không
curl -s -A "$UA" $B/en/jobs/11926-data-analytics-engineer-ii | grep -c 'employee-login-required'

# (v2) Có baseSalary trong JobPosting không (S9)
curl -s -A "$UA" $B/en/jobs/13995-full-stack-engineer-ai-systems | grep -c '"baseSalary"'
```

---

*OnlyAIJobs.eu · Kế hoạch lập ngày 27/11/2026 (v1), cập nhật 01/12/2026 (v2) dựa trên kiểm tra trực tiếp site. Các mục tiêu và ngân sách là đề xuất, cần hiệu chỉnh sau khi có số liệu GA4, GSC và admin.*
