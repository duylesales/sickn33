# OnlyAIJobs - Digital Marketing Plan (Bản Brief)

**Ngày lập:** 01/12/2026 · **Phạm vi:** 12 tháng (12/2026 → 11/2027) · **Bản đầy đủ:** [`digital_marketing_plan_full_2026-12-01.md`](./digital_marketing_plan_full_2026-12-01.md)

---

**Hiện trạng (kiểm tra site ngày 01/12/2026):**
- Có **1.050 tin** đang hiển thị, trong đó Hà Lan 338 (khoảng 1/3).
- Có **295 công ty** đang có tin, trong đó 145 công ty ở Hà Lan.
- Site có 4 ngôn ngữ, đã gắn `JobPosting` schema và đã có bảng giá: tin đầu miễn phí, sau đó **€20/credit**.
- Blog có bản riêng cho từng ngôn ngữ: EN 40 bài, NL 17 bài. Chưa bài nào lấy từ kho 687 bài local.
- Site chưa liên kết tài khoản mạng xã hội nào, và chưa xác minh được GA4 cũng như Google Search Console (GSC).

Điểm nghẽn: site **đủ tin nhưng thiếu người biết đến**.

**5 vấn đề quyết định thứ tự việc cần làm:**
1. **Bấm Apply phải đăng nhập.** Cách này tạo ra tài khoản người tìm việc, nhưng có thể làm giảm số click tới nhà tuyển dụng, trong khi đó là lý do họ mua credit. Cần đo trước, rồi mới A/B test.
2. **Nội dung blog nằm trong iframe và không có schema bài viết.** Crawler AI khó đọc nội dung này. Phải sửa template trước khi đăng kho bài local, tạm thời chỉ đăng thử 5-10 bài.
3. **Có hai luồng blog chạy song song.** Cần gộp lại theo cách: bài lộ trình nghề nghiệp đang có trên site làm trang trụ cột, bài từ kho local làm bài vệ tinh, và dùng một lịch đăng chung.
4. **Chưa tin nào có lương trong schema.** Nên thêm trường lương vào form đăng tin và gắn nhãn "Salary shown" cho tin có lương.
5. **Lỗi SEO nền tảng.** 14% tin đang mở thiếu schema `JobPosting`. Chỉ 15 thành phố Hà Lan có từ 5 tin trở lên, nên phần lớn trang thành phố là trang mỏng nhưng vẫn cho index. URL `/pages/*` cũ trả 404, và chưa có `sameAs`.

**Mục tiêu tháng 11/2027:**
- 2.000 tin đang hiển thị
- 3.000 người đăng ký nhận thông báo việc làm (job alert)
- 150 nhà tuyển dụng đã trả phí
- doanh thu credit €3.000/tháng

**North Star:** số nhà tuyển dụng trả phí mỗi tháng.

**Định vị:** *"Chỉ việc làm AI, hiển thị trên bản đồ, ngay gần nhà bạn."* Sản phẩm là job board AI cho cả châu Âu, nhưng tiền quảng cáo chỉ chi ở Hà Lan, với nội dung tiếng Hà Lan và tiếng Anh.

**5 việc ưu tiên:**
1. **Đo lường (tháng 12):**
   - xác minh GA4 và GSC
   - cài 6 sự kiện chuyển đổi, tận dụng các thuộc tính `data-track` site đã gắn sẵn
   - thống nhất quy ước UTM
   - đo tỷ lệ từ bấm Apply tới click sang trang công ty
2. **Dev sửa lỗi SEO theo thứ tự:**
   - tin thiếu `JobPosting`
   - blog dùng iframe
   - blog thiếu schema `BlogPosting` và hreflang
   - trang thành phố mỏng
   - URL `/pages/*` cũ trả 404
   - `llms.txt` mâu thuẫn với FAQ
   - thêm `baseSalary`
3. **Nội dung:**
   - đăng thử 5-10 bài, tăng lên 30-60 bài/tháng sau khi sửa xong template
   - bài thành phố chỉ viết cho 15 thành phố có từ 5 tin trở lên
   - thêm trang vai trò Data Engineer và trang theo tỉnh
4. **Nhà tuyển dụng:**
   - đợt 1 liên hệ trực tiếp 145 công ty Hà Lan đang có tin
   - gửi email báo kết quả tin sau 7 ngày
   - chạy Google Ads và LinkedIn ABM (quảng cáo nhắm theo danh sách công ty cụ thể)
5. **Người tìm việc:**
   - job alert là kênh chính để giữ người dùng quay lại
   - lập trang LinkedIn công ty
   - chạy Meta ở 5 thành phố có nhiều tin nhất: Utrecht, Amsterdam, Rotterdam, Eindhoven, Zwolle
   - nhóm "người chuyển ngành sang AI" chỉ phục vụ bằng nội dung, chưa chi quảng cáo

**Ngân sách quảng cáo (đề xuất mức Standard):** bắt đầu €900 vào tháng 1/2027, tăng dần lên €1.500/tháng từ tháng 4. Mức €1.500 chia như sau:

| Kênh | €/tháng |
|---|---|
| Google | 600 |
| LinkedIn | 400 |
| Meta | 400 |
| Thử nghiệm | 100 |

Không tăng ngân sách khi chi phí để có một nhà tuyển dụng trả phí vượt €60.

**Lộ trình:**
- **Tháng 12:** đo lường, dev sửa lỗi SEO và template blog, đăng thử bài, liên hệ đợt 1 với 145 công ty.
- **Quý 1/2027:** quảng cáo nhắm nhà tuyển dụng, đăng nội dung đều đặn, A/B test bước đăng nhập trước khi Apply.
- **Quý 2/2027:** quảng cáo nhắm người tìm việc, hợp tác với trường đại học và tổ chức vùng.
- **Quý 3 và quý 4/2027:** ra báo cáo thị trường AI Hà Lan, cân nhắc mở rộng sang Đức hoặc vùng Flanders (Bỉ).

**Cần chốt:**
- ngân sách
- người phụ trách từng vai trò
- tin trên site đến từ đâu (crawler hay nhà tuyển dụng tự đăng)
- số liệu GA4 hiện tại
- ai viết blog trên site, và có gộp chung một lịch đăng với kho local không
- bước đăng nhập trước khi Apply là quyết định có chủ đích không, và có được A/B test không
- dev có bỏ được iframe ở template blog trong tháng 12 không
