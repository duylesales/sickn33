# About Us (manifera.com/about-us/) - Đánh giá & kế hoạch revamp

- **Ngày đánh giá:** 11/12/2026
- **Trang:** https://www.manifera.com/about-us/ (WordPress page ID 8, tiêu đề nội bộ "03-About Us")
- **Sửa lần cuối:** 18/06/2025; phần lớn nội dung và ảnh từ 2020
- **Nguồn đánh giá:** nội dung đọc trực tiếp từ WordPress + Yoast head. Bản hiển thị trên trình duyệt chưa xem được (site trả 429), nên phần theme (H1, menu, footer) cần kiểm tra thêm.
- **Bản chụp:** [about-us-live-snapshot.md](about-us-live-snapshot.md) (trang hiển thị thật, 14/12) · [about-us-current-snapshot.md](about-us-current-snapshot.md) (nội dung editor, không hiển thị)

---

## ⚠ Đính chính 14/12/2026: trang hiển thị KHÁC nội dung trong WordPress editor

Đọc được trang thật (HTML trên website) ngày 14/12. Trang thật dùng **template riêng của theme**, không hiển thị nội dung Gutenberg của page ID 8. Muốn sửa trang này phải sửa template/theme (hoặc nơi theme lấy dữ liệu), không phải trình soạn thảo trang. Bản chụp trong `about-us-current-snapshot.md` là nội dung editor (không hiển thị).

Các mục trong bản đánh giá bên dưới cần hiểu lại như sau:

| Nhận định cũ (theo editor) | Thực tế trên trang |
|---|---|
| Không có H1 | Có H1 "Who we are?" |
| Không có số liệu | Có: 160 Applications · 30 Experts and growing · **9 Years in Operation** · 120 Global clients |
| Không có logo khách hàng | Có mục "Some of our Clients and Partners": Vodafone, TNO, Eurocham Singapore, Cybermarqty, adb DutchCham, LOGGIX, Hestec, CFLW Cyber Strategies, Cloud Ace, BLCC |
| Không nhắc Amsterdam | Có, nhưng ở đoạn "Our locations": "Just recently also Manifera in the Netherlands was established... Herengracht" |
| - | Có giải thưởng: UNDP Pacific-ASEAN Financial Innovation Challenge 2019; IMDA SGD Open Innovation Platform 2019 |
| Mục "WHY CHOOSE US" 5 ý | Mục "Reasons for choosing us" 6 ý (xem bên dưới) |

Vấn đề mới thấy trên trang thật:
- [ ] "9 Years in Operation" đã lỗi thời: thành lập 2014 → năm 2026 là 12 năm. Nên tính tự động hoặc ghi "Since 2014".
- [ ] Câu mở đầu (H1) vẫn chỉ nêu "offices in Singapore and Ho Chi Minh City"; Amsterdam chỉ xuất hiện sau như "Just recently".
- [ ] "We became a major tech hub and destination in the heart of the Netherlands, Singapore, Italy, Europe, Fiji, etc." - câu khó hiểu, liệt kê lẫn quốc gia/châu lục, "etc." - nên bỏ hoặc viết lại.
- [ ] "outsourcings software development company", "buzzling heart", "on course of continuing" - lỗi chính tả/ngữ pháp.
- [ ] Mục logo trộn "Clients and Partners" - cần chắc chắn được phép dùng từng logo.

### Section "Reasons for choosing us" - hiện tại và đề xuất

| # | Hiện tại | Icon hiện tại | Vấn đề |
|---|---|---|---|
| 1 | Experienced team - "Experienced with many tech stacks like Laravel/PHP, .NET, Ruby on Rails, iOS, Android and Cordova." | upload.png | Nói về tech stack, không chứng minh "experienced"; còn Cordova |
| 2 | Fusion of Vietnamese and Western cultures - "We are working with different cultures from all around the world, bringing out the best in all of us!" | search.png | Chung chung, không nói lợi ích cho khách; lệch với vision "Dutch management and Vietnamese mastery" |
| 3 | Complex solutions - "Custom-made full stack software development solutions, providing DevOps and Service and Maintenance as well." | wallet.png | Tiêu đề không khớp nội dung; icon ví tiền sai nghĩa |
| 4 | Transparent and Communicative - "English proficient writing and speaking software developers..." | send.png | Chỉ nói tiếng Anh, không có gì về "transparent" |
| 5 | Flexibility - "Flexible up/down scaling of your offshore software development team." | document.png | Quá ngắn; icon tài liệu sai nghĩa |
| 6 | Attractive pricing - "Offshoring provides our customers many advantages which easy access to additional skill sets and attractive pricing." | sale.png | Câu sai ngữ pháp; lặp ý với Flexibility |

Đề xuất (giữ lưới 6 ý; chỉ dùng dữ kiện có trên trang hoặc trong `manifera_info.md`):

1. **Dutch management, Vietnamese engineering** - Your project is run to Dutch standards for planning, transparency and Agile discipline, and built by our engineering team in Ho Chi Minh City. *(icon: địa cầu / cờ)*
2. **Proven since 2014** - 160+ applications delivered for 120+ clients worldwide, by a team of 30+ software experts. *(icon: huy hiệu / cúp)*
3. **Modern full-stack expertise** - React, Angular and Vue; Node.js, .NET, Laravel/PHP, Python and Ruby on Rails; React Native and Flutter for mobile; plus DevOps, QA and maintenance after launch. *(icon: code)*
4. **Transparent communication** - English-speaking engineers used to working with international clients, and an office in Amsterdam for clients who want to meet in person. *(icon: bong bóng chat)*
5. **Flexible team size** - Scale your dedicated team up or down as your project changes; the first sprint starts 2-4 weeks after kick-off. *(icon: mũi tên mở rộng / người)*
6. **Competitive pricing** - Engineering in Vietnam keeps rates competitive, with European-standard project management included. *(icon: thẻ giá)*

Cần xác nhận: "2-4 weeks" (từ `manifera_info.md`) còn đúng; có muốn nhắc cuộc gặp tại văn phòng Amsterdam không.

---

## 1. Thông tin công ty mâu thuẫn với blog (ưu tiên cao nhất)

| Trang About Us hiện tại                                                  | Blog Manifera + LaunchStudio                                           | Nguồn nội bộ (`manifera_info.md`)                                                                       |
| -------------------------------------------------------------------------- | ---------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------ |
| Văn phòng: Singapore + TP.HCM                                            | Trụ sở Amsterdam (Herengracht 420), dev center TP.HCM, hub Singapore | Amsterdam = trụ sở châu Âu; Singapore = văn phòng đại diện; TP.HCM = trung tâm phát triển chính |
| H2 đầu trang: "MANIFERA SOFTWARE DEVELOPMENT PTE LTD"                    | Định vị "Dutch management × Vietnamese mastery"                    | Tên pháp lý đúng là PTE LTD (Singapore)                                                                |
| Không có số liệu ("growing rapidly over the last few years")           | "160+ projects, 120+ clients" trong hàng trăm bài                   | Thành lập 2014; 160+ dự án; 120+ khách hàng; 10+ năm                                                  |
| Khách hàng mục tiêu: công ty phần mềm SME châu Âu & Đông Nam Á | SME, doanh nghiệp lớn, founder (qua LaunchStudio)                    | SME & MNC                                                                                                    |
| Không nhắc LaunchStudio                                                  | "LaunchStudio brings Manifera's engineering..."                        | -                                                                                                            |

Meta description cũng ghi "based in Singapore and Ho Chi Minh City". Khách Hà Lan đọc blog thấy Amsterdam, vào About Us lại thấy công ty Singapore: giảm niềm tin và tín hiệu E-E-A-T.

**Hướng xử lý:** giữ tên pháp lý PTE LTD (ở footer/phần pháp lý), nhưng câu định vị và meta phải nêu đủ 3 địa điểm theo đúng vai trò trong `manifera_info.md`.

---

## 2. Lỗi nội dung

- [ ] "Experienced Team" và "Various tech stacks" dùng **cùng một đoạn văn** (Laravel/PHP, .NET...).
- [ ] Tech stack lỗi thời: còn Cordova; thiếu React, Node.js, Flutter, cloud (AWS/Azure), Kubernetes, AI, trong khi blog viết nhiều về các chủ đề này.
- [ ] Heading "<strong>F</strong>lexibility" (chữ F in đậm riêng).
- [ ] Icon trùng/lệch nghĩa: `icon-spinner4` dùng 2 lần; `icon-stack` gắn với "Communication".
- [ ] Câu văn cần sửa:
  - "Herre Roelevink founder of Manifera, saw years ago..." (thiếu dấu phẩy, trật tự từ)
  - "Now years later the setup of Manifera seemed to have been a good move..." (thiếu tự tin)
  - "many companies we may call long-term clients"
- [ ] 2 đoạn văn rỗng (dưới ảnh founder và cuối trang).

## 3. Thiếu bằng chứng (trust / E-E-A-T)

- [ ] Không có năm thành lập (2014), số dự án (160+), số khách hàng (120+), quy mô đội.
- [ ] Không có logo khách hàng hay lời chứng thực. Ứng viên có thật: các trích dẫn trong blog tháng 2026 (Xpar Vision, MO Batteries...) - cần xin phép dùng.
- [ ] Chỉ giới thiệu founder; chưa có đội lãnh đạo (ví dụ người phụ trách delivery tại Việt Nam).
- [ ] Không có chứng nhận, đánh giá Clutch/Google, link LinkedIn.
- [ ] Background founder trong `manifera_info.md` chưa được dùng: Dutch, từng sống ở Singapore, co-founder CyberDevOps (nay CFLW Cyber Strategies), "Dark Web Monitor" hợp tác với TNO, thành viên BNI.

## 4. SEO & kỹ thuật

- [ ] Tiêu đề trang "03-About Us" lọt vào breadcrumb và schema (BreadcrumbList: "03-About Us"). Nếu theme dùng title làm H1 thì người đọc cũng thấy. Đặt Yoast breadcrumb title = "About Us" hoặc đổi tên trang.
- [ ] Nội dung không có H1; heading đầu là H2 viết hoa tên pháp nhân.
- [ ] Ảnh:
  - 12 ảnh gallery (2020) có alt "about-manifera-1"...; "about-manifera-5" bị trùng 2 lần.
  - Ảnh founder `alt=""`.
  - Có file `waseco.jpg` (có thể là tên khách hàng) - kiểm tra quyền dùng.
- [ ] Schema Organization (Yoast, toàn site):
  - Logo trỏ tới ảnh văn phòng `Manifera-office-3.jpg`, không phải logo.
  - Tên: "Manifera: Offshore Custom Software Development Service" (nên là tên thương hiệu/pháp lý).
  - Thiếu address, foundingDate (2014), founder, LinkedIn trong sameAs.
  - Trang chưa khai báo kiểu `AboutPage`; chưa có `Person` cho founder.
- [ ] og:image 400×400 (ảnh founder) - quá nhỏ cho `summary_large_image`; cần ≥1200×630.
- [ ] Meta title: "About Our Company - Manifera Offshore Custom Software Service"; focus keyword chỉ là "Manifera".
- [ ] CTA: chỉ một nút "Get In Touch" ở giữa trang; trang kết thúc bằng gallery, không có CTA cuối.
- [ ] Video YouTube (RI4tzQlS2Fo) ở đầu trang không có câu dẫn.

---

## 5. Bố cục đề xuất

1. **H1 + câu định vị** - ví dụ: "Dutch-managed software development, engineered in Vietnam".
2. **Hàng số liệu:** Since 2014 · 160+ projects · 120+ clients · Amsterdam / Ho Chi Minh City / Singapore.
3. **Câu chuyện founder:** giữ ý gốc (khan hiếm kỹ sư ở châu Âu → chọn Singapore + Việt Nam), viết lại gọn và tự tin; thêm background CyberDevOps/TNO.
4. **Cách làm việc:** governance tại Amsterdam, thực thi tại TP.HCM; tech stack hiện tại.
5. **Why choose us:** 4-5 mục, không trùng nội dung, icon đúng nghĩa.
6. **Khách hàng:** logo + 2 trích dẫn thật (có xin phép).
7. **Đội ngũ lãnh đạo.**
8. **Văn phòng:** 3 địa chỉ + ảnh mới, alt text mô tả thật.
9. **LaunchStudio:** một đoạn ngắn + link cho founder.
10. **CTA cuối trang.**
11. **Kỹ thuật:** meta title/description mới, breadcrumb title, schema AboutPage + Organization (address, foundingDate, founder, sameAs LinkedIn) + Person, og:image 1200×630.

**Đề xuất meta description (≤155 ký tự):**

> Manifera builds custom software with Dutch project management in Amsterdam and engineering teams in Ho Chi Minh City. 160+ projects since 2014.

---

## 6. Cần xác nhận trước khi viết bản mới

- [X] Văn phòng Amsterdam (Herengracht 420) có hoạt động thật / có thể công bố địa chỉ? Địa chỉ đầy đủ ở TP.HCM (blog LaunchStudio ghi "Pho Quang Street") và Singapore ("100 Tras Street")?
- [X] 160+ dự án, 120+ khách hàng, thành lập 2014 - số liệu còn đúng ở thời điểm hiện tại?
- [X] Quy mô đội ngũ (số kỹ sư) có công bố được không?
- [X] Khách hàng nào đồng ý cho dùng logo / trích dẫn?
- [X] Đội lãnh đạo: ai ngoài Herre Roelevink sẽ xuất hiện trên trang?
- [X] Video YouTube đầu trang còn phù hợp không?
- [X] Có ảnh văn phòng/đội ngũ mới (sau 2020) không?

## 7. Cách triển khai

- Viết bản mới và lưu thành **bản nháp** trên WordPress để duyệt trước; không sửa trực tiếp trang đang chạy.
- Thay đổi schema Organization là thiết lập Yoast toàn site - cần duyệt riêng.
