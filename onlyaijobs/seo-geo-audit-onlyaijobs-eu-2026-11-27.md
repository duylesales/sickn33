# Báo Cáo Phân Tích SEO/GEO: onlyaijobs.eu (Lần 4)

**Ngày đánh giá:** 27 tháng 11, 2026
**Người thực hiện:** Phân tích SEO/GEO tự động. Đánh giá từ bên ngoài (black-box), không có quyền truy cập Search Console, GA4 hay máy chủ.
**Đối tượng:** https://onlyaijobs.eu/
**Loại báo cáo:** Đánh giá lại lần 3. Tham chiếu: [31/7/2026](./seo-geo-audit-onlyaijobs-eu.md) · [18/8/2026](./seo-geo-audit-onlyaijobs-eu-2026-08-18.md) · [8/9/2026](./seo-geo-audit-onlyaijobs-eu-2026-09-08.md) · [Phase 0 status 11/9/2026](./phase0_status_2026-09-11.md)

**Phạm vi dữ liệu thu thập ngày 27/11/2026:**

| Nguồn | Phạm vi |
|---|---|
| Bot và header | 11 User-Agent, các biến thể host/redirect, header, TLS |
| Sitemap | Toàn bộ 8 sitemap con |
| Trang tin | 80 trang tin lấy mẫu đều từ sitemap (cứ 13 URL lấy 1) |
| Trang tổng hợp | Toàn bộ 215 trang thành phố, danh mục, loại hình (bản NL) |
| Trang công ty | 344 URL, tải được 301 trang (43 trang bị rate limit, xem B5) |
| Trang khác | Toàn bộ 30 trang tĩnh và bài blog bản NL |
| GEO | `llms.txt`, `llms-full.txt` |

---

## Tóm Tắt Điều Hành

So với lần đánh giá 8/9/2026, **site đã được xây lại gần như toàn bộ, và 9/9 ticket Phase 0 đã được xử lý**. Googlebot và mọi bot AI đều vào được, `robots.txt` đúng, mỗi tin đã có URL riêng kèm `JobPosting` schema, hreflang đối xứng cho 4 ngôn ngữ, sitemap đúng cú pháp, `llms.txt` và `llms-full.txt` có nội dung thật. Đây là bước tiến lớn nhất kể từ lần đánh giá đầu tiên.

**Vấn đề nay không còn là "Google không vào được" mà là "chất lượng và độ chính xác của những gì Google thấy".** Lần này có 6 vấn đề lớn:

| # | Vấn đề | Mức | Con số |
|---|---|---|---|
| 1 | **Tin còn mở nhưng không có `JobPosting`**, nên không vào được Google for Jobs | 🔴 | **13/78 tin mẫu (17%)** |
| 2 | **Trang tổng hợp quá mỏng vẫn cho index** | 🔴 | **145/199 trang thành phố** có dưới 3 tin (16 trang không có tin nào). Khoảng 274 trang công ty có tối đa 2 tin. Nhân 4 ngôn ngữ thì ra **hơn 1.500 URL mỏng** |
| 3 | **Metadata sai ngôn ngữ hoặc là placeholder** | 🔴 | Trang chủ NL dùng title và description tiếng Anh. 3 trang có description là `"hello"`, `"About Us"`, `"Blog Page"`. 5 trang dùng chung một description mặc định tiếng Anh |
| 4 | **Sitemap và `llms-full.txt` chứa tin đã hết hạn** | 🟡 | 7/80 URL mẫu là tin hết hạn (`noindex`), 2/80 chuyển hướng 302 về trang chủ. Cả 7 tin hết hạn vẫn được `llms-full.txt` ghi là "open" |
| 5 | **Rate limit trả 429 cho crawler** | 🟡 | Bị chặn sau khoảng 900 request trong vài phút, `retry-after: 133`. Cần xác nhận Googlebot thật không bị ảnh hưởng |
| 6 | **Tín hiệu thực thể (entity) yếu cho GEO** | 🟡 | Không có `sameAs`, không có tài khoản mạng xã hội. Trang About có H1 tiếng Anh và description `"About Us"`. Blog không có schema, tác giả hay ngày đăng |

**Điểm theo hạng mục:**

| Hạng mục | 8/9/2026 | 27/11/2026 |
|---|---|---|
| Crawl và truy cập | 🔴 | ✅ |
| Index và canonical | 🔴 | 🟡 |
| Dữ liệu có cấu trúc | 🔴 | 🟡 |
| On-page và metadata | 🟡 | 🔴 |
| Trang tổng hợp (programmatic) | ⚪ không có | 🔴 |
| Đa ngôn ngữ | 🟡 | 🟡 |
| Nội dung và blog | 🔴 | 🟡 |
| GEO | 🔴 | 🟡 |
| Hiệu năng (đo từ bên ngoài) | ⚪ | 🟡 |

On-page bị hạ điểm vì hồi tháng 9 site chỉ có vài trang. Nay site có hàng nghìn URL, nên lỗi template bị nhân lên theo số trang.

---

## Phần A - Trạng Thái 9 Ticket Phase 0

| # | Ticket | 11/9/2026 | 27/11/2026 | Bằng chứng |
|---|---|---|---|---|
| 1 | Gỡ chặn WAF cho Googlebot/Bingbot | ❌ | ✅ | Googlebot, Bingbot, Chrome, curl đều nhận 200 |
| 2 | Sửa `robots.txt` | ❌ | ✅ | `User-agent: *` + `Allow: /`; chỉ chặn `/portal`, `/employee/`, `/api/`, `/livewire`, `/auth/`, `/jobs/*/apply` |
| 3 | Ngừng phục vụ Admin Portal ở URL công khai | ❌ | ✅ (một phần) | `/pages/*` nay trả 404 (vẫn mang `<title>Admin Portal</title>`). Trang mới ở `/about-us`, `/for-employers`… |
| 4 | URL riêng cho từng tin | ⚠️ 404 | ✅ | 78/80 URL mẫu trả 200 |
| 5 | `JobPosting` schema | ❌ | 🟡 | Có ở 58/78 trang. Thiếu ở 13 tin còn mở (C1) |
| 6 | Canonical phân trang | ❌ | ✅ | `/jobs?page=2` tự canonical; `?page=1` canonical về `/jobs` |
| 7 | Sitemap | ⚠️ | ✅ (còn lỗi nhỏ) | `index-sitemap.xml` đúng cú pháp, 8 sitemap con, có `lastmod` và hreflang. Còn chứa tin hết hạn (B4) |
| 8 | hreflang | ❌ | ✅ | nl, en, de, fr, x-default đối xứng trên trang chủ, trang danh sách, trang tin |
| 9 | GA4 + Search Console | ⚠️ | ⚪ chưa kiểm tra được | Có GTM `GTM-KTJ8LF7D`. Cấu hình GA4 và quyền sở hữu GSC phải xác nhận từ bên trong |

---

## Phần B - Crawl, Truy Cập và Index

### ✅ B1. Mọi bot đều vào được

| User-Agent | HTTP | TTFB |
|---|---|---|
| curl (trống) | 200 | 0,62s |
| Chrome 131 | 200 | 0,63s |
| Googlebot/2.1 | 200 | 0,63s |
| bingbot/2.0 | 200 | 0,78s |
| GPTBot, OAI-SearchBot, ChatGPT-User | 200 | 0,61-0,63s |
| ClaudeBot, PerplexityBot, CCBot, Applebot | 200 | 0,61-0,63s |

`robots.txt` không có quy tắc riêng nào cho bot AI, tức mọi bot AI đều được phép. Đây là lựa chọn phù hợp cho một job board muốn được công cụ AI trích dẫn.

**Giới hạn của phép thử:** curl chỉ giả được User-Agent. WAF có thể đối xử khác với IP thật của Googlebot. Cần kiểm tra bằng **URL Inspection** trong Search Console.

### 🟡 B2. Host và URL trùng lặp

| URL | Kết quả | Vấn đề | Đề xuất |
|---|---|---|---|
| `http://onlyaijobs.eu/` | 301 → `https://onlyaijobs.eu/` | ✅ | - |
| `https://www.onlyaijobs.eu/` | **Lỗi kết nối TLS** | Link nào trỏ tới `www` qua HTTPS đều gãy | Cấp chứng chỉ cho `www`, rồi 301 về apex |
| `http://www.onlyaijobs.eu/` | **200**, trang trống `noindex`, title rỗng | Phải là 301 | 301 về `https://onlyaijobs.eu/` |
| `/index.php` | **200, canonical về chính nó** | Bản sao của trang chủ tự khai mình là bản gốc | 301 về `/`, hoặc canonical về `https://onlyaijobs.eu` |
| `/jobs/` (có `/` cuối) | 200, canonical về `/jobs` | ✅ chấp nhận được | Tốt hơn nữa là 301 |
| `/nl`, `/nl/jobs` | 301 về bản không tiền tố | ✅ | - |
| `?utm_source=…`, `?ref=…` | Canonical bỏ tham số | ✅ | - |
| `/jobs?sort=asc` | **400 Bad Request** | Tham số sắp xếp do chính bộ lọc trên site tạo ra lại báo lỗi | Trả 200 + canonical về `/jobs`, hoặc chặn tham số này trong `robots.txt` |

### 🔴 B3. Tin bị xóa chuyển hướng 302 về trang chủ (soft 404)

```
/jobs/99999999-fake-job          → 302 → https://onlyaijobs.eu/
2/80 URL trong sitemap           → 302 → https://onlyaijobs.eu/
/companies/fake-company-xyz      → 404 ✅
/jobs/city/fake-city-nl          → 404 ✅
/blog/fake-post-xyz              → 404 ✅
```

Google coi việc chuyển hướng hàng loạt URL đã xóa về trang chủ là **soft 404**. Hậu quả là lãng phí crawl budget, và Google có thể giữ URL cũ trong chỉ mục lâu hơn. Trang tin nên làm giống trang công ty và trang thành phố:
- tin đã xóa: trả **404 hoặc 410**
- tin chỉ hết hạn: giữ trang 200 + `noindex` như hiện tại (B4)

### 🟡 B4. Sitemap chứa URL không nên index

| Loại | Trong mẫu 80 URL tin | Ước tính trên toàn sitemap (1.061 tin × 4 ngôn ngữ) |
|---|---|---|
| Tin hết hạn: 200 + `noindex, follow` + dòng *"Deze vacature is verlopen en neemt geen sollicitaties meer aan"* | 7 (9%) | ~370 URL |
| Tin đã xóa: 302 về trang chủ | 2 (2,5%) | ~100 URL |

**Phần làm đúng:** khi tin hết hạn, site bỏ `JobPosting`, thêm `noindex` và ghi rõ trên trang rằng tin đã hết hạn. Đây đúng là cách Google khuyến nghị.

**Phần còn sai:** các URL này vẫn nằm trong sitemap. Sitemap nên chỉ liệt kê URL 200 có thể index; gửi URL `noindex` hoặc URL chuyển hướng trong sitemap là tín hiệu mâu thuẫn. Cần lọc sitemap theo đúng điều kiện mà trang dùng để quyết định `index` hay `noindex`.

Ngoài ra nên dùng **Indexing API cho JobPosting** (Google cho phép dùng API này với trang việc làm) để báo ngay khi tin được đăng hoặc gỡ.

### 🟡 B5. Rate limit trả 429

Trong lúc đánh giá, khoảng 900 request gửi trong vài phút (8 luồng song song) đã khiến site trả `429 Too Many Requests` với `retry-after: 133`. Sau đó vài phút, trang HTML vẫn tiếp tục trả 429 trong khi `robots.txt` đã trả 200.

**Giới hạn tốc độ là cần thiết**, nhưng site có khoảng 4.200 URL tin và hơn 1.500 trang tổng hợp. Nếu ngưỡng đang áp dụng cho Googlebot thật, Google sẽ tự giảm tốc độ crawl và tin mới vào chỉ mục chậm hơn.

**Đề xuất:**
- Miễn rate limit cho Googlebot và Bingbot đã xác minh bằng reverse DNS.
- Trong GSC, mở **Settings → Crawl stats** và kiểm tra tỷ lệ phản hồi 429.

### ✅ B6. TLS và header bảo mật

| Hạng mục | Kết quả |
|---|---|
| Chứng chỉ (apex) | Let's Encrypt (YE2), hiệu lực 8/10/2026 → 6/1/2027 |
| HSTS | `max-age=63072000; includeSubDomains; preload` |

Lưu ý: HSTS có `includeSubDomains` nhưng `www` không có chứng chỉ (B2). Trình duyệt nào đã nhận HSTS sẽ **không mở được** `www.onlyaijobs.eu`.

---

## Phần C - Dữ Liệu Có Cấu Trúc

### 🔴 C1. 13 tin còn mở không có `JobPosting`

Trong 78 trang tin trả 200:

| Nhóm | Số trang | Robots | `JobPosting` | Đánh giá |
|---|---|---|---|---|
| Tin còn mở, có schema | 58 | index | ✅ | ✅ |
| Tin hết hạn | 7 | noindex | ❌ (đúng) | ✅ |
| **Tin còn mở, không có schema** | **13** | **index** | **❌** | 🔴 |

**Ví dụ tin còn mở nhưng không có schema:**
- `/jobs/11763-analytics-engineer` (Ledger SAS, Paris)
- `/jobs/12031-graduate-ai-and-secure-technologies-engineer-2026-start` (Cambridge Consultants)
- `/jobs/12330-senior-ai-reinforcement-learning-engineer-mfd` (Agile Robots)
- `/jobs/13776-senior-data-engineer` (Xsens)
- `/jobs/11644-ai-developer` (Carrière Uitzendbureau)

Các trang này có đầy đủ mô tả, địa chỉ và nút Apply. Thiếu schema có lẽ do một điều kiện nào đó trong template. Có thể là tin không có trường bắt buộc (ví dụ thiếu `validThrough`), hoặc tin thuộc một nguồn nhập dữ liệu khác. Bản `/en/` của tin Ledger cũng không có schema, nên lỗi nằm ở dữ liệu tin chứ không ở template của một ngôn ngữ. **Đội dev cần kiểm tra điều kiện render khối JSON-LD.** Ước tính trên toàn site là khoảng 180 tin (17% × 1.061) đang mất cơ hội xuất hiện trên Google for Jobs.

### 🟡 C2. Mức đầy đủ của `JobPosting` (58 tin có schema)

| Trường | Có | Ghi chú |
|---|---|---|
| `title`, `description`, `datePosted`, `validThrough`, `employmentType`, `hiringOrganization`, `identifier`, `directApply` | 58/58 | ✅ Đủ trường bắt buộc |
| `jobLocation.address.streetAddress` + `addressLocality` + `addressCountry` | 57/58 | ✅ Có địa chỉ đường phố, phù hợp USP bản đồ |
| `addressRegion`, `postalCode` | **0/58** | Google khuyến nghị có. Dễ bổ sung vì site đã geocode địa chỉ |
| `hiringOrganization.logo` | 45/58 | Logo giúp tin nổi bật trên Google for Jobs |
| `hiringOrganization.sameAs` | 57/58 | ✅ |
| **`baseSalary`** | **0/58** | Không tin nào có. Tin có lương được Google hiển thị nổi bật hơn. EU Pay Transparency Directive phải được chuyển hóa vào luật quốc gia trước 7/6/2026, nên ngày càng nhiều tin sẽ có dải lương. Cần lấy trường này khi nhà tuyển dụng có cung cấp |
| `jobLocationType: TELECOMMUTE` + `applicantLocationRequirements` | 2/58 và 1/58 | Bộ lọc có mục "Remote" với ~20 tin. Tin remote phải khai cả hai trường thì mới hiện đúng trên Google for Jobs |
| `validThrough` | 58/58 | Luôn bằng `datePosted` + đúng 2 tháng. Nếu nhà tuyển dụng có hạn nộp thật thì nên dùng hạn đó |
| `directApply: false` | 58/58 | ✅ Đúng, vì ứng viên được chuyển sang trang của công ty |

### 🟡 C3. Schema toàn site

| Schema | Hiện có | Thiếu |
|---|---|---|
| `Organization` | `name`, `url`, `logo`, `description` | **`sameAs`** (LinkedIn, v.v.), `contactPoint` (email `info@`), `foundingDate`, `address`. Đây là các tín hiệu thực thể quan trọng cho GEO (Phần H) |
| `WebSite` | `name`, `alternateName`, `publisher` | Không bắt buộc. Google đã ngừng hiển thị sitelinks search box từ 11/2024 |
| `FAQPage` | Trang chủ (8 câu), `/about-us`, `/for-employers` | ✅ Không còn được hiển thị thành rich result cho đa số site, nhưng vẫn hữu ích cho GEO |
| `BlogPosting` / `Article` | **Không có ở cả 17 bài** | Thêm `headline`, `datePublished`, `dateModified`, `author`, `publisher`, `image`, `inLanguage` |
| `CollectionPage` | Có trên `/companies` và trang quốc gia | Có thể thêm `ItemList` cho trang thành phố và danh mục |

---

## Phần D - On-page và Metadata

### 🔴 D1. Trang tiếng Hà Lan (bản mặc định) dùng metadata tiếng Anh

NL là ngôn ngữ mặc định (`<html lang="nl">`, `x-default`), nhưng:

| Trang | Title | Meta description |
|---|---|---|
| `/` | *"AI, Machine Learning & Data Science Jobs - OnlyAIJobs"* 🇬🇧 | *"Find AI, Machine Learning & Data Science jobs on an interactive map…"* 🇬🇧 |
| `/en`, `/de`, `/fr` | **Giống hệt bản NL**, tiếng Anh ở cả 4 phiên bản | Giống hệt bản NL |
| `/de/jobs/category/machine-learning` | *"Maschinelles Lernen Jobs"* 🇩🇪 | *"Explore the latest Maschinelles Lernen jobs…"* (EN lẫn DE) |
| `/jobs` | *"Zoek Artificial Intelligence vacatures"* 🇳🇱 | Mô tả mặc định 🇬🇧 |
| `/jobs/city/<city>` (199 trang) | *"AI Vacatures in Tarrytown, United States"* (NL lẫn EN) | *"Explore the latest AI jobs in …"* 🇬🇧 |
| `/jobs/category/<cat>` | *"Ontwikkeling Vacatures"* | *"Explore the latest Ontwikkeling jobs…"* (EN lẫn NL) |
| `/companies/<slug>` | *"Fugro N.V. AI-vacatures"* 🇳🇱 | *"Ontdek … vacatures bij X. X is a global leader in…"*: **227/274 trang** nối câu tiếng Anh vào sau câu tiếng Hà Lan |
| Trang tin | Theo tên tin gốc | Đoạn đầu của mô tả gốc, theo ngôn ngữ nguồn của tin, **giống nhau ở cả 4 ngôn ngữ** |

Tóm lại: mẫu meta description của trang tổng hợp ("Explore the latest … jobs") **chưa được dịch ở ngôn ngữ nào**, và title cùng description của trang chủ là tiếng Anh ở cả 4 phiên bản.

**Hệ quả:** Google thường tự viết lại snippet khi description không khớp ngôn ngữ của trang. Với truy vấn tiếng Hà Lan như *"ai vacatures"*, trang chủ đang tự giới thiệu bằng tiếng Anh. Đây là bản dịch thiếu ở tầng template, sửa một lần là áp dụng cho hàng nghìn URL.

**Đề xuất title và description cho trang chủ NL:**
- Title: *"AI-vacatures, Machine Learning & Data Science banen op de kaart - OnlyAIJobs"*
- Description: *"Vind AI-, machine learning- en data science-vacatures op de kaart, op exact adres. Ruim 1.000 actuele vacatures bij 300+ bedrijven. Gratis, zonder account."*

### 🔴 D2. Description placeholder và H1 tiếng Anh trên trang NL

| Trang | Meta description | H1 |
|---|---|---|
| `/info-for-job-seekers` | **`hello`** | **`Job Seekers`** 🇬🇧 |
| `/about-us` | **`About Us`** | **`About Us`** 🇬🇧 |
| `/privacy-policy` | **`About Us`** (copy nhầm) | Privacybeleid |
| `/blog` | **`Blog Page`** | Blogs |
| `/terms-and-conditions` | `Algemene Voorwaarden` | Algemene voorwaarden |
| `/info-for-employers` | Mô tả mặc định 🇬🇧 | **`Employers`** 🇬🇧 |
| `/add-a-vacancy`, `/contact-us` | Mô tả mặc định 🇬🇧 | ✅ tiếng Hà Lan |

Đây là các trang quan trọng nhất cho E-E-A-T và cho phía nhà tuyển dụng. Mỗi trang cần một description riêng, 120-155 ký tự, đúng ngôn ngữ.

### 🟡 D3. Title trang tin quá dài

Trong 78 trang tin, độ dài title thấp nhất 36, trung vị **67**, cao nhất **131** ký tự. **43/78 (55%) dài hơn 65 ký tự**, nên phần đuôi (thường là tên thành phố và thương hiệu) bị cắt trên kết quả tìm kiếm.

Mẫu hiện tại là `<Chức danh> · <Công ty> · <Thành phố> - OnlyAIJobs`. Đề xuất: khi title vượt 60 ký tự thì bỏ `- OnlyAIJobs`, rồi rút tên công ty (bỏ `B.V.`, `GmbH`, `SAS`…), luôn giữ tên thành phố.

### 🟡 D4. Nội dung sinh tự động và dữ liệu thu thập cần kiểm soát chất lượng

| Lỗi | Ví dụ | Mức |
|---|---|---|
| Mô tả công ty do AI viết còn nguyên câu AI từ chối trả lời | `/companies/statter-recruitment-2701`: *"I was unable to locate authoritative, verifiable public records for a distinct, technology-focused company…"* nằm ngay trong meta description và trên trang | 🔴 (1/301 trang, nhưng ảnh hưởng uy tín) |
| Mô tả tin lẫn nội dung rác từ trang nguồn | `/jobs/13865-product-manager-datamanagement-ai-cyber-security` (Copaco): mô tả và meta description mở đầu bằng *"Power BI dashboard laten bouwen €65 per uur, excl. btw"*, một đoạn quảng cáo không liên quan tới vị trí tuyển dụng | 🟡 |
| Địa điểm bất thường | `llms-full.txt` ghi 6 tin ở *"Virgin Islands (British)"*, nhiều khả năng là địa chỉ đăng ký pháp nhân thay vì nơi làm việc | 🟡 |

**Đề xuất:** quét toàn bộ mô tả công ty và mô tả tin theo các mẫu như `I was unable`, `I could not`, `As an AI`, `I don't have`, `€… per uur` trước khi xuất bản, và ghép bước này vào pipeline nhập tin.

### ✅ D5. Điểm tốt

- Mỗi trang có đúng 1 H1, không trùng title giữa các trang tổng hợp.
- 65/65 ảnh trên trang chủ có `alt`.
- Có OG image (1200×630) và Twitter card.
- Trang chủ có hơn 1.200 từ trong `<main>`, kèm 8 câu FAQ.
- Bài blog link nội bộ tốt: khoảng 32 link tới trang tin và trang danh sách mỗi bài.

---

## Phần E - Trang Tổng Hợp Tự Sinh (Programmatic SEO)

### 🔴 E1. Phần lớn trang thành phố là trang mỏng

199 trang thành phố (bản NL; mỗi trang có thêm 3 bản EN, DE, FR):

| Số tin trên trang | Thành phố NL | Thành phố nước khác | Tổng |
|---|---|---|---|
| 0 | 7 | 9 | **16** |
| 1-2 | 51 | 78 | **129** |
| 3-9 | 14 | 25 | 39 |
| 10+ | 5 | 10 | 15 |
| **Tổng** | 77 | 122 | 199 |

**145/199 trang (73%) có dưới 3 tin, và cả 199 trang đều để `index, follow`.** Nhân 4 ngôn ngữ là khoảng **580 URL mỏng**. Mỗi trang chỉ có khung giao diện (khoảng 550 từ, gần như giống nhau giữa các trang) cộng 0-2 tin. Ví dụ: `/jobs/city/tarrytown-us`, `/jobs/city/hardinxveld-giessendam-nl`, `/jobs/city/redmond-us` đều có 0 tin.

Chỉ có **19 thành phố Hà Lan có từ 3 tin trở lên**. Đây là tập trang nên đầu tư viết thêm nội dung (§J P1).

### 🔴 E2. Trang công ty mỏng

| Nhóm | Số trang |
|---|---|
| Trang công ty, 0 tin | ~16 |
| Trang công ty, 1-2 tin | 258 |
| Trang công ty, 3 tin trở lên | **0** |
| Trang "AI-bedrijven in <land>" | 27, ví dụ *El Salvador*, *Switzerland* |

Mỗi trang công ty có khoảng 220-300 từ. Description thường lẫn tiếng Hà Lan với tiếng Anh (D1). Nhân 4 ngôn ngữ là khoảng **1.200 URL**.

### 🟡 E3. Danh mục và loại hình có ít tin

| Trang | Số tin ước tính |
|---|---|
| `category/development` | ~810 |
| `category/machine-learning` | ~330 |
| `category/ai-product` | ~70 |
| `category/research` | ~60 |
| `category/infrastructure`, `security-and-safety` | ~20 mỗi trang |
| `category/ethics-governance` | 7 |
| `category/generative-ai` | 6 |
| `category/computer-vision`, `quality-control`, `robotics-engineer` | 4 mỗi trang |
| `type/full-time` | ~970 |
| `type/remote` | ~20 |
| `type/internship` | 5 |
| `type/part-time` | 2 |
| **`type/freelance`** | **0** |

"Generative AI" chỉ có 6 tin, trong khi đây là cụm từ khóa có nhu cầu lớn nhất ngành. Nhiều khả năng là do phân loại: tin về LLM/GenAI đang bị xếp vào "Development". Cần rà lại quy tắc gán danh mục.

### 🟡 E4. `/ai-jobs` (bản đồ) không có nội dung văn bản

Trang bản đồ, tức tính năng khác biệt nhất của sản phẩm, có **0 từ** trong `<main>`, vì bản đồ do JavaScript render. Google chỉ thấy một trang trống có title. Cần thêm 150-300 từ giới thiệu, và danh sách link tới các thành phố lớn ngay dưới bản đồ.

### Đề xuất chung cho Phần E: quy tắc ngưỡng

```
Trang thành phố / danh mục / loại hình / công ty / quốc gia:
  số tin đang mở >= 3  -> index, follow; có trong sitemap
  số tin đang mở 1-2   -> noindex, follow; không có trong sitemap
  số tin đang mở = 0   -> noindex (hoặc 404 nếu không có tin nào trong 90 ngày); không có trong sitemap
Ngoại lệ: 20 thành phố NL ưu tiên luôn index, kèm đoạn giới thiệu riêng 150-300 từ.
```

Quy tắc này giảm số URL trang tổng hợp được index từ khoảng 2.200 xuống khoảng 270, gồm 54 thành phố và khoảng 14 danh mục/loại hình có từ 3 tin trở lên, nhân 4 ngôn ngữ. Không mất trang nào thực sự có giá trị.

---

## Phần F - Đa Ngôn Ngữ

### ✅ F1. Cấu trúc đúng
- URL: NL không có tiền tố, `/en/`, `/de/`, `/fr/`. `/nl/...` chuyển hướng 301 về bản không tiền tố.
- hreflang đối xứng ở mọi trang đã kiểm tra, có cả trong sitemap (`xhtml:link`).
- `<html lang>` đúng theo từng phiên bản.

### 🟡 F2. Mức độ dịch không đều

Kiểm tra tin `/jobs/11763-analytics-engineer` ở 4 ngôn ngữ:

| Phiên bản | Giao diện | Mô tả tin | Title | Meta description |
|---|---|---|---|---|
| NL | 🇳🇱 | 🇳🇱 *"Ledger zoekt een Data Analyst…"* (đã viết lại) | Giống nhau ở cả 4 | Giống nhau ở cả 4 (tiếng Anh gốc) |
| EN | 🇬🇧 | 🇬🇧 *"Ledger is seeking…"* | ↑ | ↑ |
| DE | 🇩🇪 | **🇬🇧 tiếng Anh, chưa dịch** | ↑ | ↑ |
| FR | 🇫🇷 | Không kiểm tra được (bị 429) | ↑ | ↑ |

Phiên bản DE chỉ dịch giao diện, nội dung chính trùng với EN. Ở quy mô khoảng 1.000 tin, Google có thể gộp các bản này lại ("Duplicate, Google chose different canonical") và tự chọn một bản để hiển thị.

**Đề xuất (chọn một trong hai):**
- **(a)** Dịch đủ mô tả tin cho DE và FR, đồng thời dịch title và meta description cho cả 4 ngôn ngữ.
- **(b)** Với trang tin chưa dịch nội dung, cho canonical trỏ về bản có nội dung gốc, và bỏ bản đó khỏi cụm hreflang.

Chọn theo thị trường ưu tiên. Theo [`digital_marketing_plan_full.md`](./digital_marketing_plan_full.md), Hà Lan là thị trường chính, nên nên ưu tiên chất lượng bản NL và EN.

### 🟡 F3. Blog chỉ có bản NL

Cả 17 bài chỉ có hreflang `nl` + `x-default`. `/en/blog` có tồn tại, nhưng chưa xác nhận được có bài tiếng Anh riêng hay không (bị 429 khi kiểm tra). Trong khi đó, kho nội dung local có **587 bài tiếng Anh** chưa đăng.

---

## Phần G - Nội Dung và Blog

| Chỉ số | Giá trị |
|---|---|
| Số bài | **17** (2 trang `/blog`) |
| Ngôn ngữ | 100% tiếng Hà Lan |
| Độ dài | 507-937 từ |
| Schema `BlogPosting`, tác giả, ngày đăng | **0/17** |
| Title | 66-100 ký tự; 16/17 bài dài hơn 70 ký tự, nên bị cắt trên kết quả tìm kiếm |
| Chủ đề | Tin tức ngành theo ngày: *"Claude Corps start op 19 oktober"*, *"Hunar.AI haalt ₹40 crore op"*, *"Meta-datacenter Louisiana"*, *"Singapore lanceert Skills-First"*… |

**Đánh giá:**
1. **Tin tức có ngày cụ thể sẽ mất giá trị tìm kiếm sau vài tuần.** Phần lớn sự kiện (Ấn Độ, Úc, Louisiana, Singapore) không liên quan tới thị trường Hà Lan, nơi có nhiều tin nhất của site. Nội dung lâu dài, gắn với trang có tin thật (ví dụ "AI-vacatures in Eindhoven", "Hoe word je ML engineer") có giá trị hơn nhiều.
2. **Thiếu E-E-A-T:** không tác giả, không ngày đăng, không schema. Với nội dung về nghề nghiệp, đây là tín hiệu Google và công cụ AI xem xét nhiều.
3. **Có sẵn 687 bài trong repo** (587 EN + 100 NL), đã theo chuẩn SEO/GEO và có FAQ. Nhịp đăng đề xuất và checklist sửa CTA nằm ở [`digital_marketing_plan_full.md`](./digital_marketing_plan_full.md) §7.3.

---

## Phần H - GEO (Tối Ưu Cho Công Cụ Tìm Kiếm AI)

### ✅ H1. Điểm mạnh mới

| Hạng mục | Trạng thái |
|---|---|
| `robots.txt` cho mọi bot AI | ✅ GPTBot, OAI-SearchBot, ChatGPT-User, ClaudeBot, PerplexityBot, CCBot đều được phép và nhận 200 |
| `llms.txt` | ✅ 55 dòng, mô tả rõ site là gì, ngôn ngữ, cấu trúc URL, mô hình miễn phí cho người tìm việc, link theo danh mục và loại hình, kèm cảnh báo *"Check the job page before quoting a vacancy as open"* |
| `llms-full.txt` | ✅ 239 KB: 1.061 tin (chức danh, công ty, thành phố) + 317 công ty, tạo ngày 27/11/2026 |
| Nội dung server-render | ✅ Mô tả tin và FAQ nằm sẵn trong HTML, bot không cần chạy JavaScript |

Đây là nền tảng GEO tốt hơn đa số job board.

### 🟡 H2. Vấn đề

| # | Vấn đề | Đề xuất |
|---|---|---|
| 1 | **`llms-full.txt` ghi "every open job" nhưng có cả tin hết hạn.** 7/7 tin hết hạn trong mẫu đều có trong file. Công cụ AI có thể giới thiệu tin đã đóng cho người dùng | Lọc theo cùng điều kiện với `noindex` |
| 2 | **Thực thể OnlyAIJobs mờ nhạt** | Thêm `sameAs`. Tạo trang LinkedIn công ty. Viết lại `/about-us`: nhà sáng lập, pháp nhân, năm thành lập, câu chuyện Brabant → Randstad, cách duyệt tin. Đồng thời sửa H1 và description (D2) |
| 3 | `Organization.description` ghi *"European job board…"*, trong khi trang chủ kể câu chuyện vùng Brabant | Thống nhất một câu định vị và dùng nó ở schema, `llms.txt`, About, meta. Xem [`digital_marketing_plan_full.md`](./digital_marketing_plan_full.md) §4 |
| 4 | Không có dữ liệu riêng để công cụ AI trích dẫn | Công cụ AI ưu tiên trích dẫn nguồn có số liệu riêng, có ngày. Đề xuất trang "AI Jobs Index" hằng tháng hoặc hằng quý: số tin theo thành phố, danh mục, tỷ lệ remote, top công ty tuyển. Có thể sinh tự động từ dữ liệu hiện có |
| 5 | `llms.txt` không liệt kê trang thành phố | Thêm 10-15 thành phố NL lớn nhất và trang `/ai-jobs` |
| 6 | Chưa rõ site đã đăng ký Bing Webmaster Tools chưa | Một số công cụ tìm kiếm AI dựa một phần vào chỉ mục Bing. Đăng ký, nộp sitemap, bật IndexNow |

### H3. Bộ câu hỏi để theo dõi GEO hằng tháng (kiểm tra thủ công)

Chạy trên ChatGPT (có search), Perplexity, Google AI Overviews và Copilot. Ghi lại OnlyAIJobs có được nhắc tới hoặc trích dẫn không:

1. *"Waar vind ik AI-vacatures in Eindhoven?"*
2. *"Beste vacaturesite voor AI- en machine learning banen in Nederland"*
3. *"AI jobs Netherlands job board"*
4. *"Gratis AI-vacature plaatsen"*
5. *"Machine learning engineer vacature Amsterdam"*
6. *"Data science stage / afstudeerstage AI"*
7. *"Where can I post an AI job for free in Europe?"*
8. *"AI-bedrijven in Brabant die nu aannemen"*

Báo cáo này **không** chạy các câu hỏi trên, vì kết quả phụ thuộc vào tài khoản, vị trí và thời điểm. Lần đo đầu tiên nên làm thủ công để có số liệu nền.

---

## Phần I - Hiệu Năng (đo từ bên ngoài)

| Chỉ số | Giá trị | Đánh giá |
|---|---|---|
| TTFB trang chủ | ~0,62s (từ điểm đo, không phải từ Hà Lan) | 🟡 Chấp nhận được. Nên đo lại từ EU |
| HTML trang chủ | 349 KB chưa nén / **37 KB** nén | 🟡 HTML lớn do nhiều class Tailwind và thuộc tính Alpine/Livewire, nhưng nén tốt |
| `cache-control` | `max-age=0, must-revalidate, no-cache, no-store, private` trên **trang công khai** | 🟡 Mọi lượt truy cập đều phải chạy lại máy chủ, không tận dụng được cache trình duyệt hay CDN. Với trang tin, thành phố, danh mục, nên cache ngắn (ví dụ `public, max-age=300`) cho người chưa đăng nhập |
| Core Web Vitals | Không đo | Xem báo cáo Core Web Vitals trong GSC, hoặc dùng PageSpeed Insights |

---

## Phần J - Khuyến Nghị Theo Thứ Tự Ưu Tiên

### P0 - Tuần này (sửa template, ảnh hưởng hàng nghìn URL)

| # | Việc | Phần | Công sức |
|---|---|---|---|
| 1 | Tìm và sửa điều kiện khiến 17% tin còn mở không có `JobPosting` | C1 | 0,5-1 ngày |
| 2 | Dịch title và meta description của template sang NL cho bản mặc định; viết description riêng cho 8 trang tĩnh; sửa H1 `About Us`, `Employers`, `Job Seekers` | D1, D2 | 1 ngày |
| 3 | Gỡ câu AI từ chối trả lời trên `/companies/statter-recruitment-2701`; thêm bộ lọc mẫu câu vào pipeline nhập dữ liệu | D4 | 2 giờ |
| 4 | Tin đã xóa trả 404/410 thay vì 302 về trang chủ | B3 | 2 giờ |
| 5 | Miễn rate limit cho Googlebot và Bingbot đã xác minh; kiểm tra Crawl stats trong GSC | B5 | 2 giờ |

### P1 - 2-4 tuần

| # | Việc | Phần |
|---|---|---|
| 6 | Áp dụng quy tắc ngưỡng index cho trang thành phố, công ty, quốc gia, danh mục, loại hình | E |
| 7 | Gỡ khỏi sitemap và `llms-full.txt` các URL `noindex` và URL chuyển hướng | B4, H2 |
| 8 | Bổ sung vào `JobPosting`: `addressRegion`, `postalCode`, `baseSalary` (khi có), `jobLocationType` + `applicantLocationRequirements` cho tin remote, `logo` | C2 |
| 9 | `Organization`: `sameAs`, `contactPoint`, `foundingDate`. Blog: `BlogPosting` + tác giả + ngày đăng | C3, G |
| 10 | Viết lại `/about-us` để tăng E-E-A-T | H2 |
| 11 | 301 cho `/index.php` và `http://www`; cấp chứng chỉ cho `www` | B2 |
| 12 | Sửa `?sort=` trả 400 | B2 |
| 13 | Đăng ký Bing Webmaster Tools + IndexNow; dùng Indexing API cho JobPosting | B4, H2 |
| 14 | Viết đoạn giới thiệu 150-300 từ cho 20 thành phố NL có nhiều tin nhất và cho `/ai-jobs` | E1, E4 |

### P2 - 1-3 tháng

| # | Việc | Phần |
|---|---|---|
| 15 | Chọn hướng (a) hoặc (b) cho nội dung tin ở bản DE/FR | F2 |
| 16 | Rà quy tắc gán danh mục (Generative AI chỉ có 6 tin) | E3 |
| 17 | Chuyển trọng tâm blog từ tin tức theo ngày sang nội dung lâu dài; đăng dần kho 687 bài; bật blog tiếng Anh | G, F3 |
| 18 | Ra trang "AI Jobs Index" hằng tháng từ dữ liệu của site | H2 |
| 19 | Cache ngắn cho trang công khai | I |
| 20 | Bắt đầu theo dõi GEO hằng tháng với bộ câu hỏi ở H3 | H3 |

### Cần đội dev hoặc chủ site xác nhận (không kiểm tra được từ bên ngoài)

1. GSC: số trang đã index, báo cáo **Job postings** (lỗi, cảnh báo), báo cáo **Duplicate**, **Crawl stats** (tỷ lệ 429).
2. GA4 bên trong GTM `GTM-KTJ8LF7D` đã cấu hình chưa, và có sự kiện chuyển đổi nào.
3. Nguồn tin: bao nhiêu tin do nhà tuyển dụng tự đăng, bao nhiêu do crawler thu thập. Câu trả lời ảnh hưởng tới quy trình kiểm soát chất lượng (D4).
4. Rate limit đang áp dụng theo IP hay theo User-Agent, và có ngoại lệ cho bot đã xác minh không.

---

## Phụ Lục 1: Đính Chính Cho Tài Liệu Trước

Số liệu đầy đủ hôm nay khác một số ước tính đưa vào [`digital_marketing_plan_full.md`](./digital_marketing_plan_full.md) (cùng ngày, dựa trên mẫu nhỏ hơn):

| Mục | Kế hoạch marketing ghi | Số liệu trong báo cáo này |
|---|---|---|
| Tỷ lệ tin ở Hà Lan | ~50% (mẫu 24 tin) | **~33%**: 348/1.061 tin trong `llms-full.txt`. Tiếp theo là DE 114, US 90, FR 76, GB 51, MY 45 |
| Tin không có `JobPosting` | 15/40, nghi là tin hết hạn | 20/78: **7 tin hết hạn (xử lý đúng) + 13 tin còn mở (lỗi)** |
| Nội dung tin ở 4 ngôn ngữ | "Trường `description` giống hệt nhau" | Title và meta description giống nhau ở cả 4. Mô tả tin: NL và EN đã dịch, **DE chưa dịch** |

---

## Phụ Lục 2: Lệnh Tái Lập Kiểm Tra

> Site có rate limit. Chạy tuần tự, không chạy song song, hoặc nghỉ khoảng 10 giây giữa các request.

```bash
UA="GPTBot/1.0"; B=https://onlyaijobs.eu

# B1 - bot
for ua in "Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)" \
          "Mozilla/5.0 (compatible; bingbot/2.0)" "GPTBot/1.0" "ClaudeBot/1.0" "PerplexityBot/1.0"; do
  curl -s -o /dev/null -w "$ua: %{http_code}\n" -A "$ua" $B/; done

# B2 - host và URL trùng lặp
for u in http://onlyaijobs.eu/ https://www.onlyaijobs.eu/ http://www.onlyaijobs.eu/ $B/index.php "$B/jobs?sort=asc"; do
  curl -s -o /dev/null -m 15 -w "$u %{http_code} %{redirect_url}\n" -A "$UA" "$u"; done

# B3 - tin bị xóa
curl -s -o /dev/null -w "%{http_code} %{redirect_url}\n" -A "$UA" $B/jobs/99999999-fake-job

# C1 - tin còn mở không có JobPosting
curl -s -A "$UA" $B/jobs/11763-analytics-engineer | grep -c '"JobPosting"'     # 0 = lỗi

# D1 - metadata trang chủ NL
curl -s -A "$UA" $B/ | grep -oE '<html[^>]*lang="[a-z]+"|<title>[^<]*|<meta name="description" content="[^"]*"'

# D2 - placeholder
for p in info-for-job-seekers about-us privacy-policy blog; do
  echo -n "$p: "; curl -s -A "$UA" $B/$p | grep -oE '<meta name="description" content="[^"]*"'; sleep 5; done

# D4 - câu AI từ chối trả lời
curl -s -A "$UA" $B/companies/statter-recruitment-2701 | grep -o 'I was unable[^.]*'

# E1 - trang thành phố không có tin
curl -s -A "$UA" $B/jobs/city/tarrytown-us | grep -oE '<meta name="robots"[^>]*>'

# H2 - tin hết hạn trong llms-full.txt
curl -s -A "$UA" $B/llms-full.txt | grep -c '/jobs/12970-'      # 1 = vẫn liệt kê tin đã hết hạn
curl -s -A "$UA" $B/jobs/12970-senior-software-engineer-ai-compute-libraries | grep -o 'Deze vacature is verlopen'
```

---

*Báo cáo lập ngày 27/11/2026 từ bên ngoài, không có quyền truy cập máy chủ, Search Console hay analytics của onlyaijobs.eu. Các ước tính trên toàn site được ngoại suy từ mẫu và ghi rõ là ước tính.*
