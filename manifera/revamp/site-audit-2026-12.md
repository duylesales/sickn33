# manifera.com - Đánh giá toàn site & đề xuất revamp

- **Ngày quét:** 14/12/2026
- **Phạm vi:** 137 URL trong sitemap (30 trang chính, 27 portfolio, 12 testimonial, 51 trang "technology", 2 tin tuyển dụng, 15 trang danh mục). Không gồm 527 bài blog (đã đánh giá riêng trước đó).
- **Cách làm:** tải HTML thật của từng trang bằng curl (tất cả trả 200), bóc title, meta, H1-H3, số từ, schema, alt ảnh; đo trùng lặp nội dung giữa các trang (6-gram); đọc toàn văn các trang chính.
- **Chưa đo:** tốc độ tải (cần PageSpeed Insights), dữ liệu Search Console / GA4, nội dung chỉ hiện sau khi chạy JavaScript.
- **File kèm:** [site-inventory-2026-12.md](site-inventory-2026-12.md) (137 URL + hành động đề xuất từng URL) · [about-us-audit-2026-12.md](about-us-audit-2026-12.md) (riêng trang About Us)
- **Lưu ý kỹ thuật:** trang About Us hiển thị từ template của theme `manifera3`, không phải từ nội dung editor. Nhiều trang dịch vụ dùng cùng theme, nên trước khi sửa trang nào cần kiểm tra trang đó lấy nội dung từ editor hay từ template.

---

## 1. Tóm tắt: 10 việc quan trọng nhất

| # | Vấn đề | Mức | Trang |
|---|---|---|---|
| 1 | **Thông tin công ty mâu thuẫn giữa các trang**: trụ sở là Singapore, Việt Nam hay Amsterdam; 9 năm, "hơn 10 năm" hay từ 2014 (= 12 năm); 160 dự án / 120 khách hay "100 dự án / 50 khách" | Cao | Home, About, Way of working, Remote, Portfolio, Services, Migration |
| 2 | **Trang Migration có nội dung chưa hoàn thiện đang public**: "ISO…, NEN…." chưa điền, tên file "Screenshot from 2025-05-23 09-08-30" hiện ra như chữ, câu cụt "of these applications on different hosting platforms." | Cao | /services/migration-to-nl-euro-cloud(-en)/ |
| 3 | **Privacy Policy không đạt GDPR** và **không thấy cookie banner** trong khi site chạy Google Analytics/GTM. Với thị trường Hà Lan đây là rủi ro pháp lý, không chỉ là SEO. | Cao | /privacy-policy/, toàn site |
| 4 | **3 cặp trang trùng 93-97%** đều đang index, menu còn trỏ vào bản lỗi | Cao | contact-us1, setting-up-your-team, webshop-development |
| 5 | **~80 trang mỏng/rỗng đang index**: 51 trang technology chỉ có tiêu đề, 12 trang testimonial, 8 archive danh mục rỗng | Cao | /technology/*, /testimonial/*, /portfolio-category/*, /job-category/* |
| 6 | **Hai trang tốt nhất site không có trong menu**: /dedicated-team/ và /ai-powered-saas-product-engineering/ (thiết kế mới, nội dung rõ, có FAQ) | Cao | Menu chính |
| 7 | **5 trang /remote/ "mồ côi"** (không có trong menu), văn phong AI sáo rỗng, tự ăn từ khoá lẫn nhau, có tuyên bố khó kiểm chứng (pentest, intrusion detection, "all with university degrees") | Trung bình | /remote/* |
| 8 | **Lỗi SEO cơ bản lặp lại**: H1 rỗng ở 12 trang, nhiều H1 ở 20+ trang; title lộ số thứ tự nội bộ ("02-Portfolio page", "04-Blog Posts", "06-Privacy Policy"); 4 case study bị copy nhầm meta description | Trung bình | Nhiều trang |
| 9 | **Nội dung lỗi thời**: công cụ đã khai tử (Skype, Google Hangouts, Pivotal Tracker), Windows Phone, Cordova/Phonegap/Titanium, giải thưởng 2019 làm điểm nhấn hero | Trung bình | Way of working, Mobile, Web app, Home |
| 10 | **Homepage không có H1 đúng nghĩa** (H1 là "Experiences of our clients working with us"), hero không nói Manifera dành cho ai, không nhắc Amsterdam/Hà Lan | Trung bình | / |

---

## 2. Vấn đề toàn site

### 2.1 Thông tin công ty không nhất quán

Đây là vấn đề lớn nhất về độ tin cậy (E-E-A-T). Khách hàng Hà Lan đọc 2 trang sẽ thấy 2 câu chuyện khác nhau.

| Thông tin | Các phiên bản đang hiển thị |
|---|---|
| Trụ sở | "headquarter is situated in Singapore" (Way of working FAQ) · "the main office in Vietnam" (/remote/developer/) · "offices in Singapore and Ho Chi Minh City" (About, Way of working) · "Based in Vietnam" (/remote/frontend-developer/) · "Or call Amsterdam" (/dedicated-team/) |
| Số năm | "9 Years in Operation" (Home, About) · "In 9 years of operation" (Portfolio, Services) · "over 10 years" (Migration) · "Since 2014" (Dedicated team, AI SaaS) |
| Quy mô | "160 Applications / 120 Global clients" (Home, About, Portfolio) · "around 50 clients… more than 100 projects" (Way of working FAQ) |
| Kinh nghiệm dev | "average of 5+ years" (/remote/team/) · "ranges from 1 to 20+ years" (Way of working) |
| Số điện thoại footer | Chỉ có +65 (Singapore), dù khách mục tiêu ở Hà Lan |
| Mô hình hợp tác | 4 mô hình gồm "Vouchers" (Way of working) · 3 mô hình (Dedicated team) |

**Đề xuất:** lập một "brand fact sheet" (1 trang) làm nguồn duy nhất, rồi thay ở tất cả các trang. Dùng "Since 2014" thay cho "X years" để không phải sửa hằng năm. Bản đề xuất:
- Founded 2014 · Dutch management (Amsterdam, Herengracht 420) · Engineering in Ho Chi Minh City · Singapore entity (nếu còn hoạt động)
- 160+ applications · 120+ clients · 30+ engineers (cần xác nhận còn đúng)

### 2.2 Menu và footer

- Menu "About Us" có mục con "About Us" lặp lại.
- Menu dịch vụ trỏ vào **/services/webshop-development/**. Đây là bản lỗi: heading ghi "Our web app development services", khối "Unique and branded webshop" lặp 3 lần. Footer lại trỏ vào bản tốt /services/web-shops-ecommerce-development/.
- /dedicated-team/ và /ai-powered-saas-product-engineering/ không có trong menu hay footer.
- Footer "Careers" trỏ /careers/ rồi redirect sang /about-us/careers/. Nên trỏ thẳng URL đích.
- Footer chỉ liệt kê 3 dịch vụ, thiếu Web app, Mobile, Cloud migration, AI SaaS.

**Menu đề xuất:**
```
Services ▾                    How we work ▾              Work        About ▾          Insights   [Contact]
  Dedicated teams               Our way of working         Portfolio   About Manifera   Blog
  Custom software               Engagement models &                    Technologies
  AI-powered SaaS               pricing (/dedicated-team/)             Careers
  Web apps / Mobile apps        Setting up your team
  E-commerce
  EU cloud migration
```

### 2.3 SEO kỹ thuật

| Vấn đề | Chi tiết | Cách sửa |
|---|---|---|
| H1 rỗng | 12 trang có thẻ `<h1>` trống: Technologies, Setting up offshore team, AI SaaS, Contact, Dedicated team, Offshore, Mobile, Web app, Webshop, 2 trang Migration | Sửa template: tiêu đề trang chính vào H1 |
| Nhiều H1 | Careers (3), AI SaaS (2), Dedicated team (2), nhiều portfolio (2 đến 5) | Mỗi trang 1 H1, còn lại hạ xuống H2 |
| Title lộ số nội bộ | "Our partners and clients - 02-Portfolio page", "Checking out new 04-Blog Posts here", "Manifera 05-Contact", "06-Privacy Policy" (cả H1), "07-Terms of Service" (cả H1) | Viết lại title trong Yoast; đổi tên trang trong WP |
| Meta description copy nhầm | InsurOpti dùng mô tả của My Reading Room; Maployer dùng mô tả "Cycling Without Age"; Statler dùng mô tả của CFLW; Zeres dùng mô tả của Young Cruises | Viết lại 4 meta + excerpt |
| Trang trùng | contact-us1 ≈ contact-us (97%), setting-up-your-team ≈ setting-up-your-offshore-team (97%), webshop-development ≈ web-shops-ecommerce-development (93%) | 301 bản phụ về bản chính |
| Trang mỏng đang index | 51 technology, 12 testimonial, 4 portfolio-category, 4 job-category | Yoast: tắt "Show in search results" cho các post type/taxonomy này (noindex + tự rời sitemap) |
| robots.txt mâu thuẫn sitemap | robots chặn `/category/` nhưng category-sitemap.xml vẫn khai báo 7 trang | Chọn 1: bỏ khỏi sitemap, hoặc bỏ dòng Disallow |
| Trang tiếng Hà Lan | /services/migration-to-nl-euro-cloud/ là tiếng Hà Lan nhưng `lang="en-US"`, không có hreflang | Thêm `lang="nl"` + hreflang nl/en giữa 2 bản |
| Schema | Homepage không có Organization / WebSite schema; Dedicated team không có WebPage schema | Bật Organization schema trong Yoast (logo thật, địa chỉ Amsterdam, sameAs LinkedIn) |
| og:image | Offshore page dùng icon `arrow-right-alt.svg`; nhiều trang dùng logo 2020 | Tạo ảnh share 1200×630 cho mỗi trang chính |
| Alt ảnh | Web app 35/55 ảnh thiếu alt, Mobile 17/35, Home 13/43, Webshop 13/33 | Bổ sung alt mô tả (logo khách: tên công ty) |
| Hiệu năng (cần đo) | Homepage tải 27 script + 14 stylesheet; archive portfolio-category nặng 370-590 KB HTML dù gần như không có chữ | Đo PageSpeed, gộp/defer script |

### 2.4 Pháp lý & niềm tin (nên ưu tiên)

- **Cookie consent:** HTML có Google Analytics/GTM nhưng không thấy dấu hiệu cookie banner (Complianz, CookieYes, Cookiebot…). Cần kiểm tra bằng trình duyệt. Nếu đúng là chưa có, với khách và cơ quan bảo vệ dữ liệu Hà Lan (Autoriteit Persoonsgegevens) đây là lỗi tuân thủ.
- **Privacy Policy** thiếu các phần GDPR yêu cầu: ai là đơn vị kiểm soát dữ liệu (tên pháp nhân + địa chỉ), cơ sở pháp lý xử lý, thời gian lưu, quyền của người dùng (truy cập, xoá, phản đối), quyền khiếu nại, danh sách bên xử lý (Google Analytics…), chuyển dữ liệu ra ngoài EU (sang Việt Nam/Singapore). Còn có mâu thuẫn: ghi "We do not share any information… with other third parties" nhưng ngay trên lại nói gửi dữ liệu cho bên thứ ba để quảng cáo. Mục "5" đánh số 2 lần, không có ngày cập nhật, còn nhắc manifera.nl.
- **Terms of Service** áp dụng luật Singapore. Cần xác nhận với pháp lý nếu hợp đồng giờ ký qua pháp nhân Hà Lan.
- Một số trang khẳng định điều cần kiểm chứng: "regular security audits and penetration testing", "firewalls, intrusion detection systems" (/remote/developer/), "Encryption of data both in transit and at rest" (/remote/team/), "all with university degrees". Nếu không chứng minh được, nên bỏ hoặc viết mềm lại. Đây cùng nguyên tắc đã áp dụng khi dọn số liệu giả trong blog.
- **Không phải luật sư:** phần Privacy/Terms nên được người có chuyên môn pháp lý duyệt.

---

## 3. Đánh giá theo nhóm trang

### 3.1 Homepage `/`

**Tốt:** có 13 testimonial thật có tên người (Vodafone, MO Batteries, Statler, Kilimo, EuroCham, TNO…). Đây là tài sản mạnh nhất của site. Có đoạn AI-assisted development và local AI models, phù hợp xu hướng.

**Cần sửa:**
- H1 là "Experiences of our clients working with us". Cần H1 nói rõ giá trị, ví dụ: "Dutch-managed software teams, engineered in Vietnam".
- Hero: dòng "Software specialist in" lệch định dạng (chữ "s" in đậm, "pecialist" không đậm); "AI and how does AI help you" sai ngữ pháp; "using AI in in alignment" lặp chữ.
- Hai giải thưởng 2019 đang ở hero. Sau 7 năm nên chuyển xuống phần "Awards", hero dành cho đề xuất giá trị + CTA.
- Khối "Your use case" gắn tên và chức danh (Peter Blanchard - Development Manager, Chris Mayor - CTO, Alice de Lange - Project Manager, Michael Hamilton - Co-founder). Nếu đây là nhân vật minh hoạ thì người đọc dễ hiểu nhầm là khách thật. **Cần xác nhận.** Nếu không có thật: bỏ tên, chỉ giữ chức danh ("A development manager looking for…").
- "9 Years in Operation" → "Since 2014".
- Meta description chung chung ("cutting-edge software solutions"). Đề xuất: "Dedicated software teams and custom development for European SMEs. Dutch project management in Amsterdam, engineering in Ho Chi Minh City. 160+ applications since 2014."

### 3.2 Trang dịch vụ (6 trang + /services/)

Nhìn chung: bố cục cũ, nội dung na ná nhau (khối "Our benefits to your benefit" và "Our way of working 01-05" lặp ở 4 trang), không có giá hay mô hình hợp tác, không có FAQ, H1 rỗng.

| Trang | Lỗi riêng |
|---|---|
| /services/ | Nhãn "CUSTOMER SOFTWARE DEVELOPMENT" (đúng: Custom) lặp 4 lần; "In 9 years of operation" |
| Custom software | "Deployment & maintennance"; "helping your build"; use case "TNO Netherland", "Vodafone Europe and Africa" (dự án ở Fiji); khối "Our way of working" render 2 lần |
| Offshore teams | Nội dung khá ổn, đã có AI-assisted; og:image là icon mũi tên SVG; "well adverse in English" (đúng: well versed) |
| Mobile app | Còn "Windows Phone"; đoạn "Whether your web application…" copy từ trang web app; mô tả Zeres là của Young Cruises |
| Web app | Phần "Technologies" liệt kê stack MOBILE (Object-C, Cordova, Phonegap, Titanium, Cocos 2d), "moibile app"; "Next to taking care of the mobile app itself"; "Headless eCommerce" lặp 2 lần |
| Webshop (bản menu) | Bản lỗi, trùng 93%, cần 301 |
| Migration EN/NL | Xem mục 1 #2. Thêm: NL có lỗi "vetrouwd", "Vereende krachten", "Uivoering"; title "Migration to NL/Euro Cloud English". **Cần xác nhận dịch vụ với Bitscloud còn bán không**; nếu không thì gỡ |

**Đề xuất:** dùng /dedicated-team/ và /ai-powered-saas-product-engineering/ làm **khuôn mẫu thiết kế + văn phong** cho mọi trang dịch vụ. Hai trang này đã có: H1 rõ, số liệu "Since 2014", quy trình 4-5 bước, "Best when / Trade-offs" trung thực, FAQ, form có trường quốc gia EU. Mỗi trang dịch vụ mới nên có:
1. H1 + 1 câu giá trị + CTA
2. "Best for" (ai nên dùng)
3. Cách làm (3-5 bước)
4. 2-3 case study liên quan (có kết quả)
5. Stack hiện đại (bỏ công nghệ đã chết)
6. FAQ 4-6 câu (có FAQPage schema)
7. Form

### 3.3 Nhóm About (Way of working, Setting up team, Technologies, Careers)

- **Way of working:** nội dung đầy đủ nhất site (1.393 từ) nhưng lỗi thời:
  - Công cụ đã khai tử: Skype (Microsoft đóng 05/2025), Google Hangouts (đóng 2022), Pivotal Tracker (đóng 2025). Thay bằng Microsoft Teams, Google Meet, Slack, Jira, Linear, GitHub/GitLab.
  - FAQ "headquarter in Singapore", "around 50 clients… 100 projects" mâu thuẫn với các trang khác.
  - 4 mô hình (có Vouchers) trong khi /dedicated-team/ có 3. **Cần xác nhận Vouchers còn bán không.**
  - Đề xuất: giữ trang này cho **quy trình**, chuyển phần "Forms of engagement" sang /dedicated-team/ (đổi tên menu: "Engagement models & pricing") để không trùng.
- **Setting up your team:** 2 URL trùng 97%. Giữ /setting-up-your-offshore-team/ (menu trỏ vào), 301 bản kia. Sửa "AWe help you" (dư chữ A).
- **Technologies:** danh sách ổn và có mục AI (Qdrant, Chroma, OpenAI). Nên bỏ Cordova/jQuery khỏi vị trí nổi bật, thêm TypeScript, Next.js, Flutter, PostgreSQL, Kubernetes nếu team thật sự dùng. 51 trang /technology/* con chỉ có tiêu đề, gồm cả công nghệ chết (Bitcoin Abe, BitWasp, Smartwatch 2 APIs, PredictionIO, Simple Machine Forum) và slug sai chính tả ("intergration", "ngnix", "laravel-2") → noindex.
- **Careers:** 3 H1; chỉ 2 vị trí; trang tuyển dụng hiển thị sidebar "Suggested Posts" là bài blog cho khách (kể cả "The Staff Augmentation Delusion…"). Thêm JobPosting schema để lên Google for Jobs. Trang job-application không có meta description, nên noindex.

### 3.4 Landing page mới: /dedicated-team/ và /ai-powered-saas-product-engineering/

Hai trang tốt nhất site. Việc cần làm:
- Đưa vào menu và footer, và link từ các trang dịch vụ cũ.
- Sửa H1 rỗng / 2 H1.
- AI SaaS: hình minh hoạ "Your prototype → Your product" có ghi chú đùa "GPS is fake data", "SoC = random()", "Works on my laptop" ngay cạnh tên **"MO Batteries · fleet-management platform"**. MO Batteries là khách thật (Manifera làm front-end cho họ). Người đọc có thể hiểu là prototype của MO Batteries kém chất lượng. **Đề xuất đổi sang tên sản phẩm giả định.**
- Dedicated team: thêm Organization/WebPage schema; og:image riêng.

### 3.5 Nhóm /remote/ (5 trang)

| URL | Chủ đề | Vấn đề |
|---|---|---|
| /remote/ | Front-end dev | H1 về front-end nhưng URL chung chung; "thea General Data Protection Regulation" |
| /remote/developer/ | Remote dev | "main office in Vietnam"; FAQ hỏi về "front-end developers"; tuyên bố pentest/IDS |
| /remote/developer-unlock-excellence-with-manifera/ | Remote dev | Trùng chủ đề trang trên; CTA cuối ghi "Hire Remote Front-End Developers"; "propress" |
| /remote/frontend-developer/ | Front-end dev | Trùng chủ đề /remote/; "Based in Vietnam" |
| /remote/team/ | Remote team | "Manfera"; đoạn kết nói về "Cybersecurity… stay safe in the digital world" (copy từ trang khác, lạc đề) |

Văn phong kiểu AI cũ ("Elevate", "Unlock", "wizards", "painting with code", "armed to the teeth"), không có số liệu hay case cụ thể. Không có trang nào trong menu, có thể là landing page chạy quảng cáo.

**Đề xuất:** **trước khi xoá hay redirect, kiểm tra Search Console và Google Ads** xem trang nào có traffic hoặc đang chạy quảng cáo. Sau đó:
- Giữ tối đa 1-2 trang có traffic (thường là /remote/frontend-developer/), viết lại theo style /dedicated-team/.
- 301 các trang còn lại về /dedicated-team/ hoặc /services/offshore-software-development/.

### 3.6 Contact

- /contact-us1/ là bản cũ với **địa chỉ cũ** (Herengracht 280; Tan Binh District) mà vẫn được index → 301 về /contact-us/.
- /contact-us/: H1 rỗng; nên xếp Amsterdam lên đầu (đã đúng) và thêm giờ làm việc CET, email, link đặt lịch gọi.
- Captcha dạng giải toán bằng ảnh gây khó cho người dùng screen reader. Cân nhắc Cloudflare Turnstile hoặc honeypot.
- Lỗi trong quote: "www.eurcham.org.sg" (thiếu "o"). Đây là trích dẫn khách, chỉ sửa nếu khách đồng ý.

### 3.7 Portfolio (listing + 27 case)

- **Listing:** title "02-Portfolio page"; "In 9 years of operation"; excerpt Statler trùng CFLW, excerpt Zeres là của Young Cruises; tất cả hiển thị ngày "June 12, 2025" (do đăng lại), nên ẩn ngày.
- **Case study:** 380-840 từ; cấu trúc tốt (Solution / Services / Technologies / Benefits / Quote) nhưng "Benefits" toàn định tính, không có con số kết quả; H1 lộn xộn (0, 1, 2 hoặc 5 H1); 2-8 ảnh thiếu alt mỗi trang.
- Nhiều case cũ (2018-2021): InsurOpti blockchain, My Reading Room, Manifera Alert (app nội bộ, không phải dự án khách), Find Nearest Help, Straight Line Leadership, Cashmere Shawls.
- **Đề xuất:**
  1. Chọn 8-10 case chủ lực gắn với dịch vụ đang bán (CFLW, Statler, MO Batteries, Xpar Vision, Vodafone/VitiKart, Zeres, Kilimo, TNO, Upkeepa, Maployer).
  2. Template thống nhất: Khách hàng · Ngành · Quốc gia · Thời gian hợp tác · Quy mô team → Thách thức → Giải pháp → **Kết quả (số liệu khách cho phép công bố)** → Stack → Quote.
  3. Case cũ: giữ nhưng ẩn khỏi listing chính, hoặc noindex.
  4. Sửa 4 meta description copy nhầm (mục 2.3).

### 3.8 Testimonial (12 trang con)

- Mỗi trang chỉ là 1 câu quote đã hiện ở Home/Contact → noindex.
- Thông tin người nói không nhất quán: Mark van Staalduinen có slug "innovation-manager-at-tno", title "Founder and Director", còn trang Custom software ghi "Innovation Manager". Vincent Koster, Berend van Geffen, Elsbeth Nijhuis không ghi tên công ty.
- Đề xuất: bổ sung công ty, ảnh, link LinkedIn (nếu khách cho phép), và link sang case study tương ứng. Testimonial có tên công ty đáng tin hơn hẳn.

### 3.9 Blog listing

- Title "Checking out new 04-Blog Posts here - Manifera Software Company" → "Blog: software development insights for European SMEs - Manifera".
- **Rủi ro định vị:** bài nổi bật "The Staff Augmentation Delusion: Why Adding a Dedicated Development Team Accelerates Project Failure" phản bác chính dịch vụ chủ lực (dedicated team), lại hiện ở sidebar mọi trang tuyển dụng và technology. Đề nghị xem lại tiêu đề và góc nhìn bài này (ví dụ: "When adding developers slows a late project down, and how a dedicated team avoids it").

---

## 4. Kế hoạch triển khai

### Giai đoạn 0: sửa nhanh, rủi ro thấp (1-2 ngày)
- [ ] Migration EN/NL: xoá "ISO…, NEN….", tên file screenshot, câu cụt; sửa lỗi chính tả NL
- [ ] "9 Years" / "In 9 years" → "Since 2014" (Home, About, Portfolio, Services)
- [ ] Title/H1 bỏ "02-", "04-", "05-", "06-", "07-"
- [ ] 4 meta description + excerpt portfolio copy nhầm
- [ ] Lỗi chữ: "CUSTOMER SOFTWARE DEVELOPMENT", "maintennance", "moibile", định dạng "Software specialist", "in in", "AWe", "Manfera", "thea", "propress", "well adverse", "Windows Phone"
- [ ] Menu: trỏ eCommerce sang /services/web-shops-ecommerce-development/, bỏ "About Us" lặp, thêm Dedicated team + AI SaaS
- [ ] Footer: thêm SĐT Amsterdam +31, link Careers trỏ thẳng /about-us/careers/

### Giai đoạn 1: SEO kỹ thuật & pháp lý (1-2 tuần)
- [ ] 301: contact-us1 → contact-us; setting-up-your-team → setting-up-your-offshore-team; webshop-development → web-shops-ecommerce-development
- [ ] Yoast noindex: technology, testimonial, portfolio-category, job-category, job-application
- [ ] robots.txt / category sitemap: chọn một hướng
- [ ] Sửa H1 trong template theme (1 H1/trang)
- [ ] Organization schema (logo, địa chỉ Amsterdam, sameAs), JobPosting schema
- [ ] hreflang + lang="nl" cho trang Migration NL
- [ ] Cookie consent (kiểm tra trước) + Privacy Policy theo GDPR (pháp lý duyệt)
- [ ] Thống nhất brand fact sheet ở mọi trang

### Giai đoạn 2: viết lại nội dung (1-2 tháng)
- [ ] Homepage (H1, hero, use case, meta)
- [ ] About Us (theo about-us-audit-2026-12.md)
- [ ] 6 trang dịch vụ theo khuôn /dedicated-team/
- [ ] Way of working (công cụ, mô hình, FAQ)
- [ ] Gộp nhóm /remote/ (sau khi xem GSC/Ads)
- [ ] Portfolio: 8-10 case chủ lực theo template mới
- [ ] Hình minh hoạ AI SaaS: bỏ tên MO Batteries

### Giai đoạn 3: đo lường
- [ ] PageSpeed Insights cho Home + 3 trang dịch vụ (trước/sau)
- [ ] Search Console: theo dõi trang bị 301/noindex trong 4-6 tuần
- [ ] GA4: đặt conversion cho các form (Contact, Dedicated team, AI SaaS)

Mọi thay đổi trên WordPress làm ở bản nháp/staging trước, duyệt rồi mới đưa lên live.

---

## 5. Cần xác nhận trước khi làm

- [ ] **Số liệu chính thức:** 160+ ứng dụng, 120+ khách, 30+ kỹ sư còn đúng không? Trụ sở / pháp nhân ký hợp đồng là Hà Lan hay Singapore?
- [ ] **Khối "Your use case" ở homepage:** Peter Blanchard, Chris Mayor, Alice de Lange, Michael Hamilton là khách thật hay nhân vật minh hoạ?
- [ ] **Dịch vụ Migration (cùng Bitscloud)** còn bán không? Cloud provider đạt chứng chỉ ISO/NEN nào cụ thể?
- [ ] **Mô hình Vouchers** (80/120/160 giờ) còn bán không?
- [ ] **Tuyên bố bảo mật** (pentest định kỳ, intrusion detection, mã hoá at rest, "all with university degrees", "average 5+ years") có đúng và chứng minh được không?
- [ ] **Nhóm /remote/** có đang chạy quảng cáo hay mang traffic không? (cần quyền Search Console / Google Ads)
- [ ] **Testimonial:** công ty của Vincent Koster, Berend van Geffen, Elsbeth Nijhuis; chức danh đúng của Mark van Staalduinen; khách có đồng ý hiện logo/ảnh?
- [ ] **Ai sửa theme `manifera3`?** Nhiều thay đổi (H1, About, stats, menu) nằm trong template, không sửa được từ editor.
