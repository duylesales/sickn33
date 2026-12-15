# manifera.com - Gợi ý thêm cho revamp (ngoài lỗi từng trang)

- **Ngày:** 14/12/2026
- **Liên quan:** [site-audit-2026-12.md](site-audit-2026-12.md) (lỗi và kế hoạch sửa) · [page-00-index.md](page-00-index.md) (đánh giá từng trang)
- **Phạm vi file này:** các ý tưởng để site **mang về nhiều khách hơn và đáng tin hơn**, không chỉ sửa lỗi. Mỗi gợi ý ghi rõ dựa trên dữ liệu đã kiểm tra hay chỉ là đề xuất.

---

## Bảng ưu tiên nhanh

| # | Gợi ý | Tác động | Công sức | Mục |
|---|---|---|---|---|
| 1 | Viết lại llms.txt (đang tự sinh, lộ email cá nhân) | Cao (AI search) | Thấp | D |
| 2 | Hiển thị KvK + btw-nummer ở footer (nếu có pháp nhân NL) | Cao (pháp lý, niềm tin) | Thấp | C |
| 3 | Nhận quản lý hồ sơ GoodFirms + tạo Clutch + Google Business Profile Amsterdam, xin 5 review | Cao | Thấp | C |
| 4 | Trang "Team" với kỹ sư thật | Cao | Trung bình | C |
| 5 | Link nội bộ từ 527 bài blog về trang dịch vụ | Cao (SEO) | Trung bình | E |
| 6 | Phiên bản tiếng Hà Lan cho 4-5 trang chính | Cao (thị trường NL) | Trung bình | F |
| 7 | Khoảng giá tham khảo trên /dedicated-team/ | Cao (chuyển đổi) | Thấp (cần quyết định) | B |
| 8 | Trang "Security & IP" có nội dung thật + DPA mẫu | Trung bình | Trung bình | C |
| 9 | Đo lường chuyển đổi trước khi revamp (baseline) | Cao | Thấp | H |
| 10 | Quy trình ra mắt an toàn (bản đồ redirect, staging) | Cao (tránh mất traffic) | Thấp | I |

---

## A. Định vị & thông điệp

**Hiện trạng:** mỗi trang nói một kiểu. Trang cũ nhắm "SMEs and MNCs from all over the world", "Europe, ASIA". Trang mới (/dedicated-team/) có form chỉ hỏi quốc gia châu Âu (Netherlands, Belgium, Germany, EU/EEA, UK, Switzerland). Câu tầm nhìn của founder lại nhắc cả "European and South East Asian" companies.

**Đề xuất:**
1. **Chốt khách hàng mục tiêu (ICP)** bằng một câu, ví dụ: "SME và software/SaaS company ở Hà Lan, Bỉ, Đức cần thêm năng lực phát triển, 1 đến 10 kỹ sư, hợp tác dài hạn."
2. **3 trụ cột thông điệp**, lặp lại ở mọi trang:
   - *Dutch management:* cùng múi giờ châu Âu để họp, cùng văn hoá làm việc thẳng thắn, có văn phòng Amsterdam để gặp trực tiếp.
   - *Vietnamese engineering:* kỹ sư ở TP.HCM, chi phí hợp lý, nói tiếng Anh.
   - *Proven since 2014:* 160+ ứng dụng, khách như Vodafone Fiji, TNO, CFLW (hợp tác 10 năm).
3. **Điểm khác biệt so với nearshore** (Ba Lan, Ukraine, Romania) và so với Ấn Độ: Manifera nên tự trả lời "vì sao chọn Việt Nam qua một công ty do người Hà Lan quản lý". Đây là câu hỏi khách sẽ hỏi.
4. **Giờ làm việc chồng lấn:** Việt Nam là UTC+7, Hà Lan là UTC+1 (mùa đông) hoặc UTC+2 (mùa hè), nên lệch 5-6 giờ. Buổi sáng ở NL trùng buổi chiều ở VN. Nên ghi rõ số giờ chồng lấn thực tế của team (cần xác nhận) vì đây là nỗi lo số 1 của khách khi thuê offshore.

## B. Tăng chuyển đổi (từ người đọc thành khách hỏi giá)

1. **Một CTA chính thống nhất:** "Get a plan and budget estimation" (đã dùng ở /dedicated-team/). Hiện mỗi trang một kiểu ("Help me grow", "Build my product", "Hire Remote Front-End Developers Today", "Let's Talk", "Talk to our team").
2. **Khoảng giá tham khảo:** /dedicated-team/ giải thích "Why is there no price list". Khách B2B ngày càng muốn biết khoảng giá trước khi liên hệ. Có thể ghi dạng "A dedicated developer typically costs from €X per month, depending on seniority" hoặc chỉ ghi khoảng. **Đây là quyết định kinh doanh, cần anh/chị chốt.**
3. **Đặt lịch gọi trực tiếp** (Calendly, HubSpot Meetings, Microsoft Bookings) bên cạnh form: "Book a 30-minute call with our Amsterdam office".
4. **Form ngắn hơn ở trang thường, form đầy đủ ở /dedicated-team/.** Giữ câu "How did you hear about us?" (có lựa chọn ChatGPT, rất tốt để đo AI search).
5. **Tài liệu tải về để lấy lead** (đề xuất): "Offshore team checklist: 20 questions to ask before you hire", "Engagement model comparison (PDF)". Nội dung có thể lấy từ các bài blog sẵn có.
6. **Captcha:** thay captcha giải toán bằng ảnh bằng Cloudflare Turnstile hoặc honeypot, để dễ dùng hơn và không làm khách bỏ form.
7. **Nút liên hệ nhanh trên mobile** (sticky): gọi Amsterdam, gửi email.

## C. Niềm tin & bằng chứng (E-E-A-T)

1. **Trang "Our team"** với kỹ sư thật: ảnh, vai trò, số năm kinh nghiệm, stack. Với dịch vụ dedicated team, khách mua *con người*, nên đây là bằng chứng mạnh nhất. Hiện site không có trang nào giới thiệu đội ngũ ngoài founder.
2. **Founder hiện diện rõ hơn:** Herre Roelevink chỉ xuất hiện trong 1 quote và 2 testimonial. Nên có ảnh, tiểu sử ngắn, link LinkedIn, có thể 1 video 60 giây "Why I started Manifera".
3. **Review bên ngoài** (đã kiểm tra 14/12):
   - [GoodFirms](https://www.goodfirms.co/company/manifera): hồ sơ **chưa được nhận quản lý (unclaimed) và chưa có review nào**.
   - [FeaturedCustomers](https://www.featuredcustomers.com/vendor/manifera): mô tả cũ ("offices in Singapore and Vietnam").
   - Clutch: tìm không thấy hồ sơ Manifera.
   - **Đề xuất:** nhận quản lý GoodFirms, tạo hồ sơ Clutch, cập nhật FeaturedCustomers. Xin 5 khách thân (CFLW, Statler, MO Batteries, Kilimo, Zeres) để lại review. Khách Hà Lan thường kiểm tra Clutch trước khi liên hệ.
4. **Google Business Profile** cho văn phòng Herengracht 420: giúp hiện trên Google Maps và kết quả tìm kiếm tại Amsterdam. Thông tin tên, địa chỉ, điện thoại phải khớp 100% với website.
5. **KvK-nummer và btw-identificatienummer ở footer:** nếu Manifera có pháp nhân đăng ký tại Hà Lan, KvK cho biết số KvK phải có trên website, thư, báo giá, hoá đơn và email công việc ([KvK](https://www.kvk.nl/over-het-handelsregister/kvk-nummer-alles-wat-je-moet-weten/), [Ondernemersplein](https://ondernemersplein.overheid.nl/regels-voor-bedrijfscorrespondentie/)). Hiện site không hiển thị số KvK, btw hay số đăng ký Singapore (UEN) ở đâu cả. Nên xác nhận với kế toán hoặc pháp lý.
6. **Trang "Security & IP protection"** thay cho các tuyên bố rải rác ở trang /remote/: chỉ nêu những gì làm thật (NDA, GDPR, quyền truy cập, quản lý thiết bị, bàn giao source code, xử lý khi nhân sự nghỉ). Kèm **DPA (Data Processing Agreement) mẫu** để tải về, vì khách EU sẽ hỏi.
7. **Case study có số liệu:** xin khách 1-2 con số cho mỗi case (thời gian ra mắt, số người dùng, số năm hợp tác, quy mô team). Ví dụ đã có sẵn: CFLW hợp tác từ 2016, Statler từ 2018.
8. **Video testimonial:** 1-2 khách Hà Lan nói 30 giây tiếng Anh hoặc tiếng Hà Lan.

## D. Tìm kiếm bằng AI (ChatGPT, Perplexity, Google AI Overviews)

**Hiện trạng llms.txt** (https://www.manifera.com/llms.txt, kiểm tra 14/12): file tồn tại nhưng **tự sinh bởi plugin**:
- 637 dòng, chủ yếu là danh sách bài blog xếp theo bảng chữ cái, cùng mọi trang Testimonial và Technology (là những trang mỏng).
- Phần giới thiệu chỉ có "Offshore Software Development Team - Custom Software Development".
- Liên hệ là **email cá nhân** (vu@...).
- Còn 109 ký tự HTML chưa giải mã (`&#8217;`, `&#8220;`) trong tiêu đề.

**Đề xuất llms.txt viết tay**, ngắn gọn:
```
# Manifera
> Dutch-managed software development company. Dedicated development teams and custom
> software for European SMEs. Project management in Amsterdam, engineering in
> Ho Chi Minh City, Vietnam. Founded 2014. 160+ applications, 120+ clients.

## Services
- [Dedicated teams](https://www.manifera.com/services/offshore-software-development/): ...
- [Engagement models and pricing](https://www.manifera.com/dedicated-team/): ...
- [AI-powered SaaS product engineering](https://www.manifera.com/ai-powered-saas-product-engineering/): ...
## Company
- [About](https://www.manifera.com/about-us/) · [Contact](https://www.manifera.com/contact-us/) (email chung)
## Case studies
- [CFLW Cyber Strategies](...): dedicated team since 2016
## Key articles
- 10-20 bài blog tốt nhất, không phải toàn bộ 527 bài
```
Các việc khác:
- **Thông tin công ty nhất quán ở mọi nơi** (website, LinkedIn, GoodFirms, Clutch, Google Business): AI tổng hợp từ nhiều nguồn, nên nếu mỗi nơi ghi một trụ sở khác nhau thì AI sẽ trả lời sai.
- **Organization schema có `sameAs`** (LinkedIn, Facebook, GoodFirms, Clutch).
- **FAQPage schema** trên trang dịch vụ.
- **Theo dõi** số lead chọn "ChatGPT" trong form /dedicated-team/ mỗi tháng.

## E. Blog: biến 527 bài thành nguồn khách

**Hiện trạng** (post-sitemap.xml): 527 bài, 476 bài có lastmod năm 2026. Blog lớn nhưng site chưa tận dụng:
1. **Link nội bộ về trang dịch vụ:** mỗi bài nên có 1-2 link ngữ cảnh tới trang dịch vụ liên quan, cùng 1 khối CTA cuối bài theo chủ đề (bài về dedicated team dẫn tới /dedicated-team/, bài về e-commerce dẫn tới trang e-commerce). Có thể làm hàng loạt bằng script.
2. **Trang trụ cột (pillar):** mỗi dịch vụ có 1 trang hướng dẫn dài (ví dụ "The complete guide to hiring a dedicated development team in Vietnam") gom link tới 20-30 bài cùng chủ đề.
3. **Trang tác giả:** author-sitemap có 3 tác giả (Duy Le, Son Nguyen, Thuy). Thêm ảnh, vai trò, kinh nghiệm, LinkedIn để tăng E-E-A-T.
4. **Bài sự kiện cũ:** khoảng 23 bài có năm 2017-2022 trong URL, phần lớn là du lịch công ty và sinh nhật (Nha Trang 2017, Đà Lạt 2018, Vũng Tàu 2020, Christmas 2020…). Không có giá trị cho khách, nhưng **có giá trị cho tuyển dụng**: chuyển vào mục "Life at Manifera" trên trang Careers, và noindex nếu muốn.
5. **Bài có năm trong tiêu đề:** ví dụ "[Web development languages 2022]…" với URL chứa 2020, hay "4 Best eCommerce platforms to choose in 2020". Cần cập nhật nội dung và bỏ năm khỏi tiêu đề, hoặc gộp vào bài mới rồi 301.
6. **Tiêu đề phản bác dịch vụ chính:** xem page-24 ("The Staff Augmentation Delusion…"). Nên rà các tiêu đề kiểu "Delusion", "Scam", "Myth" ("A Software Development Company: The Fixed-Price Contract Scam" trong khi Manifera có bán Fixed price).

## F. Tiếng Hà Lan

**Hiện trạng:** trong 137 trang, chỉ có trang Migration là tiếng Hà Lan; không có hreflang; robots.txt vẫn chặn 2 URL /nl/ cũ.

**Đề xuất:** khách SME Hà Lan đọc tiếng Anh tốt, nhưng tìm kiếm thường bằng tiếng Hà Lan ("software laten ontwikkelen", "offshore development team", "app laten maken"). Nên làm bản NL cho 4-5 trang mang lại khách: Home, Dedicated team, Offshore teams, Custom software, Contact. Bản dịch phải do người bản ngữ duyệt. Cần kiểm tra plugin đa ngôn ngữ hiện có trên site trước khi chọn cách làm.

## G. Kỹ thuật & bảo trì

Đã kiểm tra 14/12:
| Mục | Hiện trạng | Đề xuất |
|---|---|---|
| WordPress | 7.1.5, có Site Kit by Google | Giữ cập nhật; ẩn thẻ `generator` (lộ phiên bản) |
| Page builder | Visual Composer + theme riêng `manifera3` | Trang mới (dedicated-team, AI SaaS) nên dùng chung 1 hệ khối (block/pattern) để người không phải dev sửa được nội dung |
| HSTS, X-Frame-Options, X-Content-Type-Options | Có | Giữ |
| Content-Security-Policy, Permissions-Policy | Không có | Bổ sung (thử ở chế độ report-only trước) |
| Referrer-Policy | `no-referrer-when-downgrade` | Đổi sang `strict-origin-when-cross-origin` |
| /.well-known/security.txt | 404 | Thêm (rẻ, hợp với công ty nói về bảo mật) |
| Trang 404 | Trả đúng mã 404 | Kiểm tra giao diện có gợi ý link và tìm kiếm |

Thêm:
- **Uptime monitor** (UptimeRobot hoặc Better Stack) cho trang chủ và form liên hệ.
- **Test form định kỳ** hằng tháng: gửi thử để chắc email lead vẫn đến (WP Mail SMTP đã có trên site).

## H. Đo lường (làm TRƯỚC khi revamp)

1. Ghi lại **baseline** 3 tháng gần nhất: traffic tự nhiên, số form gửi, trang nào mang lead, từ khoá top 20 (Search Console).
2. Đặt **GA4 event** cho từng form (contact, dedicated-team, AI SaaS, job application) và click số điện thoại/email.
3. Gắn nguồn lead vào CRM (hoặc tối thiểu 1 bảng tính): kênh, trang, ngành, quốc gia.
4. Dashboard 1 trang hằng tháng: lead, nguồn, trang chuyển đổi tốt nhất.

Nếu không có baseline thì sau revamp sẽ không biết là tốt lên hay xấu đi.

## I. Quy trình revamp an toàn

1. **Backup** toàn site + export nội dung trước khi bắt đầu.
2. **Bản đồ URL:** dùng [site-inventory-2026-12.md](site-inventory-2026-12.md); mỗi URL ghi rõ giữ, 301 về đâu, hay noindex. Không đổi URL của trang đang có traffic.
3. **Staging** có noindex + mật khẩu; kiểm tra trên mobile.
4. **Checklist ra mắt:** 301 hoạt động, sitemap cập nhật, robots.txt không chặn nhầm, form gửi được, GA4 nhận event, schema hợp lệ (Rich Results Test), tốc độ (PageSpeed).
5. **Sau ra mắt:** theo dõi lỗi 404 và crawl trong Search Console mỗi tuần, trong 6 tuần.
6. **Làm theo đợt:** sửa nhanh và SEO kỹ thuật trước, rồi nội dung, mỗi đợt 1-2 tuần, để dễ biết thay đổi nào ảnh hưởng ra sao.

## J. Quản lý nội dung về lâu dài

- **Brand fact sheet** (1 file): năm thành lập, văn phòng, số liệu, mô tả dịch vụ chuẩn 1 câu và 3 câu, ảnh logo. Mọi trang, profile và bài viết dùng chung file này.
- **Rà soát mỗi quý:** số liệu, testimonial, tin tuyển dụng, ảnh văn phòng, công cụ.
- **Mỗi trang có người phụ trách** (owner) và ngày "reviewed on".
- **Quy tắc nội dung** (đã áp dụng cho blog): không số liệu không nguồn, không case giả, không tuyên bố không chứng minh được.

---

## Cần xác nhận

- [ ] Khách hàng mục tiêu chính: chỉ Hà Lan/Benelux/DACH, hay cả Đông Nam Á?
- [ ] Có công bố khoảng giá không?
- [ ] Số giờ làm việc chồng lấn với giờ CET của team?
- [ ] Pháp nhân Hà Lan: số KvK và btw-id (nếu có)
- [ ] Email chung để công khai (thay email cá nhân trong llms.txt)
- [ ] Ai có quyền vào Search Console, GA4, Google Ads, GoodFirms?
- [ ] Kỹ sư nào đồng ý xuất hiện trên trang Team?
- [ ] Ngân sách và người dịch cho bản tiếng Hà Lan
