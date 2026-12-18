# Định hướng nội dung trang AI-powered SaaS Engineering (Manifera)

- **Ngày:** 18/12/2026
- **Trang hiện tại:** https://www.manifera.com/ai-powered-saas-product-engineering/ (audit: [revamp/page-11-ai-powered-saas-product-engineering.md](revamp/page-11-ai-powered-saas-product-engineering.md))
- **Target 1:** SME chưa có SaaS. Manifera xây từ đầu, từ ý tưởng đến sản phẩm thật.
- **Target 2:** Công ty đã có SaaS. Manifera là đối tác cùng làm, phát triển thêm tính năng, hoặc bảo trì và vận hành.

---

## 1. Định hướng tổng thể

**Đổi trọng tâm.** Trang hiện tại chỉ nói với Target 1 ("From your first ideas to a SaaS product..."). Trang mới nên nói với cả 2 nhóm ngay từ phần đầu, rồi tách thành 2 lối đi riêng.

**Định vị.** Mấy công ty Ba Lan, Séc trong danh sách tham khảo đều nói giống nhau: "senior + AI". Manifera nên dựa vào những điểm họ không có hoặc không nói tới:

| Điểm khác biệt | Có thật, dùng được |
|---|---|
| Quản lý kiểu Hà Lan, văn phòng Amsterdam, kỹ sư ở Việt Nam | Có |
| Dùng mô hình AI chạy riêng khi khách yêu cầu, dữ liệu không đi vào LLM công cộng | Đã có trên trang |
| "AI speeds us up. Engineers sign it off." | Đã có, nên giữ |
| Có dịch vụ chuyển hệ thống lên cloud ở EU/Hà Lan | Có, liên kết sang trang đó |
| Bắt đầu với 1 kỹ sư, hoặc làm thử một dự án pilot trước | Có |
| Thành lập 2014, 160 ứng dụng, 120 khách hàng | Có |

**Một câu định vị gợi ý:** *"Your SaaS, built or extended by a Dutch-managed engineering team, with AI that speeds up the work and engineers who sign it off."*

---

## 2. Bố cục trang đề xuất

| # | Section | Nội dung |
|---|---|---|
| 1 | **Hero** | H1 nói được với cả 2 nhóm, ví dụ: *"AI-powered SaaS engineering: from first idea to live product, or the next release of the SaaS you already run."* 2 nút bấm: **"I have an idea"** và **"I already have a SaaS"** |
| 2 | **Chọn điểm xuất phát** (học theo Apptension) | 4 ô: *Idea* / *Prototype or no-code app* / *Live SaaS that needs more hands* / *Live SaaS that needs support and maintenance*. Mỗi ô dẫn tới phần tương ứng bên dưới |
| 3 | **Target 1: Build from scratch** | Ý tưởng → yêu cầu → kế hoạch + dự toán ngân sách → MVP → v1.0 → vận hành. Nói rõ những gì một SaaS thật phải có mà prototype thường thiếu: đăng nhập, nhiều khách hàng dùng chung hệ thống (multi-tenant), thanh toán theo gói, GDPR, bảo mật |
| 4 | **Target 2: Partner for existing SaaS** | Chia 3 nhu cầu: **(a) Co-build / team extension**: kỹ sư làm chung team với khách. **(b) New features & AI features**: thêm trợ lý AI, tìm kiếm, tự động hoá vào sản phẩm đang chạy. **(c) Service & maintenance**: nhận lại code, sửa lỗi, DevOps, cập nhật |
| 5 | **AI trong sản phẩm và AI trong cách làm** | 2 cột: *AI in your product* (tính năng AI cho người dùng của khách) và *AI in how we build* (AI hỗ trợ viết user story, code, test case, có kỹ sư duyệt). Kèm tuỳ chọn mô hình AI chạy riêng |
| 6 | **Engagement models** (học theo Netguru, Oak's Lab) | 3 thẻ: **Full project** (Manifera làm trọn), **Dedicated team** (đội riêng cho khách), **Team extension** (thêm người vào team khách). Thêm dòng "Start with a pilot or one engineer" |
| 7 | **Quy trình** | Giữ 4 bước v0.1 → v1.0 đang có, thêm một nhánh cho Target 2: *Code & architecture review → onboarding → first sprint* |
| 8 | **Proof** | Testimonial thật, xếp theo từng target (xem mục 3) |
| 9 | **FAQ** | Tách câu hỏi theo 2 nhóm (xem mục 4) |
| 10 | **CTA cuối** | Form có ô "Where are you now?" (Idea / Prototype / Live SaaS) để biết khách thuộc nhóm nào ngay từ lúc liên hệ |

---

## 3. Testimonial thật đã có, xếp theo target

Không cần viết case mới. Các testimonial đang có trên trang đã khớp sẵn với từng nhóm:

| Target | Khách | Lý do khớp |
|---|---|---|
| **T1** build from scratch | **Kilimo** (Arnold Tijdens) | "We developed our first MVP application with Manifera..." |
| **T1** | **Upkeepa** (Dan Radley) | Được tư vấn từ giai đoạn ý tưởng, rồi chọn làm trọn gói hoặc chỉ một phần |
| **T2** co-build | **MO Batteries** (Paul Booij) | Manifera làm front-end trong khi team của khách làm back-end song song |
| **T2** dedicated team, maintain | **Statler BI** (Maarten Diepenmaat) | "...develop and maintain our application... like having our own in-house development team" |

---

## 4. FAQ gợi ý (dạng Scenario)

**Target 1**

- *(Scenario: SME owner with only an idea)* "I have no technical team. Can you take it from idea to a live product?"
- *(Scenario: Founder with a no-code or AI-built prototype)* "Can you turn my prototype into a production SaaS?"
- *(Scenario: SME budget holder)* "How do you estimate budget before we commit?"

**Target 2**

- *(Scenario: CTO of a live SaaS)* "Can your engineers work inside our team, tools and sprints?"
- *(Scenario: Product owner)* "Can you add AI features without sending our customer data to public LLMs?"
- *(Scenario: SaaS owner whose original developer left)* "Can you take over maintenance of code you did not write?"

---

## 5. Lưu ý về SEO

- **Lượng tìm kiếm rất thấp.** Trong file keyword planner (12/06/2026), "saas development", "saas development company", "saas product development company" và "mvp development companies" đều chỉ khoảng **10 lượt/tháng**. Vì vậy trang này chủ yếu dùng để **chuyển đổi** khách từ blog, LinkedIn và giới thiệu, không phải để kéo traffic. Kéo traffic là việc của các bài blog liên kết về trang.
- **Từ khoá chính đề xuất:** "AI SaaS development company" và "SaaS product engineering". Từ khoá phụ: "SaaS MVP development", "SaaS maintenance and support", "SaaS team extension".
- **Các lỗi cũ trong audit 14/12 vẫn còn:**
  - trang có 2 thẻ H1, trong đó 1 thẻ rỗng;
  - trang chưa có trong menu;
  - hình minh hoạ có ghi chú đùa ("GPS is fake data", "SoC = random()") ngay cạnh tên MO Batteries;
  - FAQ ghi "Send your SaaS stack above" nhưng phía trên không có chỗ nào để gửi.

---

## 6. Học gì từ đối thủ (đã đọc trang của họ ngày 18/12/2026)

| Đối thủ | Học gì |
|---|---|
| **Apptension** | Có phần "Start here" để khách chọn mình đang ở giai đoạn nào. Cách này hợp nhất với việc tách 2 target |
| **Netguru** | 3 mô hình hợp tác rõ ràng (fixed-scope sau discovery, dedicated team, team extension), quy trình 6 bước có cả "Post-launch support" |
| **DBB Software** | Bán gói discovery trả phí riêng, giá từ $1,777, đầu ra là tài liệu thiết kế. Manifera có thể làm gói tương tự cho Target 1 |
| **Oak's Lab** | Hai mô hình: "Autonomous Team" (đội tự làm trọn) và "Embedded Roles" (người làm trong team khách). Khớp đúng với T1 và T2 |
| **Codebridge** | Quy trình bắt đầu bằng **Audit**, hợp để mở đầu cho Target 2 |

**Nguồn:**

- Netguru: https://www.netguru.com/services/saas-development
- Apptension: https://www.apptension.com/
- DBB Software: https://dbbsoftware.com/solutions/ai-saas-development-services
- Oak's Lab: https://oakslab.com/
- Codebridge: https://www.codebridge.tech/
- Miquido: https://www.miquido.com/ (tập trung mobile, ít liên quan SaaS)

---

## 7. Bước tiếp theo

- [ ] Xác nhận dàn ý
- [ ] Viết copy tiếng Anh đầy đủ cho từng section (hero, khối T1/T2, FAQ, CTA)
- [ ] Đồng ý đổi tên MO Batteries trong hình minh hoạ (câu hỏi mở từ audit 14/12)
