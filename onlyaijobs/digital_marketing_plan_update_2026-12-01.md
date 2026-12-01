# OnlyAIJobs - Đề Xuất Digital Marketing Plan (Cập Nhật 01/12/2026)

**Ngày lập:** 01/12/2026 · **Phạm vi:** 12 tháng (12/2026 → 11/2027)
**Dựa trên:** [`digital_marketing_plan_full.md`](./digital_marketing_plan_full.md) và [`digital_marketing_plan_brief.md`](./digital_marketing_plan_brief.md) (lập 27/11/2026). Kế hoạch đó vẫn đúng hướng, nên file này không viết lại toàn bộ mà chỉ ghi phần đề xuất chính và những điểm cần sửa.
**Nguồn dữ liệu:** kiểm tra lại các trang trang chủ, `/en/for-employers`, `/en/about-us`, `/en/jobs`, `/en/blog`, `/en/companies` ngày 01/12/2026. Không có quyền truy cập GA4, Search Console hay admin.

---

## 1. Site đã thay đổi gì trong 4 ngày

| Chỉ số | 27/11 (trong kế hoạch) | 01/12 (kiểm tra lại) | Ảnh hưởng |
|---|---|---|---|
| Tin đang hiển thị | ~970 | **1.027** | Vẫn đúng tiến độ KPI 2.000 tin vào 11/2027 |
| Công ty | ~340 (đếm từ sitemap) | **530** (theo trang `/companies`) | Danh sách liên hệ trực tiếp lớn hơn. Hai cách đếm khác nhau, cần kiểm tra trong admin |
| Bài blog | ~17 | **41** | **Không bài nào lấy từ kho 687 bài có sẵn** (xem mục 3.1) |
| Mạng xã hội | Chưa có | Vẫn chưa có | Tạo trang LinkedIn vẫn là việc gấp |
| Newsletter | - | Chưa có, chỉ có job alert | Giữ job alert làm kênh email chính |
| Lương trên tin | - | Chỉ một số tin có | Có thể biến thành một lợi thế (mục 3.3) |

---

## 2. Kế hoạch đề xuất (12 tháng)

### 2.1 Mục tiêu

- **North Star:** số nhà tuyển dụng trả phí mỗi tháng.
- **Đích 11/2027:** 2.000 tin, 3.000 người đăng ký job alert, 150 nhà tuyển dụng trả phí, doanh thu credit €3.000/tháng.

### 2.2 Định vị

Sản phẩm là job board AI cho cả châu Âu, còn tiền quảng cáo chỉ chi ở Hà Lan.

| Phía | Thông điệp |
|---|---|
| Người tìm việc | "Mọi việc làm AI, trên bản đồ, gần nhà bạn" |
| Nhà tuyển dụng | "Tin đầu miễn phí, sau đó €20/tin" |

### 2.3 Ba trụ cột (xếp theo hiệu quả trên mỗi euro)

**1. Nhà tuyển dụng (mang doanh thu)**
- Liên hệ trực tiếp ~530 công ty đã có trang trên site, 50 email/tuần, mời họ "Claim your company page".
- Gửi email báo kết quả tin sau 7 ngày (lượt xem, lượt bấm Apply).
- Quảng cáo LinkedIn nhắm đúng danh sách công ty đó (ABM) và Google Ads tiếng Hà Lan.

**2. SEO/GEO (mang người tìm việc)**
- Sửa 4 lỗi kỹ thuật còn lại:
  - ~17% tin còn mở thiếu schema `JobPosting`
  - trang thành phố mỏng vẫn cho index
  - trùng lặp giữa 4 ngôn ngữ
  - URL `/pages/*` cũ trả 404
- Viết đoạn giới thiệu cho 20 trang thành phố Hà Lan có nhiều tin nhất.
- Đăng đều 40-50 bài/tháng.
- Ra báo cáo "AI Jobs Index NL" mỗi quý để kéo backlink và được công cụ AI trích dẫn.

**3. Giữ chân người tìm việc**
- Đặt ô đăng ký job alert ngay trên trang danh sách và trang tin.
- Lập trang LinkedIn công ty.
- Chạy Meta ở 5 thành phố Hà Lan có nhiều tin nhất, bắt đầu từ tháng 2.

### 2.4 Ngân sách (đề xuất mức Standard)

- Quảng cáo €900 vào tháng 1, tăng lên €1.500/tháng từ tháng 4.
- Tổng năm khoảng €24.700 (gồm cả công cụ, tài trợ và biên tập nội dung, xem §10 của kế hoạch đầy đủ).

| Kênh | €/tháng (từ tháng 4) |
|---|---|
| Google | 600 |
| LinkedIn | 400 |
| Meta | 400 |
| Thử nghiệm | 100 |
| **Tổng** | **1.500** |

**Quy tắc dừng:** không tăng ngân sách khi chi phí để có một nhà tuyển dụng trả phí vượt €60.

---

## 3. Cần sửa trong kế hoạch 27/11

### 3.1 Blog đang có hai hướng nội dung song song

- 41 bài trên site là chuỗi hướng dẫn nghề nghiệp, ví dụ AI Agent Engineer, EU AI Act Engineer, Inference Engineer. Có người khác đang viết chuỗi này, không lấy từ kho local.
- Kho 687 bài local lại chủ yếu là bài thành phố và bài quyết định nghề nghiệp.

**Đề xuất:**
- Dùng chuỗi bài nghề nghiệp làm trang trụ cột (pillar), link tới trang danh mục tương ứng (`/jobs/category/...`).
- Bài local làm bài vệ tinh.
- Trước khi đăng mỗi bài local, kiểm tra xem site đã có bài cùng chủ đề chưa, để hai bài không tranh từ khóa của nhau.

### 3.2 Thêm persona mới: người chuyển ngành sang AI

- Các bài gần nhất nhắm tới nhóm này: CV cho người mới, phỏng vấn entry-level, Multilingual AI Trainer cho dịch giả và giáo viên.
- Kế hoạch cũ (§5) chưa có nhóm này.
- Họ có thể vào bằng tin Internship, Freelance và bài hướng dẫn, nhưng **chưa nên chi tiền quảng cáo** cho họ.

### 3.3 Lợi thế về minh bạch lương

- EU có Chỉ thị Minh bạch Lương (2023/970). Hà Lan đã lùi ngày áp dụng, **cần kiểm tra ngày chính xác trước khi dùng trong nội dung**.
- Đề xuất:
  - thêm bộ lọc và nhãn "Salary shown"
  - viết 1 bài cho nhà tuyển dụng về chủ đề này
  - nhắc nhà tuyển dụng ghi mức lương khi đăng tin, vì tin có lương thường được bấm nhiều hơn

### 3.4 Danh sách liên hệ trực tiếp tăng từ 340 lên 530 công ty

Đợt 1 vẫn là 100 công ty Hà Lan.

---

## 4. Việc trong 90 ngày tới

| Thời gian | Việc |
|---|---|
| **Tuần 1-2 tháng 12** | Lấy số liệu nền từ GA4, GSC và admin. Cài 6 sự kiện chuyển đổi. Dev sửa 4 lỗi SEO. Tạo trang LinkedIn và thêm `sameAs` vào schema |
| **Tuần 3-4 tháng 12** | Gửi email đợt 1 cho 100 công ty Hà Lan. Đổi CTA trong kho bài (thay email `info@` bằng link form `/add-a-vacancy`). Đăng 1 bài/ngày |
| **Tháng 1/2027** | Bật Google Ads cho nhà tuyển dụng (NL/EN), quảng cáo thương hiệu và LinkedIn ABM. Chạy email onboarding cho nhà tuyển dụng. Ra AI Jobs Index NL Q4 2026 |
| **Tháng 2/2027** | Bật Google Ads và Meta cho người tìm việc. Liên hệ career service của 3 trường đại học (mùa tìm stage) |
| **Cuối tháng 3** | Đánh giá chi phí để có một nhà tuyển dụng trả phí, thay các giả định bằng số thật |

---

## 5. Cần chốt trước khi bắt đầu

| # | Câu hỏi | Chặn việc gì |
|---|---|---|
| 1 | Ngân sách: Lean (~€600/tháng), Standard (~€2.250/tháng) hay Growth (~€4.250/tháng)? | Quảng cáo, lịch giải ngân |
| 2 | Tin trên site đến từ đâu: crawler, đội ngũ tự thu thập, hay nhà tuyển dụng tự đăng? | Nội dung email gửi nhà tuyển dụng |
| 3 | Ai đang viết blog trên site, và có nên gộp hai hướng nội dung thành một không? | Đăng kho 687 bài |
| 4 | Số liệu GA4 và GSC hiện tại | Toàn bộ KPI |

---

*OnlyAIJobs.eu · Đề xuất lập ngày 01/12/2026, bổ sung cho kế hoạch đầy đủ ngày 27/11/2026. Các mục tiêu và ngân sách là đề xuất, cần hiệu chỉnh sau khi có số liệu GA4, GSC và admin.*
