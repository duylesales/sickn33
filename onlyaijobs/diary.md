# Diary

## 2026-12-22

- **Bỏ phần kỹ thuật SEO khỏi 2 bản rút gọn** (theo yêu cầu: bỏ phần kỹ thuật liên quan tới `baseSalary`, iframe và những thứ tương tự). Đã bỏ: mã trang cho Google for Jobs (`baseSalary` và các mã khác), blog trong iframe, sitemap, hreflang, Indexing API, canonical/noindex, Core Web Vitals, PageSpeed, Bing Webmaster Tools, `llms.txt`, `robots.txt`, mã lỗi và chuyển hướng 301/410.
  - Bản nhà tuyển dụng: bỏ việc 6 và mục 7.1.3 cũ; 7.1.4-7.1.5 đổi thành 7.1.3-7.1.4.
  - Bản người tìm việc: bỏ việc 5, 6, bảng S1-S12 (mục 7.1.1 cũ); 7.1.2-7.1.6 đổi thành 7.1.1-7.1.5.
  - Số việc ở mục 6 giữ như bản đầy đủ (có ghi chú vì sao nhảy số).
  - Giữ lại: đo lường T1-T5, SPF/DKIM/DMARC, mẫu tiêu đề và mô tả trang, Search Console để đo SEO.
  - Bản nhà tuyển dụng còn 808 dòng (khoảng 83% bản đầy đủ), bản người tìm việc 657 dòng (khoảng 85%). Chỉ mất các mã lỗi (301, 410, 404), mọi con số khác giữ nguyên.
  - 2 bản đầy đủ không đổi. Chưa commit.
- **Dịch 2 bản rút gọn sang tiếng Anh** (theo yêu cầu: từ ngữ dễ hiểu, thực tế, tên file thêm `-en`):
  - [`marketing_plan_employer_2026-12-21-shorten-en.md`](./marketing_plan_employer_2026-12-21-shorten-en.md) (807 dòng) và [`marketing_plan_jobseeker_2026-12-21-shorten-en.md`](./marketing_plan_jobseeker_2026-12-21-shorten-en.md) (656 dòng).
  - Giữ đủ mục 0-10, mọi bảng, bảng "Words to know", nhãn "Proposal" (đề xuất) và "based on search results only" (chỉ theo kết quả tìm kiếm). Số việc ở mục 6 vẫn nhảy số như bản tiếng Việt (có ghi chú).
  - Ngày viết kiểu "15 Jan 2027", số viết kiểu tiếng Anh (3,618; €8,850; 5.3%).
  - Câu tiếng Hà Lan (tên trang, mẫu quảng cáo, câu trong email, từ khóa) giữ nguyên; các câu chính có thêm nghĩa tiếng Anh trong ngoặc ở lần đầu xuất hiện.
  - Bỏ dòng khẩu hiệu "**VN:**" (đã có dòng EN), nên mỗi file ít hơn bản tiếng Việt 1 dòng. Đầu file ghi rõ đây là bản tiếng Anh của bản rút gọn, có link tới bản đầy đủ tiếng Việt; link giữa 2 kế hoạch trỏ tới bản `-en`.
  - Kiểm tra: bảng đủ cột, không có dấu "—", mọi số mục trỏ đúng tiêu đề, số mục tham chiếu và con số khớp bản tiếng Việt, không còn chữ tiếng Việt.
  - Chưa commit.

## 2026-12-21

- Viết 2 kế hoạch marketing riêng, thay cho phần chung trong file 01/12 và 15/12 (bỏ phần quảng cáo trả tiền):
  - [`marketing_plan_employer_2026-12-21.md`](./marketing_plan_employer_2026-12-21.md): nhà tuyển dụng, 16 mục, 4 nhóm khách (agency, công ty AI, công ty vừa và nhỏ, doanh nghiệp lớn), 4 danh sách liên hệ, 8 trang Google, giá, lịch 12 tháng, KPI, mẫu tin nhắn NL/EN;
  - [`marketing_plan_jobseeker_2026-12-21.md`](./marketing_plan_jobseeker_2026-12-21.md): người tìm việc, 16 mục, 5 nhóm (có kinh nghiệm, chuyển từ IT, sinh viên, người nước ngoài, ngoài Randstad), 12 loại trang Google, job alert, trường và hội sinh viên, 17 câu hỏi thử trợ lý AI, 20 tên bài.
  - **Kiểm tra site 21/12**:
    - 3.618 tin, 741 công ty; tin Mỹ 1.948 (54%), NL 698 (19%), châu Âu 37%;
    - 264 công ty có tin ở NL; 53 tin Starapple đều ghi Voorburg (địa chỉ agency);
    - 40 tin NL mở thử: 3 tin đã hết hạn vẫn trong danh sách, 2 tin bị đăng 2 lần, 6 tin không có `JobPosting`, 0 tin có `baseSalary`;
    - 1 tin KPN còn chép câu của NLPPeople;
    - `/en/job-alerts` trả về 410; trang loại việc: internship 18, part-time 13, remote 8 tin;
    - 6 lời khen trên site trông như tên mẫu.
  - **Thay đổi quan trọng**: bỏ 50 email chào hàng mỗi tuần. Email quảng cáo ở NL cần đồng ý trước (art. 11.7 Tw, ACM). Liên hệ công ty mới bằng LinkedIn và điện thoại (được gọi BV/NV, không gọi zzp'er chưa đồng ý, theo Ondernemersplein). Cần hỏi luật sư.
  - **Nguồn mới đã kiểm tra**: SRA 9/12 (loontransparantie dự kiến 1/7/2027, báo cáo 2028), Stand van Werven 2026, phí agency, Binnenlands Bestuur, UWV 2026, CBS AI-monitor, IND (zoekjaar, mức lương), Everaert 2027, business.gov.nl 27%, Indeed parttime, Holland Expat Center South, meetup (PyData, Eindhoven Data Community, AI Tinkerers, ML Netherlands, The AI Meetup), Cover, Incognito.
  - **Không dùng**: con số 300-400 người của buổi ASML (trang Meetup ghi 72); điều khoản LinkedIn và EUR-Lex không mở được.
  - Chưa commit.
- **Cập nhật cùng ngày**, theo yêu cầu "thêm digital marketing chi tiết: SEO/GEO, nền tảng quảng cáo trả phí; không telemarketing, chỉ email marketing": viết lại mục 7 của cả 2 file thành "Digital marketing", sửa mục 0, 1, 6, 8-15 cho khớp. Bản nhà tuyển dụng 1.706 dòng, bản người tìm việc 1.502 dòng.
  - **Quyết định mới**: có chạy quảng cáo trả tiền (thay quyết định "không quảng cáo" ngày 16/12):
    - mức Standard đề xuất €1.500 mỗi tháng; cả năm khoảng €15.000 (€8.850 + €6.150), vì tháng 7, 8, 12 chi một nửa;
    - nhà tuyển dụng €900: Google €500, LinkedIn €400; Microsoft Ads thử từ tháng 3, lấy €50 từ phần Google;
    - người tìm việc €600: Google €250, Meta €250, Reddit €100 (thử tháng 3-4);
    - mức Lean €500;
    - bật 18/1/2027 nếu xong việc sửa site và đo lường T1-T5; quyết định giữ, sửa hay giảm vào 15/3.
  - **Bỏ hẳn gọi điện**:
    - nhà tuyển dụng: email marketing có đồng ý (6 nguồn danh sách, 4 tài liệu miễn phí, 5 chuỗi email, bản tin) và tin nhắn LinkedIn;
    - email chào hàng cho công ty bv/nv chỉ khi luật sư cho phép (8 câu hỏi cho luật sư);
    - người tìm việc: xác nhận 2 bước, 3 email chào mừng, hỏi lại sau 90 ngày không bấm.
  - **Giới hạn giá**:
    - nhà tuyển dụng: €15 mỗi tin miễn phí (€25 trong 8 tuần đầu), €60 mỗi khách trả tiền;
    - người tìm việc: €4 mỗi người đăng ký đã xác nhận (€6 trong 8 tuần đầu, dừng nếu trên €8 trong 3 tuần liền).
  - **SEO, GEO**:
    - 12 việc kỹ thuật S1-S12 (JobPosting, tin hết hạn, Indexing API, sitemap, hreflang, mô tả trang, Bing);
    - mẫu tiêu đề và mô tả trang;
    - 8 trang cho nhà tuyển dụng, 12 loại trang cho người tìm việc;
    - bảng việc cho GEO.
  - **Mẫu mới**:
    - quảng cáo Google NL, EN và tên site (đã đếm ký tự bằng máy), LinkedIn, Meta, Reddit;
    - chuỗi email, email xác nhận, ô đồng ý, email hỏi lại.
  - **Nguồn mới kiểm tra 21/12**:
    - Google: JobPosting, Indexing API, Ads consent, hướng dẫn cho người gửi email;
    - Meta: nhóm quảng cáo đặc biệt Employment;
    - luật và quy định: Ondernemersplein (cookie), ACM (spam), KvK (cập nhật 11/11/2026);
    - Microsoft LinkedIn targeting, giá MailerLite, robots.txt của site.
    - Chỉ theo kết quả tìm kiếm: Reddit nhắm theo cộng đồng, LinkedIn Message Ads ở EU.
  - **Chủ site cần quyết trước 24/12**:
    - mức ngân sách, ai chạy quảng cáo;
    - banner cookie có gửi tín hiệu đồng ý cho Google (Consent Mode v2) không;
    - công cụ email;
    - trang Facebook và tài khoản Meta Business.
  - Chưa commit.
- **Cắt gọn cùng ngày** (theo yêu cầu, vì file quá dài), ở cả 2 file:
  - bỏ Microsoft Ads (Bing), Reddit (cả quảng cáo lẫn trả lời trong cộng đồng), sự kiện offline (meetup, career day, tài trợ sự kiện) và mục 15 "Nguồn";
  - ngân sách giữ nguyên: tiền Reddit (€100 mỗi tháng, tháng 3-4) chuyển sang Meta; €50 mỗi tháng của Microsoft trả về Google EN;
  - giữ Bing Webmaster Tools (việc SEO, không phải quảng cáo), webinar (online) và tên nguồn ngắn trong câu;
  - đánh số lại mục 7.3.x ở cả 2 file, mục 7.7-7.8 và mẫu 14.8-14.14 ở bản người tìm việc;
  - bản nhà tuyển dụng còn 1.606 dòng, bản người tìm việc còn 1.375 dòng. Chưa commit.
- **Gom mục 3 bản nhà tuyển dụng** (theo yêu cầu): 4 bảng dọc của 4 nhóm khách và bảng "Tóm tắt" gộp thành 1 bảng ngang (mỗi nhóm 1 dòng, 7 cột). Giữ số nhóm 1-4 và các con số cũ; số công ty có thể liên hệ và % thời gian chuyển vào bảng. File còn 1.552 dòng. Chưa commit.
- **Bỏ mục 14 "Phụ lục: mẫu..." ở cả 2 file** (theo yêu cầu): bỏ hết mẫu tin nhắn, email, bài đăng, quảng cáo, 17 câu hỏi thử và 20 tên bài viết. Sửa mọi chỗ từng trỏ tới "mẫu 14.x":
  - bỏ cột "Mẫu" trong bảng chuỗi email (nhà tuyển dụng, mục 7.4.3) và bảng email (người tìm việc, mục 7.4.2);
  - 17 câu hỏi thử giờ lấy thẳng từ file từ khóa (mục 5.1), bỏ câu 7, 8 và 15;
  - ô "Mẫu quảng cáo" ghi giới hạn RSA (15 tiêu đề tối đa 30 ký tự, 4 mô tả tối đa 90 ký tự);
  - quy tắc "mỗi tin nhắn viết riêng cho từng người" chuyển vào mục 7.5.5 bản nhà tuyển dụng;
  - bản nhà tuyển dụng còn 1.108 dòng, bản người tìm việc còn 924 dòng. Chưa commit.
- **Gom mục 3 bản người tìm việc** (theo yêu cầu): 5 bảng dọc của nhóm A-E, bảng lương kennismigrant và bảng "Tóm tắt" gộp thành 1 bảng (mỗi nhóm 1 dòng, 6 cột). Giữ chữ nhóm A-E và các con số. Bảng lương chỉ giữ mức 2027 (Everaert), bỏ cột 2026, vì kế hoạch áp dụng cho năm 2027. File còn 852 dòng. Chưa commit.
- **Bỏ mục 11, 12, 13 ở cả 2 file** (theo yêu cầu): "Theo dõi số liệu", "Rủi ro và cách tránh", "Câu hỏi cần chủ site trả lời". 2 file giờ kết thúc ở mục 10. Sửa mọi chỗ từng trỏ tới các mục này:
  - "(câu hỏi N, mục 13)" đổi thành "(hỏi chủ site)" hoặc "(hỏi dev)", hoặc bỏ khi câu đã tự nói rõ;
  - lịch ngày 22-24/12 ở cả 2 file ghi thẳng các câu chủ site cần trả lời trước: tin ở Mỹ, ngân sách quảng cáo, người chạy quảng cáo, nơi đăng ký alert, trang Facebook;
  - cách tạo nhóm kênh "Trợ lý AI" trong GA4 chuyển vào mục 7.2 bản người tìm việc;
  - câu hỏi luật sư về AI Act trỏ sang mục 4 thay cho mục 12; họp thứ 2 so số với đích ở mục 10;
  - bản nhà tuyển dụng còn 1.018 dòng, bản người tìm việc còn 767 dòng. Chưa commit.
- **Tạo 2 bản rút gọn** (theo yêu cầu): `marketing_plan_employer_2026-12-21-shorten.md` (765 dòng, khoảng 80% độ dài bản đầy đủ) và `marketing_plan_jobseeker_2026-12-21-shorten.md` (634 dòng, khoảng 86%). Giữ đủ mục 0-10 và số mục con, mọi con số, việc, hạn chót, tên nguồn; chỉ viết gọn câu, gộp ô và dòng bảng trùng ý, đổi vài bảng thành gạch đầu dòng. Bản nhà tuyển dụng bỏ cột số ngày 15/12 ở mục 2.1 (giữ số 21/12). 2 bản rút gọn trỏ link tới nhau. 2 bản đầy đủ giữ nguyên. Chưa commit.
- **Sửa 2 bản rút gọn cho dễ hiểu** (theo yêu cầu: chỗ nào rút gọn làm khó hiểu thì viết đủ ý). Bắt đầu từ câu email chào hàng ở mục 0, có 3 chữ "chưa" (sửa ở cả bản đầy đủ). Đã viết lại câu cụt, danh sách chỉ có danh từ, dòng bảng gộp nhiều ý, bảng "Từ cần biết" gộp 2-3 từ một ô; khi cần thì lấy lại câu của bản đầy đủ. Bản nhà tuyển dụng còn 823 dòng (khoảng 84%), bản người tìm việc 692 dòng (khoảng 92%); mọi con số giống bản đầy đủ. Sửa thêm 1 chỗ mâu thuẫn ở cả 2 bản nhà tuyển dụng: nhóm E4 ghi "150 (100 từ tháng 3)", nay ghi "150" cho khớp bảng ngân sách mục 7.3.5. Chưa commit.

## 2026-12-15

- Viết [`marketing_research_strategy_2026-12-15.md`](./marketing_research_strategy_2026-12-15.md): nghiên cứu marketing toàn diện và đề xuất marketing/digital marketing chuyên sâu. Tài liệu bổ sung cho kế hoạch 01/12, không thay thế.
  - **Kiểm tra site 15/12**:
    - 1.418 tin, 444 công ty (161 ở NL);
    - tin Mỹ tăng từ 105 lên 511, tin châu Âu chỉ còn 54%;
    - 84% tin mẫu có `JobPosting`, 0% có `baseSalary`;
    - blog vẫn nằm trong `iframe srcdoc`;
    - About chưa có pháp nhân và `sameAs`;
    - aggregator Jobgether và Actcareers xuất hiện như nhà tuyển dụng.
  - **Mẫu 89 tin NL**: 25% có ô Salary, thêm 20% ghi lương trong mô tả.
  - **Nghiên cứu ngoài**, URL đã kiểm tra:
    - Indeed: tỷ lệ tin có AI ở NL 1,7% → 2,5%; 48% tin NL có lương; 63% người tìm việc ưu tiên tin có khung lương;
    - CBS/UWV: thị trường ICT hạ nhiệt;
    - luật loontransparantie: nhắm 01/01/2027, nhiều khả năng lùi;
    - AI Act Phụ lục III 4(a), Digital Omnibus: hạn 02/12/2027;
    - Google: Indexing API cho JobPosting;
    - OpenAI: hành vi tìm việc qua ChatGPT;
    - aijobs.net trả 301 sang foorilla.com.
  - **Không dùng** số liệu PwC (403) và giá aijobs.net (chỉ có từ bên thứ ba).
  - **Đề xuất chính**:
    - định vị "châu Âu trước" đưa vào sản phẩm;
    - 4 cú đặt cược: minh bạch lương, AI Jobs Index, bản đồ AI theo vùng, vòng lặp sản phẩm;
    - ma trận trang tự sinh; bộ 20 câu hỏi GEO;
    - bán hàng B2B theo 3 tầng;
    - gói giá thử nghiệm;
    - KPI với nền mới; ngân sách Standard phân bổ lại.
  - Chưa commit.
- **Vòng 2 (cùng ngày), theo yêu cầu "tìm thêm đối thủ và phân tích thị trường sâu hơn":** bổ sung §1.3, §3.7-3.9 và §4.4-4.9 vào cùng tài liệu.
  - **Thị trường:**
    - Techleap: AI nhận 27% vốn mạo hiểm ở NL (EU 32%);
    - Dealroom: top 50 startup AI NL đã gọi US$4,7 tỷ;
    - Indeed: 58% chức danh AI nằm ngoài ngành tech; lượt tìm việc tháng 1 tăng 27%;
    - Intelligence Group: tỷ lệ người đang tìm việc dùng AI để tìm việc tăng từ 5,6% lên 15,7%; tin cho người mới vào nghề còn 10,3%;
    - ESB: việc làm của người trẻ trong nghề dễ bị GenAI thay thế giảm 13%;
    - Robert Half: 37% nhà tuyển dụng trả thêm cho kỹ năng GenAI.
  - **20 đối thủ mới.** Hai đối thủ gần nhất:
    - NLPPeople: 243 tin NL, €249-499/tin;
    - EuroTopTech: ước tính lương; chỉ 10% tin software NL có khung lương.
  - **Phân tích độ phủ:** chỉ 4/50 startup AI hàng đầu NL có tin trên site; ASML, Adyen, Optiver có 0 tin; 0/11 nhà tuyển dụng NL mới nhất của NLPPeople có tin trên site. Đề xuất danh sách "NL AI Employers 100" và KPI độ phủ.
  - **Đề xuất giá:** thử tin nổi bật €49/€99.
  - Thêm 2 câu hỏi cho chủ site (tổng 11).
  - Chưa xác minh: giá Jobgether, Jooble, EuroTechJobs; bảng xếp hạng job board của Intelligence Group (Emerce chặn truy cập).
  - Chưa commit.
- **Bản tiếng Anh (16/12):** [`marketing_research_strategy_2026-12-15_en.md`](./marketing_research_strategy_2026-12-15_en.md), dịch toàn bộ, cùng cấu trúc với bản tiếng Việt (64 tiêu đề, 328 dòng bảng). Từ khóa và copy tiếng Hà Lan giữ nguyên. Chưa commit.

## 2026-12-08

- Hoàn tất cụm mới [`onlyaijobs/extra-2026/extra-7-random/`](./extra-2026/extra-7-random/) với **100 bài tiếng Anh** về nhiều chủ đề khác nhau.
  - **Chuẩn áp dụng**:
    - thân bài ≥ 2.500 từ, không tính schema và FAQ (script build dùng ngưỡng an toàn 2.550);
    - từ khoá chính đứng đầu dòng Keywords và có trong Title/H1/`headline`;
    - frontmatter đủ 5 trường (Title, Keywords, Buyer Stage, Target Persona, Content Format);
    - JSON-LD Article có `citation` (≥ 5 nguồn, chỉ URL đã kiểm tra) và `mentions`;
    - có "Key Takeaways" và "Where to Start" với CTA [onlyaijobs.eu/jobs](https://onlyaijobs.eu/jobs);
    - FAQ 5 câu dạng (Scenario: ...) kèm JSON-LD FAQPage;
    - không có mục "Real example", không có mục Sources hiển thị, không đánh dấu [1];
    - không em dash/en dash, không bịa số liệu.
  - **Nhóm chủ đề**:
    - kỹ năng kỹ thuật (LLM inference, FastAPI, explainable AI, federated learning, differential privacy, fairness testing, small language models, LLM guardrails, model cards, reproducibility);
    - ngành nghề (smart city, circular economy, asset management, pension funds, housing associations, marketplace);
    - vai trò (decision scientist, applied scientist, AI FinOps, AI literacy trainer, AI change management, AI project manager, AI business analyst);
    - phỏng vấn (case, product sense, A/B testing, Python, NLP, LLM engineer, final round, video interview, follow-up email);
    - tuyển dụng và quản lý cho nhà tuyển dụng (workforce planning, interviewer training, candidate experience, performance reviews, OKRs, đo impact, cách tuyển data analyst / MLOps engineer / AI engineer / AI product manager, internship programme, closing candidates, ước lượng dự án);
    - sinh viên (thesis topics, online courses, summer schools, student teams).
  - **Persona**: B 61 bài, A 26 bài, C 12 bài, D 1 bài (bài 78, "Team lead or HR partner running early-career AI programmes").
  - **Định dạng**: Career Guide 47, Skills Guide 30, Management Guide 14, Sector Guide 9.
  - **Ngày đăng**: datePublished 2028-03-10 đến 2028-06-17, 1 bài/ngày.
  - **Nguồn**:
    - danh sách nguồn đã kiểm tra mở rộng lên khoảng 280 mục (tổng cộng 271 URL khác nhau được trích trong cụm);
    - nguồn mới gồm SFDR, DORA (EU 2022/2554), MiFID II, IORP II, EIOPA, CFA Institute, tài liệu Mendix/OutSystems/KNIME/Dataiku, Microsoft Learn Power BI/Power Apps;
    - không trích DNB và Gartner vì trả 403 với bot.
  - **Sửa trong quá trình**:
    - bài 38 và 62 đổi từ khoá chính cho khớp title;
    - bài 83 đổi từ khoá thành "student teams for ai experience";
    - bài 62 bọc `__init__`, `*args`/`**kwargs` trong backtick;
    - bài 09 và 10 đổi tiêu đề "Sources Worth Reading" / "Sources for Deeper Learning" thành "Documentation ..." để không giống mục Sources.
  - **Kiểm định tự động cuối**: **100/100 file đạt**; 2.551 đến 3.046 từ (trung bình 2.612); 200 khối JSON-LD hợp lệ; không trùng H2 trong bài; không trùng Title trong toàn bộ onlyaijobs; 0 em dash. Chưa commit.

- Hoàn tất việc sửa các bài cũ trong [`onlyaijobs/2026/`](./2026/) còn thiếu chuẩn (tiếp nối mục "Còn tồn" của ngày 01/12). Chuẩn áp dụng: thân bài ≥ 2.000 từ (không tính frontmatter, schema và FAQ), từ khoá chính (mục đầu dòng Keywords) có trong title, có Key Takeaways / "Belangrijkste punten", có FAQ / "Veelgestelde vragen", không em dash.
  - **EN**:
    - mở rộng 35 bài tháng 9 còn dưới 2.000 từ;
    - sửa 11 từ khoá chính (gồm EN 16/18/19 đang dùng từ khoá tiếng Hà Lan, EN 31/96 bị chồng từ khoá);
    - đổi title tháng 12 bài 29 và 42 để chứa từ khoá.
  - **NL tháng 9 (100 bài)**:
    - mở rộng toàn bộ từ khoảng 800–1.500 từ lên ≥ 2.000 từ bằng các mục H2 mới đặt trước "Belangrijkste punten": kỹ năng nhà tuyển dụng tìm, câu hỏi nên hỏi, tình huống cụ thể, starter/junior, portfolio, sống tại địa phương, networking, cơ hội phát triển;
    - thêm "Belangrijkste punten" cho các bài 01–60 còn thiếu;
    - thêm FAQ 5 câu, định dạng (Scenario: ...), kèm JSON-LD FAQPage cho 40 bài 61–100;
    - sửa 12 từ khoá chính (16, 18, 22, 28, 30, 34, 35, 46, 86, 95, 96, 99).
  - **NL tháng 10 (12 bài `ai-vacatures-*`)**: mở rộng từ 332–1.969 lên ≥ 2.000 từ và thêm "Belangrijkste punten" (5 ý) ngay trước "Veelgestelde vragen".
  - **Kiểm định tự động cuối**: 0 cờ lỗi (SHORT/KW/NOFAQ/NOKT/EMDASH) ở cả 4 tháng; 774 khối JSON-LD đều hợp lệ; không trùng tiêu đề H2 trong cùng bài. Số từ:

    | Nhóm | Thấp nhất | Cao nhất | Trung bình |
    |---|---|---|---|
    | Tháng 9 EN | 2.007 | 2.467 | 2.130 |
    | Tháng 9 NL | 2.000 | 2.074 | 2.019 |
    | Tháng 10 EN | 2.006 | 2.711 | 2.157 |
    | Tháng 10 NL | 2.001 | 2.062 | 2.026 |
    | Tháng 11 EN | 2.008 | 2.172 | 2.045 |
    | Tháng 12 EN | 2.001 | 2.152 | 2.044 |

  - **Lưu ý**:
    - Không thêm số liệu thị trường mới. Riêng câu về cối xay gió Schiedam đã viết lại cho trung tính, không nói "cao nhất".
    - Nhiều bài NL chỉ vừa qua ngưỡng 2.000 từ, nên nếu đếm bằng công cụ khác thì có thể hụt vài từ.
    - Một số bài NL 01–60 vẫn có các mục kết ("Tot besluit", checklist) nằm rải rác trước "Belangrijkste punten", nên dọn lại cấu trúc nếu cần.
    - Thay đổi của bài 01–81 đã nằm trong commit `e06e9d8c`; phần còn lại (NL tháng 9 bài 82–100 và 12 bài tháng 10) chưa commit.

## 2026-12-07

- Hoàn tất cụm [`onlyaijobs/extra-2026/extra-6-localEU/`](./extra-2026/extra-6-localEU/) lên **100 bài**: sửa bài 72 (2.244 → 2.538 từ, thêm 3 mục H2: đi lại trong thành phố, trường học và nhà trẻ, thử trước khi quyết định) và viết mới **28 bài (73–100)**, tất cả cho persona B (người làm AI/ML có kinh nghiệm) với CTA [onlyaijobs.eu/jobs](https://onlyaijobs.eu/jobs). Chuẩn giữ nguyên: thân bài ≥ 2.500 từ (không tính schema + FAQ), từ khoá chính trong Title/H1/`headline` và đứng đầu dòng Keywords, không em dash, không mục "Real example" (thay bằng nguồn có tên tổ chức trong bài), citation JSON-LD chỉ dùng URL đã kiểm tra (≥ 2), không bịa số liệu, ví dụ giả định ghi rõ "illustrative ... not a real case".
  - **Chủ đề 73–100**: Leiden/Delft làm ở The Hague, Rotterdam vs The Hague, cần tiếng Thuỵ Điển ở Stockholm, cần tiếng Tây Ban Nha ở Madrid, chi phí sống Munich vs Berlin, sống ở Đức/Bỉ làm ở Hà Lan, life sciences Basel vs Leiden, quantum Delft vs Munich, cybersecurity The Hague vs Tallinn, maritime Rotterdam vs Hamburg, game AI Stockholm vs Warsaw, e-commerce Dublin vs Barcelona, AI startup Amsterdam vs London, postdoc Thuỵ Sĩ vs Hà Lan, chuyển từ Ba Lan / từ Anh sang Hà Lan, highly skilled migrant Hà Lan vs Critical Skills Ireland, Limburg vs Noord-Brabant, Copenhagen vs Aarhus, Oslo vs Stockholm, Budapest vs Bucharest, Vilnius vs Riga, Grenoble vs Sophia Antipolis, Edinburgh vs Dublin, ngân hàng Frankfurt vs Luxembourg, sống ở Eindhoven hay Den Bosch, khung chọn thành phố châu Âu cho sự nghiệp AI.
  - **Ngày đăng**: 2027-11-14 → 2027-11-27, 2 bài/ngày (datePublished = 2027-10-09 + ⌊(n−1)/2⌋ ngày).
  - **Nguồn mới đã kiểm tra**: GOV.UK (Skilled Worker, Global Talent, HPI, Living in the Netherlands), IND (Blue Card, recognised sponsors), enterprise.gov.ie (Critical Skills: không cần labour market test, hợp đồng ≥ 2 năm, ở lại chủ đầu tiên ≥ 9 tháng, Stamp 4), Eurostat (e-commerce 2025, ICT specialists, hard-to-fill vacancies), SNSF, NWO, EURAXESS CH, SERI, IDW, Nuffic, Belastingdienst, Brainport, Brightlands, BOM, LIOF, JADS, Holland Expat Center South, Copenhagen Capacity, Workindenmark, New to Denmark, UDI, SSB, Invest Lithuania, LIAA, OCMA, MIAI, 3IA Côte d'Azur, CEA, Sophia Antipolis, The Data Lab, ADAPT, Insight, Frankfurt Main Finance (Fast Lane toàn bang Hessen từ 1/12/2026), Luxembourg for Finance, CSSF, STATEC, Guichet.lu, IGI (Romania), OIF (Hungary), ADR. Không trích các trang trả 403/404/timeout (ví dụ hipa.hu, irishimmigration.ie, turing.ac.uk, eindhoven.nl, frankfurt.de, insee.fr, france-visas.gouv.fr).
  - **Sửa trong quá trình**: bài 80 đổi Title để chứa đủ từ khoá (dấu hai chấm làm vỡ cụm từ); bài 96 sửa URL CEA cho khớp bản đã kiểm tra và bỏ con số dân số Grenoble chưa xác minh; bài 99 thay "subscriptions" (từ cấm) bằng "travel products".
  - **Kiểm định tự động cuối**: **100/100 file đạt**; cụm 73–100: 2.504–2.628 từ (trung bình 2.538); toàn cụm 2.500–2.641 (trung bình 2.514); không trùng Title trong toàn bộ onlyaijobs; tối đa 2 bài/ngày; 0 em dash; 0 từ cấm. Chưa commit.

- Viết tiếp **39 bài Decision (62–100)** cho [`onlyaijobs/extra-2026/extra-2-decision/`](./extra-2026/extra-2-decision/), nâng cụm này lên **100 bài**. Chuẩn: thân bài ≥ 2.500 từ (không tính schema + FAQ), từ khoá chính nằm trong Title/H1/`headline` và đứng đầu dòng Keywords, không dùng em dash, không có mục "Real example" (thay bằng mục nguồn có tên tổ chức, mỗi bài một tiêu đề khác nhau), citation trong JSON-LD chỉ dùng URL đã kiểm tra (≥ 2), không bịa số liệu, ví dụ giả định ghi rõ "illustrative ... not a real case".
  - **Persona**: 62–70 cho B/E (người làm AI có kinh nghiệm, người chuyển ngành) với CTA [onlyaijobs.eu/jobs](https://onlyaijobs.eu/jobs); 71–100 cho C (nhà tuyển dụng) với CTA đăng tin miễn phí qua info@onlyaijobs.eu.
  - **Chủ đề 71–100 (nhà tuyển dụng)**: junior vs senior ML engineer, agency vs recruiter nội bộ, outsource vs tuyển, upskill vs tuyển, counteroffer, tuyển head of data trước, executive search head of AI, hợp tác đại học, detachering, gói relocation, đăng tin miễn phí vs trả phí, generalist vs specialist, chính sách remote, benchmark lương, tuyển sinh viên quốc tế diện orientation year, phỏng vấn có cấu trúc, CDO bán thời gian, MLOps managed vs nội bộ, AI compliance officer vs consultant, học viên bootcamp, data scientist part-time, khi nào ngừng tìm ứng viên hoàn hảo, signing bonus, chương trình traineeship, VOG cho vị trí data, tuyển theo tiềm năng, quyền chọn cổ phiếu cho nhân viên, mở văn phòng Amsterdam, must-have vs nice-to-have, vacature không tuyển được.
  - **Ngày đăng**: 2027-09-09 → 2027-10-08, 2 bài/ngày (datePublished = 2027-08-20 + ⌊(n−1)/2⌋ ngày).
  - **Nguồn mới đã kiểm tra trong đợt này**: AI Act (lộ trình, AI Omnibus: Annex III lùi đến 2/12/2027), AI literacy FAQ, AI Office; business.gov.nl về VOG, thời giờ làm việc/Flexible Working Act, thưởng tháng 13, điều khoản lao động, financial employee participation và đề xuất giảm thuế quyền chọn cổ phiếu cho start-up/scale-up (dự kiến 1/1/2027, Thượng viện chưa thông qua lúc kiểm tra), Wtta (giấy phép bên cung ứng nhân sự từ 1/1/2027); Directive 97/81/EC (part-time), 2019/1152, 2008/104; Expat Scheme; Study in NL (orientation year); EURES employers; I amsterdam (Amsterdam Trade & Invest). Không trích autoriteitpersoonsgegevens.nl/en (trả 403) và justis.nl (timeout).
  - **Đổi từ khoá cho tự nhiên trong Title** (các bài 64, 66, 68, 71, 76–78, 82, 84–86, 89–92, 95–98, 100), ví dụ 89 "hire an ai compliance officer or consultant", 90 "hiring bootcamp graduates for data roles" (đổi slug thành `90-hiring-bootcamp-graduates-data-roles`), 100 "what to do when an ai vacancy is not filled".
  - **Kiểm định tự động cuối**: **100/100 file đạt**; thân bài 2.500–3.139 từ (trung bình 2.549; cụm 62–100: 2.502–3.139); không trùng Title; tối đa 2 bài/ngày; 0 em dash; 0 từ cấm (subscription, paid plan, pricing page, €+số, /month, upgrade to). Chưa commit.
  - **Lưu ý thứ tự**: extra-6-localEU vẫn ở **72/100**; chuyển sang viết tiếp extra-6 ngay sau đợt này theo yêu cầu.

## 2026-12-01

- Rà và sửa [`onlyaijobs/2026/september-2026/`](./2026/september-2026/) (100 bài EN + 100 bài NL) theo tiêu chí ≥ 2.000 từ (không tính schema + FAQ) và từ khoá chính có trong title:
  - **Title**: viết lại 57 title (EN + NL) để chứa từ khoá chính; đổi đồng bộ cả `Title`, H1 và `headline` trong schema. Riêng NL 86–94, 97 thêm "in Nederland". JSON-LD vẫn hợp lệ.
  - **Độ dài**: thêm 1 mục H2 (~200 từ) trước Key Takeaways cho 18 bài EN đang ở mức 1.900–1.999 từ (13, 21, 22, 25, 29, 30, 33, 34, 35, 36, 37, 38, 41, 50, 72, 74, 92, 94) → nay 2.108–2.217 từ. Bài EN đạt chuẩn: 47 → 65/100.
  - **Còn tồn**: 35 bài EN vẫn dưới 2.000 từ (1.712–1.899); toàn bộ 100 bài NL đều dưới 2.000 từ (trung bình ~1.000) và 40 bài NL không có FAQ; EN 16/18/19 có từ khoá chính tiếng Hà Lan (`… vacature`); EN 31 và EN 96 có từ khoá chồng nhau. Chưa commit.
- Áp dụng cùng quy trình cho [`october-2026/`](./2026/october-2026/), [`november-2026/`](./2026/november-2026/), [`december-2026/`](./2026/december-2026/) (175 bài EN + 12 bài NL `ai-vacatures-*` ở tháng 10):
  - **Title**: viết lại 74 title (19 tháng 10, 25 tháng 11, 30 tháng 12) để chứa từ khoá chính, đổi đồng bộ `Title`, H1 và `headline` schema. Với bài EN có từ khoá chính tiếng Hà Lan (tháng 12), thêm thuật ngữ Hà Lan vào title (ví dụ "Counteroffer (Tegenbod)", "Job Architecture (Functiehuis)", "ZZP Inhuren"). Bài EN có từ khoá chính trong title: tháng 10 60/60, tháng 11 53/60, tháng 12 52/55 (phần còn lại chỉ lệch số ít/số nhiều).
  - **Độ dài**: thêm mục H2 mới (1–3 mục mỗi bài, đặt trước Key Takeaways) cho 137 bài EN dưới chuẩn. Bài EN ≥ 2.000 từ (không tính schema + FAQ): tháng 10 23 → 60/60, tháng 11 5 → 60/60, tháng 12 10 → 55/55. Không bịa số liệu thị trường; không dùng em dash.
  - **Sửa cấu trúc có sẵn**: tháng 12 bài 35, 36, 38 có một mục nằm giữa Key Takeaways và Where to Start; đã chuyển lên trước Key Takeaways.
  - **Kiểm định**: toàn bộ JSON-LD hợp lệ; thứ tự Key Takeaways → Where to Start → FAQ đúng ở mọi bài.
  - **Còn tồn**: 12 bài NL `ai-vacatures-*` tháng 10 chưa xử lý (329–1.178 từ, không có Key Takeaways). Chưa commit.
- Cập nhật kế hoạch marketing lên **v2** ([`digital_marketing_plan_brief.md`](./digital_marketing_plan_brief.md), [`digital_marketing_plan_full.md`](./digital_marketing_plan_full.md)) sau khi kiểm tra lại site ngày 01/12: 1.050 tin (NL 338), 295 công ty (NL 145); 5 phát hiện mới (Apply bắt đăng nhập, blog nằm trong iframe, thiếu `BlogPosting`, 0 tin có `baseSalary`, S1/S2/S4/S5 chưa sửa); thứ tự dev tháng 12: S1 → S7 → S8 → S2 → S4 → S11 → S9 → S10 → S5; thêm persona E (người chuyển ngành). Đã soát lại cho khớp số liệu giữa brief và full. Chưa commit.

## 2026-09-17 (Sáng)

- **10:30**: Viết tiếp **20 bài Decision (81–100)** cho [`onlyaijobs/extra-2026/extra-1-decision/`](file:///Users/duyle/sickn33/onlyaijobs/extra-2026/extra-1-decision/), nâng cụm này lên **100 bài**. Giữ nguyên chuẩn và **CTA miễn phí** (không có gói trả phí cho người tìm việc).
  - **Phân bổ chủ đề** (không trùng slug với 180 bài 2026 lẫn 80 bài trước):
    - **81–86 — tin tuyển dụng và bản chất công việc**: tin không công bố dải lương, vai trò bắt buộc có mặt tại chỗ mỗi ngày, làm hệ thống AI giám sát chính nhân viên công ty, công ty bị điều tra/vi phạm dữ liệu, team nói tiếng Anh nhưng dữ liệu là tiếng Hà Lan, thừa kế một mô hình mình cho là sai.
    - **87–92 — tổ chức và điều khoản**: gia nhập tổ chức đang bị điều tra, là người nước ngoài duy nhất trong team, vai trò nặng phần gán nhãn dữ liệu, công ty muốn tự huấn luyện mô hình riêng, thưởng ký hợp đồng kèm điều khoản hoàn trả, thời hạn báo trước dài.
    - **93–98 — vị trí trong tổ chức**: tooling nội bộ vs sản phẩm cho khách hàng, team tuyển rất nhanh, xe lease vs lương cao hơn, điều khoản thử việc, tooling phân tích cũ (SAS/SPSS/Access), startup có nhà sáng lập phi kỹ thuật.
    - **99–100 — nhịp công việc và hậu quyết định**: công việc theo mùa cao điểm, và bài chốt: khi công việc không đúng như đã hứa thì làm gì.
  - **Ngày đăng**: **2027-01-10 → 2027-01-19**, 2 bài/ngày (bài n = ngày ⌈(n−62)/2⌉ của tháng 01/2027).
  - **Thực thể pháp lý/thị trường dùng trong đợt này**: Pay Transparency Directive (thông tin lương trước phỏng vấn, không hỏi lịch sử lương), AI Act (Art. 5 cấm suy đoán cảm xúc nơi làm việc, Annex III việc làm/quản lý lao động, phân biệt provider–deployer), WOR art. 27 (quyền **chấp thuận** của OR với hệ thống giám sát nhân sự), Autoriteit Persoonsgegevens, Wet bescherming klokkenluiders, studiekostenbeding + Richtlijn (EU) 2019/1152, art. 7:672 BW (opzegtermijn, gấp đôi phía chủ), art. 7:652 BW (proeftijd: 0 / 1 / 2 tháng theo loại hợp đồng), bijtelling xe lease, mobiliteitsbudget, Arbeidstijdenwet, overgang van onderneming. Mọi con số biến động (thuế, bijtelling, trần thưởng, mốc AI Act) đều kèm khuyến nghị kiểm tra nguồn chính thức.
  - **Kiểm định tự động cuối**: **100/100 file, 0 lỗi**; đánh số liên tục 1–100; thân bài (không tính schema + FAQ) **1.819–2.159 từ, trung bình 1.930** (riêng cụm 81–100 trung bình 1.895); 0 slug trùng; 0 tiêu đề trùng trong cùng bài.
  - **Ba sự cố và cách xử lý**:
    - `check_decision.py` đọc số bài bằng 2 ký tự đầu tên file → **bài 100 bị hiểu là bài 10** (sai ngày, sai slug). Đã đổi sang regex `(\d+)-(.+)`; cũng đã bổ sung quy tắc ngày hai đoạn (≤62 → 2026-12, ≥63 → 2027-01).
    - Bài 82 bị checker bắt từ `subscription` (quy tắc chặn ngôn ngữ gói trả phí). Đây là cảnh báo đúng nên **sửa bài** ("public transport subscription" → "public transport pass"), không nới regex.
    - Khi chèn mục mới vào bài 97, mình vô tình thêm một tiêu đề `## Real example` trùng và đặt sai chỗ (đúng lỗi từng mắc ở bài 60). Đã gỡ và xác nhận lại bằng script.
  - **Chưa làm**: bài social cho cụm 100 bài, ảnh minh hoạ, rà soát thủ công từng thực thể. Đã commit và push.

## 2026-09-16 (Tối)

- **20:05**: Viết tiếp **20 bài Decision (61–80)** cho [`onlyaijobs/extra-2026/extra-1-decision/`](file:///Users/duyle/sickn33/onlyaijobs/extra-2026/extra-1-decision/), nâng cụm này lên **80 bài**. Giữ nguyên chuẩn và **CTA miễn phí** như 60 bài đầu (không có gói trả phí cho người tìm việc).
  - **Phân bổ chủ đề** (không trùng slug với 180 bài 2026 lẫn 60 bài đầu):
    - **61–66 — bối cảnh của vị trí**: tiếp quản việc từ consultancy (insourcing), quy trình phỏng vấn lộn xộn có nên nhận, làm hệ thống AI thuộc nhóm high-risk, data product owner vs ở lại kỹ thuật, vào công ty vừa thất bại một dự án AI, khi có ứng viên nội bộ bị loại để nhận mình.
    - **67–72 — vai trò và phát triển**: vai trò kèm cặp junior/career changer, data team trực thuộc IT/tài chính/bộ phận kinh doanh/CDO, vị trí sống bằng trợ cấp hoặc một khách hàng, vào giữa lúc di trú nền tảng, là người senior nhất nhóm, đổi chuyên môn trong AI.
    - **73–78 — tổ chức và con người**: công ty không có HR/ondernemingsraad, làm người data thứ hai, công ty bán AI vs dùng AI nội bộ, chuyển nội bộ vs đổi công ty, nhóm mang nợ kỹ thuật nặng, quản lý vừa tuyển mình thì nghỉ.
    - **79–80 — tiền và địa lý**: thưởng biến đổi vs lương cố định (kèm phần LTIP/thưởng hoãn), nhận việc ở nước ngoài hay ở lại Hà Lan (kèm phương án thứ ba: remote cho chủ nước ngoài).
  - **Ngày đăng**: bài 61–62 = 2026-12-31; từ bài 63 lịch tràn sang **2027-01-01 → 2027-01-09**, vẫn 2 bài/ngày (bài n = ngày ⌈(n−62)/2⌉ của tháng 01/2027). Đã sửa `check_decision.py` để kiểm đúng quy tắc hai đoạn này.
  - **Thực thể pháp lý/thị trường dùng trong đợt này**: AI Act (Annex III, phân biệt **provider vs deployer**), GDPR/DPIA, Autoriteit Persoonsgegevens, Wet op de ondernemingsraden (ngưỡng 50 nhân viên), NVP Sollicitatiecode, CAO và **job family quyết định thang lương**, ketenregeling, transitievergoeding, UWV, Verordening 883/2004, SVB/AOW, Wet beloningsbeleid financiële ondernemingen (trần thưởng khu vực tài chính), Pay Transparency Directive, Arbowet/Arbeidstijdenwet. Mọi mốc chưa chắc chắn (thuế, lịch áp dụng AI Act, trần thưởng, quy định uitzend) đều kèm khuyến nghị kiểm tra nguồn chính thức.
  - **Kiểm định tự động cuối**: **80/80 file, 0 lỗi** — JSON-LD hợp lệ, `@id` khớp slug, headline khớp Title/H1, `Buyer Stage: Decision`, ngày đúng lịch mới, đủ 5 FAQ và đúng thứ tự Real example → Key Takeaways → Where to Start → FAQ, CTA có link, 0 slug trùng; thân bài (không tính schema + FAQ) **1.820–2.159 từ, trung bình 1.939**; 0 tiêu đề trùng trong cùng bài.
  - **Nhịp làm việc**: mỗi lượt chạy kiểm định cho các bài cũ **song song** với viết 2 bài mới; các bài mới thường ra 1.450–1.750 từ nên luôn cần một vòng bổ sung mục thực chất (bối cảnh pháp lý, cách đọc tin tuyển dụng, cách thương lượng, 90 ngày đầu) — đây là chi phí cố định của mỗi đợt, không phải sự cố.
  - **Chưa làm**: bài social cho cụm 80 bài, ảnh minh hoạ, rà soát thủ công từng thực thể. Chưa commit.

## 2026-09-16 (Chiều)

- **14:40**: Viết **60 bài stage Decision** cho [`onlyaijobs/extra-2026/extra-1-decision/`](file:///Users/duyle/sickn33/onlyaijobs/extra-2026/extra-1-decision/), 100% tiếng Anh, nhắm người tìm việc:
  - **Quyết định về CTA (đã hỏi lại người dùng)**: yêu cầu ban đầu là "để user đăng ký sử dụng gói"; theo [`onlyaijobs_info.md`](file:///Users/duyle/sickn33/onlyaijobs/onlyaijobs_info.md) §2.1 site **không có gói trả phí cho người tìm việc**, nên đã dừng hỏi và người dùng chọn **CTA miễn phí**. Cả 60 bài kết bằng "Browse current AI, machine learning and data jobs by category and distance, **free and without an account**" → `onlyaijobs.eu/jobs`; không bịa gói, giá, hay tính năng chưa có (email alerts, trang chi tiết, hồ sơ/apply on-site).
  - **Phân bổ chủ đề** (không trùng slug với 180 bài 2026 đã có):
    - **01–06 — chọn kênh tìm việc**: OnlyAIJobs vs LinkedIn/Indeed, board chuyên biệt vs tổng hợp, board vs agency, tìm theo thành phố vs theo khoảng cách, trang tuyển dụng của công ty.
    - **07–13 — lúc ứng tuyển**: đạt 60% yêu cầu, nhận biết tin thật/còn hiệu lực, ứng tuyển ngay hay chờ, số đơn mỗi tuần, junior ở công ty phi công nghệ, hợp đồng xác định thời hạn, follow-up.
    - **14–27 — offer và điều kiện**: counteroffer, chọn giữa hai offer, học tiếng Hà Lan, internship/traineeship, nghỉ trong năm đầu, chuyển vùng, chấp nhận lương thấp hơn, chuyên sâu vs tổng quát, công vs tư, đàm phán khi đã công bố dải lương, báo với sếp hiện tại, assessment, trực on-call, ứng tuyển lại sau khi bị từ chối.
    - **28–46 — bản chất công việc và rủi ro**: equity startup, lo ngại đạo đức, chức danh vs phạm vi, thử việc/freelance trước, công ty đang bị mua lại, screening an ninh, nhận offer chưa gặp team, dữ liệu chưa tồn tại, bảo trì mô hình cũ, sếp phi kỹ thuật, stack lạ, đi công tác nhiều, thay người nghỉ đột ngột, quản lý vs kỹ thuật, data engineering thuê ngoài, non-compete, prototype GenAI, lĩnh vực nhàm chán, ngành suy giảm.
    - **47–58 — hình thức làm việc và hợp đồng**: remote toàn phần, chủ nước ngoài không có pháp nhân NL, consultancy vs in-house, tuần 4 ngày, làm data một mình, hợp đồng qua uitzend/payroll, nền tảng AI mua sẵn, vai trò BI khi muốn làm ML, scale-up vs doanh nghiệp lớn, PhD vs ngành, team khác múi giờ, offer có deadline khi còn quy trình khác.
    - **59–60 — quyết định tổng**: có nên đổi việc vào lúc này, và khung ra quyết định cuối cùng.
  - **Cấu trúc mỗi bài**: frontmatter → H1 → schema `Article` (`inLanguage: en`, `about`, 10 `mentions`) → thân bài có bảng/kịch bản → **Real example** (một tình huống có địa danh cụ thể) → Key Takeaways → Where to Start (CTA có link) → 5 FAQ "(Scenario: …)" + schema `FAQPage`.
  - **Ngày đăng**: 2026-12-01 → 2026-12-30, 2 bài/ngày (bài n = ngày ⌈n/2⌉).
  - **Nguyên tắc nội dung**: không bịa số liệu hay mức lương; thực thể pháp lý Hà Lan/EU dùng đúng vai trò (Waadi, WAB, Wet flexibel werken, Arbowet/Arbeidstijdenwet, Rome I, Verordening 883/2004, ketenregeling, transitievergoeding, UWV, IND, NVP Sollicitatiecode, CAO NU, AI Act, GDPR, Pay Transparency Directive); mốc chưa chắc chắn đều kèm khuyến nghị kiểm tra nguồn chính thức (thuế, 30%-regeling, thuiswerkvergoeding, các phase uitzend).
  - **Kiểm định tự động cuối**: **60/60 file, 0 lỗi** — JSON-LD hợp lệ, `@id` khớp slug, headline khớp Title/H1, `Buyer Stage: Decision`, ngày đúng lịch, đủ 5 FAQ và đúng thứ tự Key Takeaways → Where to Start → FAQ, CTA có link, 0 slug trùng với 2026 đã có; thân bài (không tính schema + FAQ) **1.828–2.159 từ, trung bình 1.949**. Checker còn chặn mọi cách diễn đạt gợi ý gói trả phí (`subscription`, `paid plan`, `pricing page`, `€ <số>`, `/month`, `upgrade to`).
  - **Sửa trong lúc làm**: checker báo nhầm cụm "applications per month" ở bài 10 → sửa regex thay vì sửa bài; hầu hết các đợt viết đều ngắn hơn chuẩn nên bổ sung mục thực chất (bối cảnh pháp lý, câu hỏi phỏng vấn, cách xử lý sau khi nhận việc) rồi chạy lại; bài 60 bị thêm nhầm một tiêu đề `## Real example` trùng khi chèn đoạn, đã gỡ.
  - **Chưa làm**: bài social cho cụm này, ảnh minh hoạ, rà soát thủ công từng thực thể. Chưa commit.

## 2026-09-16 (Sáng)

- **09:12**: Viết **60 bài social** cho [`onlyaijobs/2026/november-2026/`](file:///Users/duyle/sickn33/onlyaijobs/2026/november-2026/), mỗi bài viết tháng 11 có đúng 1 bài social (`<số>-<slug>-social.md`), 100% tiếng Anh:
  - **Nội dung**: mỗi bài có câu mở đầu, 2–3 đoạn nêu thực thể và ý chính của bài gốc (không bịa số liệu, không nêu mức lương cụ thể), và một câu chốt.
  - **Icon**: áp dụng ngay quy ước đã dùng cho 120 bài tháng 9–10 — mỗi đoạn mở đầu bằng 1 icon, 5–7 icon/bài, không lặp icon trong cùng bài; 💡 mở đầu · ✅ câu chốt · 🔎 "Browse current jobs" · 📢 "Post your vacancy" · ✉️ "Get in touch" · 📖 "Read the full story"; đoạn thân bài chọn icon theo chủ đề.
  - **CTA theo persona**: ứng viên (01–40, 56–60) → `onlyaijobs.eu/jobs`; nhà tuyển dụng (41–50) → "first listing free: info@onlyaijobs.eu"; tổ chức vùng (51–55) → "Get in touch: info@onlyaijobs.eu".
  - **Kiểm định tự động**: 60/60 bài social khớp 1-1 với bài viết (không thiếu, không mồ côi); link "Read the full story" khớp slug bài gốc; đúng CTA theo persona; dòng hashtag bắt đầu bằng `#OnlyAIJobs`; mọi đoạn (trừ hashtag) đều có icon và không lặp icon trong bài; độ dài **123–157 từ, trung bình 139** (chuẩn 70–200).
  - **Sửa trong lúc kiểm định**: bài 39 lặp icon ✅ (đổi 1 icon thành 📋); bài 47 và 50 dùng ⏱️ nằm ngoài dải icon mà script và bộ icon tháng 9–10 dùng, đã đổi thành 🕒 cho đồng bộ.
  - **Trạng thái**: thư mục `november-2026/` nay có 120 tệp (60 bài + 60 social). Chưa commit.

## 2026-09-15 (Sáng)

- **11:25**: Viết mới **60 bài chuyên sâu chuẩn SEO/GEO-entity** (không tính FAQ) cho [`onlyaijobs/2026/november-2026/`](file:///Users/duyle/sickn33/onlyaijobs/2026/november-2026/), 100% tiếng Anh, theo đúng khung bài tháng 9–10:
  - **Phân bổ chủ đề** (không trùng slug nào với 120 bài tháng 9–10):
    - **01–15, 56–60 — thị trường theo thành phố/vùng (Persona B)**: Heerlen, Best, Oss, Noordwijk, De Bilt, Amstelveen, Aalsmeer, Zaanstad, Den Helder, Lelystad, Westland, Drachten, Achterhoek, Veghel, Eemshaven–Delfzijl · Waalwijk, Moerdijk, Vlissingen, Boxmeer, Bergen op Zoom.
    - **16–40 — hướng dẫn nghề nghiệp (Persona B, 3 bài Persona A)**: vận trù học/tối ưu hoá, dữ liệu không gian, quản trị dữ liệu/data steward, hệ gợi ý, AI giọng nói, NLP tiếng Hà Lan, AI y tế, chuyển dịch năng lượng, ngân hàng–bảo hiểm, khu vực công, research software engineer, consultancy vs in-house, analytics engineer, analyst → data scientist, part-time/4 ngày, hợp đồng lao động, IP & dự án cá nhân, chứng chỉ, PhD → ngành, quay lại sau nghỉ dài, đánh giá tin nhắn recruiter, CV, motivation letter, bài take-home, xử lý bị từ chối.
    - **41–50 — nhà tuyển dụng (Persona C)**: dải lương theo Pay Transparency Directive, AI Act trong tuyển dụng, GDPR khi sàng lọc, SME tuyển data hire đầu tiên, thực tập sinh/afstudeerstage, đào tạo nội bộ vs tuyển mới, từ chối ứng viên, ML engineer hay data scientist trước, dùng agency, vì sao ứng viên từ chối offer.
    - **51–55 — tổ chức vùng (Persona D)**: tỉnh & giữ chân nhân tài, hogeschool/lectoraat, science park/campus, thu hút người quay về (terugkeerders), AiNed & đầu tư AI quốc gia.
  - **Cấu trúc mỗi bài**: frontmatter (Title/Keywords/Buyer Stage/Target Persona/Content Format) → H1 → schema `Article` (`inLanguage: en`, `about`, 10 `mentions`) → thân bài có bảng, kịch bản thực tế, "Common Misconception" → Key Takeaways → Where to Start (CTA có link) → 5 FAQ dạng "(Scenario: …)" + schema `FAQPage`.
  - **CTA theo persona**: ứng viên → "Browse current jobs" (onlyaijobs.eu/jobs); nhà tuyển dụng → "first listing free — info@onlyaijobs.eu"; tổ chức vùng → "Get in touch via info@onlyaijobs.eu".
  - **Ngày đăng**: 2026-11-01 → 2026-11-30, 2 bài/ngày (bài n = ngày ⌈n/2⌉). Lưu ý: bài 32–60 của tháng 10 cũng mang ngày tháng 11 từ trước, nên hai tháng chồng lịch.
  - **Nguyên tắc nội dung**: không bịa số liệu thị trường, không nêu mức lương cụ thể; các mốc pháp lý chưa chắc chắn được ghi kèm khuyến nghị kiểm tra nguồn chính thức (lịch áp dụng nghĩa vụ high-risk của AI Act, luật loontransparantie của Hà Lan, EUDR, Wtta, 30%-regeling, việc RIVM chuyển sang Utrecht Science Park).
  - **Quy trình**: viết từng đợt 2–4 bài, chạy script kiểm định sau mỗi đợt; nhiều bài ra ngắn hơn chuẩn nên đã bổ sung mục thực chất (câu hỏi phỏng vấn, kịch bản, bối cảnh pháp lý/ngành) cho tới khi đạt. Phát hiện và viết bù dải bài 16–20 bị sót trong kế hoạch ban đầu.
  - **Kiểm định tự động cuối**: 60/60 file đánh số 01–60; 60/60 JSON-LD hợp lệ, `@id` khớp slug, headline khớp Title và H1, ngày đúng lịch; đủ 5 FAQ và đúng thứ tự Key Takeaways → Where to Start → FAQ, CTA có link; thân bài (không tính schema + FAQ) **1.800–2.078 từ, trung bình 1.901**; 0 slug trùng tháng 9–10.
  - **Chưa làm**: bài social cho tháng 11, ảnh minh hoạ, rà soát thủ công từng thực thể. Chưa commit.

## 2026-09-14 (Chiều)

- **17:40**: Thêm **icon (emoji)** cho toàn bộ **120 bài social** của OnlyAIJobs ([`september-2026/`](file:///Users/duyle/sickn33/onlyaijobs/2026/september-2026/) và [`october-2026/`](file:///Users/duyle/sickn33/onlyaijobs/2026/october-2026/)) để bài sinh động, dễ đọc lướt hơn:
  - **Cách đặt**: mỗi đoạn mở đầu bằng đúng 1 icon, không lặp icon trong cùng một bài, 4–5 icon/bài; dòng hashtag giữ nguyên. Tiết chế theo giọng văn "thực tế, không kêu gào" (§6.1 [`onlyaijobs_info.md`](file:///Users/duyle/sickn33/onlyaijobs/onlyaijobs_info.md)).
  - **Quy ước**: 💡 câu mở đầu · ✅ câu chốt · 🔎 "Browse current jobs" · 📢 "Post your vacancy" · ✉️ "Get in touch" · 📖 "Read the full story / Full breakdown"; đoạn thân bài chọn icon theo chủ đề (💰 lương/chi phí, 🚲 đi lại/biên giới, 🎓 thực tập/học tập, 📜 hợp đồng/luật, 🤖 dữ liệu/mô hình, 🔍 tìm kiếm/chức danh, 🛡️ an toàn/rủi ro…).
  - **Kiểm định**: 120/120 file khi bỏ icon trùng khớp từng byte với bản trước (không đổi chữ nào); 0 bài lặp icon (đã sửa tay bài 30 tháng 9, câu "Read it twice" bị nhận nhầm là CTA). Chưa commit.

- **15:52**: Viết **60 bài social** cho [`onlyaijobs/2026/october-2026/`](file:///Users/duyle/sickn33/onlyaijobs/2026/october-2026/), theo mẫu tháng 9 (file `<số>-<slug>-social.md`, 100% tiếng Anh):
  - **Nội dung**:
    - Mỗi bài có đoạn mở đầu, 1–2 đoạn nêu thực thể và ý chính của bài gốc, và một câu chốt.
    - Không bịa số liệu; chỉ nêu những thực thể đã có trong bài gốc (ASML, Chemelot, North Sea Port, Borssele, Wet DBA, AI Act…).
  - **CTA theo persona**:
    - Ứng viên (01–40, 56–60): "Browse current jobs: https://onlyaijobs.eu/jobs".
    - Nhà tuyển dụng (41–50): "Post your vacancy — first listing free: info@onlyaijobs.eu".
    - Đối tác vùng (51–55): "Get in touch: info@onlyaijobs.eu".
  - **Link và hashtag**: dòng "Read the full story" lấy slug trực tiếp từ tên file bài viết; hashtag có #OnlyAIJobs và các thẻ theo chủ đề.
  - **Kiểm định**: 60/60 file có link khớp slug và file bài gốc tồn tại, dài 70–200 từ, không có từ tiếng Hà Lan. Chưa commit.

- **15:46**: Audit và viết bổ sung **toàn bộ 60 bài** trong [`onlyaijobs/2026/october-2026/`](file:///Users/duyle/sickn33/onlyaijobs/2026/october-2026/) theo chuẩn SEO/GEO-entity (không tính FAQ), 100% tiếng Anh:
  - **Kết quả audit ban đầu**:
    - 26/60 bài viết bằng tiếng Hà Lan.
    - 29 bài quá ngắn: nhóm 01–14 có 358–1.224 từ, nhóm 48–60 có 358–569 từ, bài 44 và 47 khoảng 1.600 từ.
    - Cả 60 bài thiếu `inLanguage`/`about`/`mentions`, thiếu "Key Takeaways" và có CTA nằm giữa bài.
  - **Viết lại / dịch sang tiếng Anh**:
    - Viết lại toàn bộ 26 bài tiếng Hà Lan và mở rộng các bài ngắn.
    - Các bài dài tiếng Anh (15, 17, 19, 21–27, 31–33, 37, 39, 41, 43–45, 47) được tái cấu trúc bằng script: thêm schema, chèn mục thực thể + Key Takeaways, chuyển CTA xuống cuối.
  - **Thực thể thật bổ sung (ví dụ)**:
    - Tổ chức, doanh nghiệp: TU Delft, Deltares, WUR, NPEC, Kadaster, Beeld & Geluid, Wetsus, Automotive Campus Helmond, Tradeport Venlo, Royal Schiphol Group, RDW, NAM, ASTRON/LOFAR, Seed Valley, ASML, Thales Nederland, Chemelot, North Sea Port, Borssele Wind Farm Zone.
    - Luật và chuẩn mực: AI Act, Seveso III, EU ETS, NIS2, Pay Transparency Directive, Wet DBA, Waadi, WAB, NVP Sollicitatiecode.
  - **Nguyên tắc nội dung**: không bịa số liệu. Bài 19 (Vlaardingen) được đính chính rằng Unilever đã chuyển R&D thực phẩm sang Wageningen Campus năm 2019.
  - **Đổi slug sang tiếng Anh cho 27 bài**:
    - 26 bài tiếng Hà Lan và bài 54 (slug cũ chứa "gemeente").
    - Ví dụ: `ai-vacatures-*` → `ai-jobs-*`, `zzp-vs-vast-contract-fiscale-overwegingen` → `freelance-or-permanent-contract-tax-considerations`.
    - File mới tạo bằng Write, file cũ xoá bằng `git rm`. Không có chỗ nào khác trong repo trỏ tới slug cũ.
  - **Kiểm định tự động**:
    - 60/60 JSON-LD hợp lệ, `inLanguage: en`, `@id` khớp slug, ≥5 mentions.
    - Đủ 5 FAQ, thứ tự Key Takeaways → Where to Start → FAQ, CTA có link.
    - Thân bài 1.802–2.781 từ (trung bình 2.094). 0 cụm từ tiếng Hà Lan còn sót.
  - **Lưu ý**: thư mục `october-2026/` không có bài social nào (tháng 9 có). Chưa commit.

- **14:15**: Chuyển **toàn bộ bài tiếng Hà Lan** trong [`onlyaijobs/2026/september-2026/`](file:///Users/duyle/sickn33/onlyaijobs/2026/september-2026/) sang **tiếng Anh**, đúng yêu cầu gốc là 100% tiếng Anh:
  - **Viết lại 23 bài + 23 bài social** (06, 09, 11, 13, 22, 23, 24, 27, 28, 32, 35, 37, 39, 41, 44, 47, 48, 49, 52, 53, 55, 57, 59):
    - Giữ nguyên độ sâu thực thể, bảng biểu và 5 FAQ.
    - `inLanguage` đổi từ `nl` sang `en`.
    - Tiêu đề mục thống nhất: "Key Takeaways", "Where to Start", "Frequently Asked Questions".
    - Tên cơ quan/luật Hà Lan ghi tên tiếng Anh trước, tên gốc trong ngoặc.
  - **Đổi slug + tên file bằng `git mv` cho 24 cặp bài**:
    - Thay `ai-vacatures-*` → `ai-jobs-*`.
    - Ví dụ: `gratis-ai-vacature-plaatsen` → `post-ai-vacancy-free`; `brainport-model-elders-in-nederland` → `brainport-model-beyond-eindhoven`.
    - `@id` schema và link trong bài social cập nhật theo slug mới.
  - **Chuẩn hóa tên cơ quan trong 8 bài tiếng Anh sẵn có** (07, 08, 10, 21, 33, 36, 46, 54): CBS → Statistics Netherlands, KiM, RVO, ROA, College voor de Rechten van de Mens → Netherlands Institute for Human Rights…
  - **Giữ lại có chủ đích**:
    - Bảng thuật ngữ tin tuyển dụng tiếng Hà Lan có dịch nghĩa ở bài 23 (hữu ích cho ứng viên quốc tế).
    - Tên riêng không dịch (Vrije Universiteit, Nationale Vacaturebank, Regio Foodvalley).
    - Từ khóa tìm kiếm tiếng Hà Lan trong trường `Keywords` (ví dụ `ai vacatures amsterdam`).
  - **Kiểm định tự động**:
    - 60/60 JSON-LD hợp lệ, `inLanguage: en`, `@id` khớp slug.
    - Đủ 5 FAQ, đúng thứ tự Key Takeaways → Where to Start → FAQ.
    - Thân bài ≥ 1.800 từ, link social khớp slug.
    - 0 tham chiếu slug cũ trong repo. Chưa commit.
  - **Còn tồn**: thư mục `october-2026/` vẫn còn khoảng 22 bài tiếng Hà Lan, chưa động đến.

## 2026-09-14 (Sáng)

- **11:26**: Viết bổ sung chuyên sâu **toàn bộ 60 bài** trong [`onlyaijobs/2026/september-2026/`](file:///Users/duyle/sickn33/onlyaijobs/2026/september-2026/) để đạt chuẩn SEO/GEO-entity (không tính phần FAQ):
  - **Độ dài phần thân (không tính FAQ + schema)**: trước 802–1.710 từ (trung bình ~1.230) → sau **1.807–2.467 từ (trung bình 1.952)**, tương đương chuẩn bài Manifera (~2.000 từ).
  - **Chiều sâu thực thể (entity)**: bổ sung các thực thể thật, kiểm chứng được cho từng bài:
    - Trường đại học, viện nghiên cứu và campus (TU/e, EAISI, JADS, UvA, CWI, RUG, Radboud, Donders, LUMC, Leiden Bio Science Park, UT, Brightlands, WUR…)
    - Cơ quan nhà nước và luật (IND, 30%-regeling, AI Act, AVG, DORA, Solvency II, CSRD/ESRS E1, WPM, Wet DBA, NVP Sollicitatiecode, EU Pay Transparency Directive…)
    - Tuyến giao thông, cụm ngành và nhà tuyển dụng đang có tin trên OnlyAIJobs (Heijmans, Rexel, VINCI Energies)
  - **Nguyên tắc nội dung**: tuân thủ `onlyaijobs_info.md`, không bịa số liệu thị trường; mốc pháp lý chưa chắc chắn được ghi kèm khuyến nghị kiểm tra nguồn chính thức.
  - **Schema Article**: thêm `inLanguage`, `about` và `mentions` cho cả 60 bài. Giữ nguyên 5 FAQ và schema `FAQPage`.
  - **Cấu trúc bài**:
    - Chuyển CTA "Where to Start / Waar te beginnen" từ giữa bài xuống cuối (trước FAQ) ở hơn 50 bài.
    - Thêm phần "Key Takeaways / Kernpunten" ngay trước CTA.
    - Sửa lỗi bài 59 (Maastricht) có CTA nằm giữa bài.
  - **Kiểm định tự động**: 60/60 JSON-LD hợp lệ, 60/60 đủ 5 FAQ, mỗi bài đúng 1 CTA ở cuối có link, 0 bài dưới 1.800 từ. Diff: 60 file thay đổi. Bài social không bị động đến. Chưa commit.

## 2026-09-08 (Chiều)

- **18:35**: Làm bộ tài liệu marketing cho **OnlyAIJobs** — thư mục `onlyaijobs/` trước đó chỉ có 3 báo cáo audit, không có tài liệu thương hiệu hay kế hoạch nào. Trước khi viết, đã **quét trực tiếp https://onlyaijobs.eu** để lấy dữ liệu thật.
  - **Phát hiện lớn nhất khi quét — WAF đang đảo ngược hoàn toàn**: sau 39 ngày kể từ audit đầu tiên, BunkerWeb vẫn chặn `/`, `/robots.txt`, `/sitemap.xml` (302 → `/challenge`) với curl trần, UA Chrome **và UA Googlebot**. Nhưng **GPTBot/1.0 và ClaudeBot/1.0 nhận HTTP 200 với toàn bộ nội dung**. Trong khi đó `robots.txt` lại ghi `Allow: /` cho Googlebot/Bingbot và `Disallow: /` cho `User-agent: *` — tức là hai bot site *muốn* mời thì bị tường lửa chặn, hai bot site *cấm* thì tường lửa mở cửa. Nhờ đường này mới lần đầu đọc được nội dung thật của site.
  - **8 lỗi cấu trúc lần đầu đánh giá được** (hai audit trước bị chặn hoàn toàn nên không thấy): (1) không có `JobPosting` schema nào → không đủ điều kiện vào Google Jobs; (2) không có URL riêng cho từng tin tuyển dụng; (3) mọi trang phân trang canonical về `/jobs` → 42/52 tin vô hình với công cụ tìm kiếm; (4) **4/9 URL trong sitemap trả về vỏ Admin Portal rỗng** (gồm `/pages/info-for-employers` và `/pages/info-for-job-seekers` — hai trang thương mại quan trọng nhất), `/llms.txt` và `/job/list` cũng vậy; (5) `BreadcrumbList` trỏ crawler vào chính `/job/list` rỗng đó; (6) `index-sitemap.xml` sai cú pháp (phần tử `<sitemap>` trỏ tới trang, không phải tệp sitemap); (7) hreflang không đối xứng — trang EN khai `en` hai lần và thiếu hoàn toàn `nl` nên Google sẽ bỏ qua cả cụm, dù site có bản NL thật tại `/nl`; (8) blog rỗng 0 bài, 5/11 danh mục không có tin nào.
  - **Bức tranh nguồn cung**: 52 tin, ~40 nhà tuyển dụng (Accenture, Cegeka, Sendcloud, Mollie, Heijmans, Rexel, VINCI Energies, Boltrics, Winparts…), **100% tin đều hiển thị "Posted 1 month ago"**, 49/52 ở Hà Lan, 3 tin ở Mỹ qua aggregator Lensa, 100% full-time.
  - **Mâu thuẫn định vị phát hiện được**: meta và schema nói *"European job board"* / *"top European companies"*, tên miền `.eu`; nhưng nội dung trang chủ nói về sinh viên **Noord-Brabant** rời quê ra **Randstad** và hiển thị việc làm ở **cấp độ địa chỉ chính xác** kèm khoảng cách từ nhà. Hai câu chuyện nhắm hai tập từ khóa và hai tập đối thủ khác nhau — đã đưa thành quyết định số 2 phải chốt, kèm khuyến nghị rõ chọn phương án vùng Hà Lan (mọi bằng chứng đều chỉ về hướng đó).
  - **8 tài liệu đã tạo** (2.071 dòng):
    - [`onlyaijobs/seo-geo-audit-onlyaijobs-eu-2026-09-08.md`](file:///Users/mac/Library/Mobile%20Documents/com~apple~CloudDocs/sickn33/onlyaijobs/seo-geo-audit-onlyaijobs-eu-2026-09-08.md) (246 dòng) — audit lần 3 với toàn bộ bằng chứng thô thu hôm nay
    - [`onlyaijobs/onlyaijobs_info.md`](file:///Users/mac/Library/Mobile%20Documents/com~apple~CloudDocs/sickn33/onlyaijobs/onlyaijobs_info.md) (218 dòng) — master brief tương đương `manifera_info.md`, mọi trường chưa xác minh được đánh dấu 🟥 **CẦN BỔ SUNG** thay vì bịa
    - [`onlyaijobs/seo_geo_plan_onlyaijobs.md`](file:///Users/mac/Library/Mobile%20Documents/com~apple~CloudDocs/sickn33/onlyaijobs/seo_geo_plan_onlyaijobs.md) (446 dòng) — kế hoạch theo **4 cổng chặn** nối tiếp nhau, yêu cầu đầy đủ của `JobPosting` schema, kiến trúc programmatic SEO kèm **ngưỡng tối thiểu số tin** để không sinh trang rỗng, kế hoạch blog từ 0 bài
    - [`onlyaijobs/google_ads_keywords_onlyaijobs.md`](file:///Users/mac/Library/Mobile%20Documents/com~apple~CloudDocs/sickn33/onlyaijobs/google_ads_keywords_onlyaijobs.md) (262 dòng) — 7 chiến dịch, 9 ad group song ngữ EN/NL, 5 danh sách negative
    - [`onlyaijobs/google_ads_rsa_copy_onlyaijobs.md`](file:///Users/mac/Library/Mobile%20Documents/com~apple~CloudDocs/sickn33/onlyaijobs/google_ads_rsa_copy_onlyaijobs.md) (238 dòng) — 79 headline + 24 description EN/NL, đã đếm ký tự bằng script, 0 dòng vượt giới hạn 30/90
    - [`onlyaijobs/paid_ads_plan.md`](file:///Users/mac/Library/Mobile%20Documents/com~apple~CloudDocs/sickn33/onlyaijobs/paid_ads_plan.md) (232 dòng) — đa kênh, 3 tier €1.140/€2.600/€5.000, UTM có trường `<side>` bắt buộc để tách hai phía marketplace
    - [`onlyaijobs/implementation_plan.md`](file:///Users/mac/Library/Mobile%20Documents/com~apple~CloudDocs/sickn33/onlyaijobs/implementation_plan.md) (284 dòng) — kế hoạch 12 tháng, phân tích đối thủ, 5 kênh lấy nguồn tin xếp theo chi phí, 8 câu hỏi cần chốt
    - [`onlyaijobs/extra-keywords.md`](file:///Users/mac/Library/Mobile%20Documents/com~apple~CloudDocs/sickn33/onlyaijobs/extra-keywords.md) (145 dòng) — 9 nhóm seed keyword EN/NL
  - **Khác biệt căn bản so với bộ tài liệu Manifera**: Manifera có CSV 1.595 từ khóa nên mọi con số đều là dữ liệu thật; OnlyAIJobs **chưa từng chạy nghiên cứu từ khóa nào**, nên toàn bộ ô Volume/Bid ghi `TBD` kèm hướng dẫn cách lấy dữ liệu — không điền số ước đoán vào bất kỳ bảng nào.
  - **Luận điểm chiến lược xuyên suốt**: đây là marketplace hai chiều đang thiếu hàng (52 tin cũ 1 tháng). Nguyên tắc **"mua nguồn cung, đừng mua nhu cầu"** — mọi nhóm quảng cáo nhắm người tìm việc bị khóa sau cột mốc 120 tin đang hiệu lực; ngân sách giai đoạn đầu dồn hết vào việc lấy thêm tin tuyển dụng, và kênh rẻ nhất không phải quảng cáo mà là quay lại 40 nhà tuyển dụng đã đăng + đối tác vùng (Brainport Eindhoven, Midpoint Brabant, gemeente, TU/e, Fontys) — vì câu chuyện chống chảy máu nhân tài vùng chính là mục tiêu chính sách của họ.
  - **Kiểm định**: 0 link nội bộ gãy giữa 8 tài liệu; toàn bộ bằng chứng kỹ thuật đều kèm lệnh curl tái lập được; chứng chỉ TLS xác minh lại hôm nay (cấp 9/8/2026, hết hạn 7/11/2026 — bình thường).
- **17:40**: Bổ sung **bộ 6 tài liệu marketing cho Manifera** — trước đây LaunchStudio có đủ kế hoạch SEO/Ads/triển khai còn Manifera thì không có tài liệu nào, dù kho nội dung Manifera lớn hơn (1.460 bài EN so với 1.330 bài của LaunchStudio):
  - [`manifera/google_ads_keywords_manifera.md`](file:///Users/mac/Library/Mobile%20Documents/com~apple~CloudDocs/sickn33/manifera/google_ads_keywords_manifera.md) (347 dòng): 9 chiến dịch, 8 ad group, ~90 từ khóa **kèm volume/competition/bid thật** trích từ `keyword-planner-manifera.com-2026-06-12 (1).csv`, 6 danh sách negative dùng chung, ad extensions, lộ trình 30 ngày. Khác với bản LaunchStudio (các ô từ khóa để trống), bản này điền đầy đủ dữ liệu.
  - [`manifera/google_ads_rsa_copy_manifera.md`](file:///Users/mac/Library/Mobile%20Documents/com~apple~CloudDocs/sickn33/manifera/google_ads_rsa_copy_manifera.md) (286 dòng): 105 headline + 28 description cho 7 nhóm quảng cáo, **đã đếm ký tự bằng script** — 100% nằm trong giới hạn 30/90 của Google, kèm chiến lược ghim vị trí và lịch xoay copy.
  - [`manifera/paid_ads_plan.md`](file:///Users/mac/Library/Mobile%20Documents/com~apple~CloudDocs/sickn33/manifera/paid_ads_plan.md) (322 dòng): kế hoạch đa kênh (Google, LinkedIn ABM, thư mục agency Clutch/Sortlist, Bing, Meta, Reddit), 3 mức ngân sách €3.000/€6.000/€12.000, quy ước UTM, 3 landing page bắt buộc, KPI và checklist 90 ngày.
  - [`manifera/seo_geo_plan_vendor_keywords.md`](file:///Users/mac/Library/Mobile%20Documents/com~apple~CloudDocs/sickn33/manifera/seo_geo_plan_vendor_keywords.md) (543 dòng): kiến trúc pillar/cluster ánh xạ **đúng 17 thư mục nội dung thật**, 5 brief money page, kế hoạch xuất bản 1.382 bài theo 5 pha, kế hoạch thực thể/schema ở tầng Yoast, bản viết lại `llms.txt`, lịch 90 ngày.
  - [`manifera/implementation_plan.md`](file:///Users/mac/Library/Mobile%20Documents/com~apple~CloudDocs/sickn33/manifera/implementation_plan.md) (278 dòng): kế hoạch marketing tổng thể 12 tháng — hiện trạng, đối thủ, định vị, kênh, referral, CRO, KPI theo quý, ngân sách, 4 phase, 7 câu hỏi cần ban lãnh đạo quyết.
  - [`manifera/extra-keywords.md`](file:///Users/mac/Library/Mobile%20Documents/com~apple~CloudDocs/sickn33/manifera/extra-keywords.md) (95 dòng): seed keyword cho 7 mảng CSV không phủ (Magento/webshop, staff augmentation, legacy modernization, EU cloud/GDPR, ngành dọc, AI, so sánh thương hiệu).
  - **Ba phát hiện định hình toàn bộ bộ tài liệu**:
    1. **CSV từ khóa gây hiểu lầm nặng**: tổng 137.460 volume/tháng nhưng riêng `software in software` (49.500 — rác cú pháp) và `dev ops` (5.400 — intent nghề nghiệp) đã chiếm 40%. Nhu cầu tìm kiếm thương mại thật chỉ ~900–1.200 lượt/tháng toàn cầu. Tiền nằm ở từ khóa volume thấp nhưng bid cao: `custom software development companies` chỉ 70 volume nhưng bid $14,33–$34,36.
    2. **1.460 bài đã viết nhưng theo kiểm kê chỉ ~78 mục được đánh dấu đã đăng** — Manifera không thiếu nội dung, thiếu kênh phân phối và kiến trúc. Nút thắt thực tế là cơ chế publish hàng loạt (đăng tay 25 bài/tuần mất 55 tuần).
    3. **200 bài local đã kiểm tra: không có rủi ro doorway page** — mẫu Amsterdam (persona CTO, góc Zuidas) và Heemskerk (persona CFO, góc chi phí IJmond) khác biệt thật sự, 1.800–2.200 từ mỗi bài, không phải bản thay tên thành phố.
  - **Quyết định nhất quán xuyên suốt**: toàn bộ tài liệu thuần tiếng Anh cho manifera.com (phần `/nl/` cũ đã ngừng theo Finding #6 của audit) — không có ad group hay landing page tiếng Hà Lan vì không có trang tiếng Hà Lan để đổ traffic vào.
  - **Kiểm định**: 0 link nội bộ gãy giữa 6 tài liệu; mọi số volume/bid đối chiếu lại trực tiếp với CSV gốc; số bài viết đếm lại từ hệ thống tệp là **1.460** (nhật ký ngày 08/09 ghi 1.459 do một bài có chữ "social" trong slug bị lọc nhầm khi đếm).
- **17:25**: Xử lý dứt điểm lỗi **trùng slug/URL giữa các bài viết khác nhau** trên cả hai site, đồng thời vá nốt một biến thể placeholder bị bỏ sót ở bước thay link ban đầu:
  - **Bản chất lỗi**: nhiều bài viết hoàn toàn khác nhau (độ tương đồng nội dung chỉ 5–18%) lại dùng chung một slug, tức khi đăng lên web chúng sẽ đè lên cùng một URL — bài đăng sau ghi đè bài đăng trước. Đây là lỗi cấu trúc, không phải trùng lặp nội dung.
  - **Quy mô thực tế lớn hơn ước tính ban đầu**: rà lại toàn bộ theo slug tệp (thay vì chỉ theo canonical) cho thấy **71 nhóm trùng / 162 bài** — LaunchStudio 12 nhóm (`2026/november-2026` 11 nhóm + 1 cặp `role-of-ai-product-manager` giữa `july-2026` và `august-2026`), Manifera 59 nhóm trải khắp `2026/` và `extra-7-random`.
  - **Cách xử lý**: mỗi nhóm giữ nguyên bài sớm nhất theo thứ tự tháng xuất bản (`july` -> `december`, cụm `2026-extra` xếp sau); **91 bài còn lại (11 + 80, chạy làm hai đợt) được đặt slug mới** sinh từ tiêu đề H1 theo công thức `<từ-khóa-chính>-<3 từ đặc trưng>`, giữ nguyên từ khóa SEO ở đầu slug để không mất tín hiệu tìm kiếm. 62/91 slug tự sinh được rà và chỉnh tay lại cho gọn nghĩa (ví dụ `devops-software-tools-fix-broken` -> `devops-software-tools-cant-fix-processes`).
  - **Đổi tên đồng bộ 207 tệp**: mỗi bài kéo theo toàn bộ biến thể (`.md`, `_dutch.md`, `-social.md`, `-social_dutch.md`, ảnh `_pic`), thực hiện bằng `git mv` để giữ lịch sử; đồng thời cập nhật URL `/blog/<slug>` bên trong chính các tệp đó.
  - **Cập nhật 4 bảng kiểm kê**: sửa đúng dòng chứa đường dẫn tệp được đổi tên (không thay thế mù toàn cục, tránh đụng nhầm các bài trùng số thứ tự ở thư mục khác).
  - **Vá placeholder bị bỏ sót**: phát hiện thêm biến thể `[Link]` (khác với `[Link to article]` / `[Link naar artikel]` đã xử lý) trong **147 bài social** — 126 của LaunchStudio, 30 của Manifera. Đã thay bằng URL thật theo đúng thứ tự ưu tiên như trước (120 lấy từ schema bài gốc, 27 theo quy tắc slug).
  - **Kiểm định toàn diện sau khi chạy**: 0 nhóm trùng slug còn lại (LaunchStudio 1.330 bài, Manifera 1.459 bài); 0 canonical bị hai bài khác nhau dùng chung; 0 tệp social mồ côi và 0 bài viết thiếu social ở cả hai site; 0 link gãy trên 5.290 liên kết tệp trong 4 bảng kiểm kê; 0 placeholder link còn sót.
- **16:41**: Sửa lỗi **nhầm lẫn ngôn ngữ EN/NL** trong 960 bài viết tiếng Hà Lan của LaunchStudio (`2026/` và `2026-extra/`) — lỗi phát hiện được trong lúc thay link social ở bước trước:
  - **Lỗi 1 — canonical sai ngôn ngữ (500 bài)**: `mainEntityOfPage.@id` của bài NL trỏ về `https://launchstudio.eu/en/blog/<slug>` thay vì `/nl/blog/<slug>`. Hệ quả SEO: bài Hà Lan tự khai canonical là bản tiếng Anh, khiến Google gộp hai phiên bản làm nội dung trùng lặp và loại bản NL khỏi kết quả tìm kiếm tiếng Hà Lan.
  - **Lỗi 2 — author.url sai ngôn ngữ (490 bài)**: trường `author.url` trong JSON-LD trỏ `https://launchstudio.eu/en/` thay vì `/nl/`.
  - **Lỗi 3 — link CTA trong thân bài trỏ sang site tiếng Anh (926 bài, 1.436 lượt)**: các nút kêu gọi hành động trong bài Hà Lan dẫn người đọc sang trang tiếng Anh — `/en/#contact` (608), `/en/` (403), `/en/#calculator` (222), `/en/#packages` (112), `/en/#process` (87), `/en/#proof` (4).
  - **Lỗi 4 — nhãn link lệch href (4 bài)**: sau khi sửa href, phần chữ hiển thị của link vẫn ghi `launchstudio.eu/en/#...` trong khi href đã là `/nl/`; đã đồng bộ lại nhãn.
  - **Cố ý giữ nguyên 3 liên kết**: 2 link tới `/en/insights/...` (chưa có bản `/nl/` tương ứng trong repo) và 1 URL chiến dịch quảng cáo tiếng Anh trong [`launchstudio/paid_ads_plan_dutch.md`](file:///Users/mac/Library/Mobile%20Documents/com~apple~CloudDocs/sickn33/launchstudio/paid_ads_plan_dutch.md) (đúng chủ đích, không phải lỗi).
  - **Kiểm định**: 0 bài NL còn canonical/author/link trỏ nhầm `/en/`; 0 bài EN trỏ nhầm `/nl/`; **1.495 khối JSON-LD parse thành công 100%**, không khối nào hỏng cú pháp sau khi sửa.
  - **Tồn đọng đã ghi nhận, chưa xử lý**: 206 bài LaunchStudio trong `2026/` **hoàn toàn không có khối JSON-LD**; 862 bài LaunchStudio + 406 bài Manifera thiếu `mainEntityOfPage`; 862 bài LaunchStudio + 46 bài Manifera thiếu `datePublished`; gần như toàn bộ bài của cả hai site thiếu `inLanguage` và chưa có khai báo `hreflang` cho cặp EN/NL.
- **16:16**: Thay thế toàn bộ placeholder link trong **3.785 bài đăng Social Media** của cả LaunchStudio và Manifera bằng URL bài viết thật, xử lý tự động bằng script Python có kiểm định nhiều lớp:
  - **Phạm vi**: 2.540 tệp `launchstudio/` + 1.245 tệp `manifera/`, trải khắp `2026-extra/` (21 cụm) và `2026/` (6 thư mục theo tháng của mỗi site). Hai dạng placeholder được xử lý: `[Link to article]` (2.525 tệp) và `[Link naar artikel]` (1.260 tệp).
  - **Nguồn URL theo thứ tự ưu tiên** (không suy đoán khi đã có dữ liệu chuẩn):
    1. **Schema (2.697 tệp)**: đọc trực tiếp `mainEntityOfPage.@id` trong JSON-LD của chính bài viết gốc tương ứng — nguồn chuẩn xác tuyệt đối, giữ nguyên cả các slug đã rút gọn khác tên tệp (105 trường hợp, ví dụ `44-what-does-production-ready-actually-mean-ai-application.md` -> `/blog/what-does-production-ready-mean-ai-application`).
    2. **Bài song ngữ (162 tệp)**: bài cùng ngôn ngữ thiếu schema thì mượn slug từ bài ngôn ngữ còn lại rồi hoán đổi tiền tố `/en/` <-> `/nl/`.
    3. **Quy tắc slug (926 tệp)**: bỏ tiền tố số thứ tự và hậu tố ngôn ngữ, ghép theo cấu trúc site. Đã đối chiếu quy tắc này với 3.680/3.785 URL lấy từ schema để xác nhận độ khớp trước khi áp dụng.
  - **Cấu trúc URL**: `https://launchstudio.eu/en/blog/<slug>` (1.270), `https://launchstudio.eu/nl/blog/<slug>` (1.270), `https://www.manifera.com/blog/<slug>` (1.245).
  - **Phát hiện & xử lý lỗi dữ liệu tồn đọng**: **443 bài viết tiếng Hà Lan** khai báo `mainEntityOfPage` trỏ nhầm sang URL `/en/` thay vì `/nl/` (tập trung ở `extra-2`, `extra-3`, `extra-4`, `extra-5-local`, `extra-6-random`, `extra-7-longtail` và `2026/december-2026`). Script đã sao chép trung thực URL sai này nên đã chạy bước hiệu chỉnh riêng, đưa 443 bài social NL về đúng `/nl/blog/`. **Lưu ý: bản thân 443 tệp bài viết NL vẫn còn canonical sai — cần sửa ở bước riêng.**
  - **Kiểm định sau khi chạy**: 0 placeholder còn sót trong toàn bộ tệp social; 0 bài social NL trỏ nhầm `/en/`; 0 bài social EN trỏ nhầm `/nl/`; 3.749 URL duy nhất trên 3.785 tệp (36 tệp trùng URL là do 11 cặp bài trùng slug có sẵn ở `2026/november-2026` và 4 nhóm bài trùng tiêu đề của Manifera giữa các tháng — vấn đề nội dung trùng lặp có từ trước, không phải lỗi thay link).
  - **Sản phẩm phụ**: bảng ánh xạ đầy đủ `tệp -> URL -> nguồn` được lưu lại phục vụ đối soát khi đăng bài.
- **13:52**: Tiếp tục tạo ảnh minh họa cho **Bài 77** thuộc [`launchstudio/2026-extra/extra-8-decision/`](file:///Users/mac/Library/Mobile%20Documents/com~apple~CloudDocs/sickn33/launchstudio/2026-extra/extra-8-decision/) chuẩn **Phong cách & Thị giác Hình 47** (Modern flat-ish vector illustration / Dribbble corporate tech style, 100% Zero text/numbers, tỷ lệ 16:9 `1024x576` PNG):
  - **Bài 77**: `77-launchstudio-vs-ai-coding-agent-autonomous.md` -> [`77-launchstudio-vs-ai-coding-agent-autonomous_pic.png`](file:///Users/mac/Library/Mobile%20Documents/com~apple~CloudDocs/sickn33/launchstudio/2026-extra/extra-8-decision/77-launchstudio-vs-ai-coding-agent-autonomous_pic.png)
    - *Layout*: Bố cục đối chiếu năng lực kiểm định kiến trúc (Autonomous Sandbox Loop vs Senior Human-AI Engineering Judgment Crucible). Bên trái là khoang kính hình trụ chứa robot tự hành quay vòng lặp code và thẻ xanh tự phê duyệt khép kín; ở trung tâm và bên phải, kỹ sư cao cấp và robot AI trợ thủ (visor cyan) phối hợp phân tích mô hình kiến trúc hologram đa tầng, lắp đặt tấm khiên bảo vệ Row-Level Security ngọc lục bảo dày dặn và két webhook bọc ổ khóa vàng kết nối đường ống dữ liệu cyan mượt mà. 100% không chữ/số.
  - **Xử lý tỷ lệ & Lưu tệp**: Cắt crop chuẩn tỷ lệ 16:9 (`1024x576`), tối ưu hóa nén PNG và lưu đồng thời vào thư mục bài viết và artifacts.
  - **Ghi chú hạn ngạch tạo ảnh**: Công cụ tạo ảnh bản quyền hệ thống đạt ngưỡng giới hạn hạn ngạch tạm thời (Gemini 3.1 Flash Image Quota 429) khi khởi tạo Bài 78 (thông báo reset sau khoảng 8 phút, dự kiến lúc 14:01). Tuân thủ nghiêm ngặt quy tắc Workspace (không sử dụng pollinations.ai), tạm dừng tại Bài 77 và báo cáo người dùng.
- **13:51**: Tiếp tục tạo ảnh minh họa cho **Bài 76** thuộc [`launchstudio/2026-extra/extra-8-decision/`](file:///Users/mac/Library/Mobile%20Documents/com~apple~CloudDocs/sickn33/launchstudio/2026-extra/extra-8-decision/) chuẩn **Phong cách & Thị giác Hình 47** (Modern flat-ish vector illustration / Dribbble corporate tech style), tuân thủ nguyên tắc bố cục khác biệt hoàn toàn (Non-Repetitive Layouts / Visual Diversity), 100% Zero text/numbers, tỷ lệ 16:9 (`1024x576`) PNG:
  - **Bài 76**: `76-environment-variable-mistake-exposes-api-keys.md` -> [`76-environment-variable-mistake-exposes-api-keys_pic.png`](file:///Users/mac/Library/Mobile%20Documents/com~apple~CloudDocs/sickn33/launchstudio/2026-extra/extra-8-decision/76-environment-variable-mistake-exposes-api-keys_pic.png)
    - *Layout*: Phân vùng kiến trúc đẳng cự sâu giữa khoang kính frontend công cộng và hầm máy chủ bảo mật ngầm (Deep Isometric Public Client Atrium & Fortified Server Vault Air-Gap). Bên trái là khoang kính trong suốt đại diện cho trình duyệt frontend phía client, nơi indie founder an tâm theo dõi giao diện ứng dụng trên tablet mà không còn bất kỳ secret key nào bị lộ; ở giữa là cổng gateway an ninh phát sáng với phễu lọc proxy xanh ngọc emerald và cyan; bên phải trong hầm máy chủ kiên cố, kỹ sư backend cao cấp và robot AI trợ thủ (visor cyan) bảo vệ các lăng kính API key vàng và credential tối mật trong tủ rack máy chủ bọc khiên bảo mật và ổ khóa xanh ngọc. Luồng dữ liệu an toàn cyan lưu thông trơn tru qua cổng proxy. 100% không chữ/số.

## 2026-09-08 (Sáng)

- **11:38**: Rà soát và đối chiếu **Bài 01** thuộc [`launchstudio/2026-extra/extra-8-decision/`](file:///Users/duyle/sickn33/launchstudio/2026-extra/extra-8-decision/):
  - Phát hiện tệp tiếng Hà Lan [`01-launchstudio-vs-freelance-marketplaces-upwork-fiverr-dutch.md`](file:///Users/duyle/sickn33/launchstudio/2026-extra/extra-8-decision/01-launchstudio-vs-freelance-marketplaces-upwork-fiverr-dutch.md) và tệp mạng xã hội [`01-launchstudio-vs-freelance-marketplaces-upwork-fiverr-social-dutch.md`](file:///Users/duyle/sickn33/launchstudio/2026-extra/extra-8-decision/01-launchstudio-vs-freelance-marketplaces-upwork-fiverr-social-dutch.md) bị lệch tiêu đề và sai khác toàn bộ nội dung (nội dung cũ về Bram van Dijk / LeadPulse thay vì bản gốc về Daniel Verhoeven / ClauseCheck).
  - Dịch lại chuẩn xác 100% từ bản tiếng Anh sang tiếng Hà Lan:
    - Tiêu đề: `"LaunchStudio vs. Freelance Marktplaatsen: Wat Upwork en Fiverr U Niet Vertellen Over AI-Code"`.
    - Chuẩn cấu trúc 5 câu hỏi FAQ và schema JSON-LD `FAQPage` + `Article` theo đúng Workspace Rules.
    - Đồng bộ bài viết social Dutch và cập nhật dòng 1 cụm Extra 8 trong [`launchstudio/extra_content_inventory.md`](file:///Users/duyle/sickn33/launchstudio/extra_content_inventory.md).
- **09:10**: Tiếp tục hoàn thiện thêm 9 hình ảnh minh họa tiếp theo (**Bài 67 đến Bài 75**, tổng cộng 9 ảnh) thuộc [`launchstudio/2026-extra/extra-8-decision/`](file:///Users/duyle/sickn33/launchstudio/2026-extra/extra-8-decision/), tuân thủ nghiêm ngặt **nguyên tắc mỗi hình là 1 layout cấu trúc hoàn toàn khác nhau** (Non-Repetitive Layouts / Visual Diversity), chuẩn **Phong cách & Thị giác Hình 47** (Modern flat-ish vector illustration / Dribbble corporate tech style, 100% Zero text/numbers, tỷ lệ 16:9 `1024x576` PNG):
  - **Bài 67**: `67-no-code-backend-first-api-rate-limit.md` -> [`67-no-code-backend-first-api-rate-limit_pic.png`](file:///Users/duyle/sickn33/launchstudio/2026-extra/extra-8-decision/67-no-code-backend-first-api-rate-limit_pic.png)
    - *Layout*: Đường ống dẫn khí nén ngang (Architectural horizontal pneumatic pipeline flow) & van điều tiết rate-limiting. Bó thẻ yêu cầu magenta dồn vào phễu bên trái; ở giữa AI robot và DevOps điều chỉnh van quay, xả tải thừa vào bể đệm làm mát; bên phải dòng gói tin xanh mint chảy nhịp nhàng vào 3 nhánh cụm cloud và máy chủ.
  - **Bài 68**: `68-agency-productized-ai-launch-service-case-study.md` -> [`68-agency-productized-ai-launch-service-case-study_pic.png`](file:///Users/duyle/sickn33/launchstudio/2026-extra/extra-8-decision/68-agency-productized-ai-launch-service-case-study_pic.png)
    - *Layout*: Phòng trưng bày agency với 3 bục nâng bậc thang (3-Tiered Pedestal Showroom). Phía trước giám đốc sáng tạo giới thiệu gói dịch vụ cho khách; trên 3 bục là 3 khối sản phẩm (Quick/Full/Scale) gắn huy chương vàng và khiên bảo mật; phía sau vách kính cách âm là đội ngũ kỹ sư vận hành máy chủ âm thầm.
  - **Bài 69**: `69-first-48-hours-after-launch-matter-more.md` -> [`69-first-48-hours-after-launch-matter-more_pic.png`](file:///Users/duyle/sickn33/launchstudio/2026-extra/extra-8-decision/69-first-48-hours-after-launch-matter-more_pic.png)
    - *Layout*: Phòng điều khiển trung tâm hình bán nguyệt (Circular Mission Control Command Bridge). Nữ founder và robot AI đứng tại bàn chỉ huy hình tròn với vòng đếm nhịp và các màn hình cong lơ lửng hiển thị telemetry sóng nhịp tim, ma trận test trình duyệt và các cảnh báo tự động chuyển hóa thành tích xanh.
  - **Bài 70**: `70-authentication-vs-authorization-prototype-confusion.md` -> [`70-authentication-vs-authorization-prototype-confusion_pic.png`](file:///Users/duyle/sickn33/launchstudio/2026-extra/extra-8-decision/70-authentication-vs-authorization-prototype-confusion_pic.png)
    - *Layout*: Hệ thống cổng an ninh 2 chặng (Two-Stage Checkpoint & Vault Lockboxes). Cổng vòm quét thẻ nhận diện (Authentication) bên trái; ở giữa là 3 hộp kính bảo mật pha lê với 3 chìa khóa màu riêng biệt đại diện phân quyền hàng (RLS); bên phải robot AI và chuyên gia an ninh canh giữ khiên ngọc và ổ khóa vàng.
  - **Bài 71**: `71-launchstudio-vs-managed-wordpress-plugin-stack.md` -> [`71-launchstudio-vs-managed-wordpress-plugin-stack_pic.png`](file:///Users/duyle/sickn33/launchstudio/2026-extra/extra-8-decision/71-launchstudio-vs-managed-wordpress-plugin-stack_pic.png)
    - *Layout*: Bệ đối chiếu cân xứng hai cực (Side-by-Side Dual-Platform Contrast). Bục bên trái là tháp mảnh ghép puzzle cồng kềnh, hộp plugin chắp vá và dây nhợ chằng chịt kèm biểu tượng ốc sên chậm chạp; ở giữa nữ founder và robot AI tự tin chỉ tay về bục bên phải — nơi động cơ SaaS nguyên khối thanh thoát phát sáng kèm tia chớp hiệu năng xanh mint.
  - **Bài 72**: `72-proptech-tenant-verification-case-study.md` -> [`72-proptech-tenant-verification-case-study_pic.png`](file:///Users/duyle/sickn33/launchstudio/2026-extra/extra-8-decision/72-proptech-tenant-verification-case-study_pic.png)
    - *Layout*: Mặt cắt kiến trúc tòa nhà căn hộ hiện đại (Architectural Residential Building Cross-Section). Khách thuê chạm điện thoại mở cửa kính bên trái; ở giữa đám mây bảo mật quét tài liệu chuyển hóa thành khiên xác thực xanh trong khi giấy tờ tan biến thành bụi sáng; bên phải ban quản lý và founder ăn mừng bên chìa khóa nhà vàng nổi.
  - **Bài 73**: `73-what-code-you-own-actually-means.md` -> [`73-what-code-you-own-actually-means_pic.png`](file:///Users/duyle/sickn33/launchstudio/2026-extra/extra-8-decision/73-what-code-you-own-actually-means_pic.png)
    - *Layout*: Rương kho báu kỹ thuật số mở nắp trên bệ lục giác (Open Repository Sovereign Vault Chest). Trong rương phát sáng các biểu tượng quyền sở hữu: quả cầu cây git, khối database, địa cầu cloud, chứng thư vàng có dấu niêm phong; robot AI và kiến trúc sư trao chìa khóa vàng cho founder đang mở laptop có khiên quyền root.
  - **Bài 74**: `74-founders-ship-weekly-outperform-plan-monthly.md` -> [`74-founders-ship-weekly-outperform-plan-monthly_pic.png`](file:///Users/duyle/sickn33/launchstudio/2026-extra/extra-8-decision/74-founders-ship-weekly-outperform-plan-monthly_pic.png)
    - *Layout*: Đường dốc phóng tên lửa bậc thang (Ascending Milestone Speed Track). Khối đá đồng hồ đóng băng với nút pause đình trệ ở góc trái dưới; dải năng lượng xanh ngọc bốc lên 4 bậc kính tăng tốc liên tục với các capsule tích xanh hàng tuần; trên đỉnh là tên lửa sản phẩm bay vút vào quỹ đạo với luồng lửa cyan rực rỡ.
  - **Bài 75**: `75-freelance-consultant-bolt-prototype-revenue-product-case-study.md` -> [`75-freelance-consultant-bolt-prototype-revenue-product-case-study_pic.png`](file:///Users/duyle/sickn33/launchstudio/2026-extra/extra-8-decision/75-freelance-consultant-bolt-prototype-revenue-product-case-study_pic.png)
    - *Layout*: Cầu nối chuyển đổi chiến lược sang vận hành thực tế (Executive Strategy-to-Operations Transformation Bridge). Bên trái chuyên gia tư vấn bên bàn kính phác thảo ý tưởng shift calendar; bên dưới gầm cầu kỹ sư và robot AI lắp ráp bánh răng thanh toán, trụ database và bộ phát email; bên phải nhà quản lý vận hành chạm màn hình kiosk chia ca làm việc mượt mà.
- **09:01**: Tiếp tục tạo ảnh minh họa cho **Bài 66** thuộc [`launchstudio/2026-extra/extra-8-decision/`](file:///Users/duyle/sickn33/launchstudio/2026-extra/extra-8-decision/) chuẩn **Phong cách & Thị giác Hình 47** (Modern flat-ish vector illustration / Dribbble corporate tech style) sau khi hạn ngạch hệ thống được làm mới:
  - **Bài 66**: `66-launchstudio-vs-developer-friend-free-help.md` -> [`66-launchstudio-vs-developer-friend-free-help_pic.png`](file:///Users/duyle/sickn33/launchstudio/2026-extra/extra-8-decision/66-launchstudio-vs-developer-friend-free-help_pic.png)
    - *Nội dung*: Góc bàn cà phê thân mật ấm áp bằng gỗ bên trái với hai tách cà phê, laptop hiển thị nhánh git dở dang và đồng hồ cát mềm biểu thị thời gian trôi qua; ở giữa là trạm triển khai hạ tầng kỹ thuật chuyên nghiệp magenta/cyan rực rỡ nơi robot AI thông minh (kính cyan) và kỹ sư cao cấp kết nối đường ống cáp vào hộp kính an ninh chứa ổ khóa vàng, khiên bảo mật xanh ngọc tích kiểm định và trụ máy chủ database đa tầng; bên phải nữ founder và người bạn lập trình viên vui vẻ cụng ly chúc mừng trước chiếc tablet hiển thị con tàu vũ trụ phóng thành công và tích xanh triển khai hoàn tất — phản ánh trọn vẹn thông điệp bảo toàn tình bạn và đưa ứng dụng lên production an toàn. 100% không chữ/số.

## 2026

### Tháng 09

#### Ngày 07


- **17:10**: Khởi tạo và hoàn thiện bảng kiểm kê nội dung toàn diện [`manifera/extra-content_inventory.md`](file:///Users/duyle/sickn33/manifera/extra-content_inventory.md) cho toàn bộ chuỗi **2026-Extra** của Manifera, tuân thủ 100% cấu trúc, phong cách và định dạng bảng 14 cột của [`launchstudio/extra_content_inventory.md`](file:///Users/duyle/sickn33/launchstudio/extra_content_inventory.md):
  - **Quy mô dữ liệu**: Xử lý toàn bộ **11 cụm nội dung (Extra 1 đến Extra 11)**, tổng cộng **1.100 bài viết** kèm **1.100 bài đăng Social Media** tương ứng (không sót bài nào).
  - **Cấu trúc 11 cụm**:
    1. *Extra 1*: Local & Regional Software Development (Netherlands) - 100 bài
    2. *Extra 2*: Architecture, Code Quality & Engineering Leadership - 100 bài
    3. *Extra 3*: Pricing Models, Cost Breakdown & Agency Evaluation - 100 bài
    4. *Extra 4*: Industry Solutions: FinTech, HealthTech & Compliance - 100 bài
    5. *Extra 5*: Vertical Platforms: Real-Time Systems, Logistics & Modern Apps - 100 bài
    6. *Extra 6*: Netherlands vs. Vietnam: Offshore & Hybrid Engineering Models - 100 bài
    7. *Extra 7*: Core Software Engineering & Technology Pillars - 100 bài
    8. *Extra 8*: Regional SEO: Dutch Municipalities & Technology Hubs - 100 bài
    9. *Extra 9*: Vendor Selection, Contracts & Due Diligence (Decision Stage) - 100 bài
    10. *Extra 10*: Vendor Lifecycle, Governance & Multi-Vendor Management (Decision Stage) - 100 bài
    11. *Extra 11*: Industry-Specific Vendor Selection & Regulatory Compliance (Decision Stage) - 100 bài
  - **Chuẩn định dạng 8 cột (tối ưu, đã loại bỏ toàn bộ 6 cột Dutch không áp dụng)**: `No.`, `Tiêu đề (Title)`, `Từ khóa (Keywords)`, `Giai đoạn`, `Bài viết`, `Tóm lược`, `Ước tính views/tháng`, `Bài Social Media`.
  - **Kiểm định chất lượng**: 100% dòng dữ liệu (1.100/1.100 hàng) có đầy đủ tiêu đề, từ khóa, giai đoạn mua hàng, mô tả tóm lược từ JSON-LD schema và liên kết tệp thực tế; 0 liên kết gãy; cấu trúc bảng 8 cột đồng nhất và chuẩn xác.
- **15:51**: Hoàn thành loạt hình ảnh minh họa tiếp theo (**Bài 61 đến Bài 65**, tổng cộng 5 ảnh) thuộc [`launchstudio/2026-extra/extra-8-decision/`](file:///Users/duyle/sickn33/launchstudio/2026-extra/extra-8-decision/) chuẩn **Phong cách & Thị giác Hình 47** (Modern flat-ish vector illustration / Dribbble corporate tech style):
  - **Bài 61**: `61-launchstudio-vs-vetted-expert-badge-freelance-platform.md` -> [`61-launchstudio-vs-vetted-expert-badge-freelance-platform_pic.png`](file:///Users/duyle/sickn33/launchstudio/2026-extra/extra-8-decision/61-launchstudio-vs-vetted-expert-badge-freelance-platform_pic.png)
    - *Nội dung*: Bục huy chương vàng 5 sao bề nổi của marketplace bên trái; ở giữa là trạm kiểm thử và audit mã nguồn kỹ thuật chuyên sâu (hộp kính chứa mô-đun kiến trúc code được quét tia xanh, khiên an ninh tích xanh và ổ khóa vàng chắc chắn do robot AI và kỹ sư phụ trách); bên phải founder cầm tablet hiển thị con dấu kiểm toán chứng nhận chuẩn. 100% không chữ/số.
  - **Bài 62**: `62-why-two-quotes-same-prototype-differ-by-10000.md` -> [`62-why-two-quotes-same-prototype-differ-by-10000_pic.png`](file:///Users/duyle/sickn33/launchstudio/2026-extra/extra-8-decision/62-why-two-quotes-same-prototype-differ-by-10000_pic.png)
    - *Nội dung*: Bệ báo giá ước chừng mơ hồ màu hổ phách với tài liệu quá khổ và dấu chấm hỏi bên trái; ở giữa là trạm hiệu chuẩn báo giá chính xác dựa trên audit thực tế (hộp kính chứa checklist hạng mục rõ ràng với các tích xanh, khiên bảo mật và ổ khóa vàng); bên phải founder đối chiếu 2 tablet với sự sáng tỏ tuyệt đối. 100% không chữ/số.
  - **Bài 63**: `63-lovable-app-needs-server-side-validation.md` -> [`63-lovable-app-needs-server-side-validation_pic.png`](file:///Users/duyle/sickn33/launchstudio/2026-extra/extra-8-decision/63-lovable-app-needs-server-side-validation_pic.png)
    - *Nội dung*: Cửa sổ form web client-side trôi nổi bên trái với các gói dữ liệu lọt qua viền; ở giữa là trạm cổng kiểm thực phía server vững chắc (hộp kính an ninh chứa phễu lọc kiểm tra dữ liệu, khiên an ninh server tích xanh và ổ khóa vàng bảo vệ database do robot AI và kỹ sư vận hành); bên phải founder theo dõi thanh đo tính toàn vẹn dữ liệu xanh. 100% không chữ/số.
  - **Bài 64**: `64-marketplace-founder-payment-splitting-case-study.md` -> [`64-marketplace-founder-payment-splitting-case-study_pic.png`](file:///Users/duyle/sickn33/launchstudio/2026-extra/extra-8-decision/64-marketplace-founder-payment-splitting-case-study_pic.png)
    - *Nội dung*: Luồng đơn hàng marketplace bên trái; ở giữa là trạm điều phối chia tiền 3 bên tự động (hộp kính giữ két ký quỹ escrow an toàn với ổ khóa vàng và khiên bảo mật, rẽ 2 nhánh kênh truyền năng lượng cyan và gold chia phí nền tảng và thanh toán cho thợ); bên phải founder theo dõi sơ đồ giao dịch tam giác tích xanh. 100% không chữ/số.
  - **Bài 65**: `65-real-cost-running-prototype-vercel-free-tier.md` -> [`65-real-cost-running-prototype-vercel-free-tier_pic.png`](file:///Users/duyle/sickn33/launchstudio/2026-extra/extra-8-decision/65-real-cost-running-prototype-vercel-free-tier_pic.png)
    - *Nội dung*: Đám mây mini mỏng manh bên trái bị đe dọa bởi nón cảnh báo và đồng hồ cát hết hạn (giới hạn free tier); ở giữa là cụm máy chủ cloud production đa vùng mạnh mẽ với hộp kính chứa mạng lưới node phân tán, khiên uptime serverless xanh ngọc và luồng truyền tải dữ liệu vô tận; bên phải founder theo dõi băng thông xanh mượt mà không bị bóp nghẽn. 100% không chữ/số.
  - **Xử lý tỷ lệ & Lưu tệp**: Cả 5 ảnh đều có bố cục thu gọn trung tâm (Tight Center Composition), tự động cắt crop chuẩn dải giữa tỷ lệ 16:9 (`1024x576`), tối ưu nén PNG và lưu trực tiếp vào thư mục bài viết và artifacts.
  - **Ghi chú hạn ngạch tạo ảnh**: Công cụ tạo ảnh bản quyền hệ thống đạt ngưỡng giới hạn hạn ngạch tạm thời (Gemini 3.1 Flash Image Quota 429) khi khởi tạo Bài 66 (thông báo reset sau khoảng 4 giờ 39 phút, dự kiến lúc 20:31). Tuân thủ nghiêm ngặt quy tắc Workspace (không sử dụng pollinations.ai), tạm dừng tại Bài 65 và báo cáo người dùng.
- **Viết bổ sung 100 bài Social Media tiếng Anh còn thiếu cho cụm** [`launchstudio/2026-extra/extra-10-decision/`](file:///Users/duyle/sickn33/launchstudio/2026-extra/extra-10-decision/): rà soát phát hiện cụm Extra 10 có đủ 100 bài viết EN, 100 bài Dutch và 100 bài social Dutch, nhưng thiếu toàn bộ 100 bài social **tiếng Anh gốc** — khoảng trống bất thường so với cụm Extra 9 (nơi social EN được viết trước rồi mới dịch Dutch).
  - **Phân công**: Triển khai 10 agent song song, mỗi agent đảm nhiệm 10 bài (01–10, 11–20, ..., 91–100), đọc trực tiếp nội dung từng bài viết gốc (mục "Real example" và FAQ) để lấy chi tiết thật (tên nhân vật, công ty, số liệu €, mốc thời gian) — không dùng nội dung chung chung.
  - **Chuẩn định dạng**: Theo đúng khuôn bài social của cụm Extra 9 — hook mở bài từ tình huống thật, 4 gạch đầu dòng ❌ (sai lầm/hiểu nhầm) và 4 gạch đầu dòng ✅ (quyết định đúng), câu thương hiệu LaunchStudio/Manifera, câu kết quả từ case study, CTA kèm placeholder `[Link to article]`, và dòng hashtag kết thúc bằng `#LaunchStudio #Manifera`.
  - **Kiểm định**: Xác minh đủ 100/100 tệp `-social.md` khớp tên với 100 bài viết gốc, không thiếu bài nào.
  - **Cập nhật kiểm kê**: Chạy script thay thế 100 dòng `*(chưa tạo)*` ở cột "Bài Social Media" (EN) trong mục Extra 10 của [`launchstudio/extra_content_inventory.md`](file:///Users/duyle/sickn33/launchstudio/extra_content_inventory.md) bằng link thật tới từng tệp social mới, đối chiếu tự động theo slug trong cột "Bài viết" để đảm bảo khớp chính xác. Tệp kiểm kê nay không còn dòng nào ghi `*(chưa tạo)*` trong cụm Extra 10.
- **15:44**: Hoàn thành loạt hình ảnh minh họa tiếp theo (**Bài 55 đến Bài 60**, tổng cộng 6 ảnh) thuộc [`launchstudio/2026-extra/extra-8-decision/`](file:///Users/duyle/sickn33/launchstudio/2026-extra/extra-8-decision/) chuẩn **Phong cách & Thị giác Hình 47** (Modern flat-ish vector illustration / Dribbble corporate tech style):
  - **Bài 55**: `55-stripe-integration-your-ai-tool-didnt-build.md` -> [`55-stripe-integration-your-ai-tool-didnt-build_pic.png`](file:///Users/duyle/sickn33/launchstudio/2026-extra/extra-8-decision/55-stripe-integration-your-ai-tool-didnt-build_pic.png)
    - *Nội dung*: Đối chiếu giữa nút checkout cơ bản trôi nổi bên trái và hạ tầng thanh toán backend hoàn chỉnh ở trung tâm với bảng điều khiển magenta/indigo, robot AI visor cyan và kỹ sư senior cấu hình hộp kính an ninh chứa ổ khóa vàng, khiên xanh kiểm thực, vòng tuần hoàn chu kỳ subscription và các node webhook; bên phải là founder với tablet trạng thái xanh. 100% không chữ/số.
  - **Bài 56**: `56-fintech-mvp-passes-psd2-compliance-case-study.md` -> [`56-fintech-mvp-passes-psd2-compliance-case-study_pic.png`](file:///Users/duyle/sickn33/launchstudio/2026-extra/extra-8-decision/56-fintech-mvp-passes-psd2-compliance-case-study_pic.png)
    - *Nội dung*: Nền tảng chia hóa đơn nhóm freelancer fintech bên trái với các thẻ thanh toán nhiều tầng; ở giữa là trạm kiểm định tuân thủ PSD2 châu Âu nơi robot AI và kỹ sư kiểm tra hộp kính chứa con dấu chứng nhận vàng ruy băng xanh, khiên ngân hàng tích hợp ổ khóa và tích xanh SCA/3D Secure; bên phải là nữ founder fintech Rotterdam nhận tablet thông báo phê duyệt thành công. 100% không chữ/số.
  - **Bài 57**: `57-what-founders-get-wrong-about-scalable-architecture.md` -> [`57-what-founders-get-wrong-about-scalable-architecture_pic.png`](file:///Users/duyle/sickn33/launchstudio/2026-extra/extra-8-decision/57-what-founders-get-wrong-about-scalable-architecture_pic.png)
    - *Nội dung*: Đối chiếu kiến trúc quá tải phức tạp (spaghetti microservices rối rắm màu hổ phách bên trái) và kiến trúc máy chủ module tinh gọn, chuẩn vận hành thực tế ở giữa (trụ máy chủ magenta/cyan, hộp kính bảo vệ trụ CSDL đánh chỉ mục, khiên an ninh tích xanh và vòng đệm connection pool mượt mà); bên phải founder theo dõi đồ thị tăng trưởng xanh ổn định. 100% không chữ/số.
  - **Bài 58**: `58-launchstudio-vs-dev-shop-rebuild-everything.md` -> [`58-launchstudio-vs-dev-shop-rebuild-everything_pic.png`](file:///Users/duyle/sickn33/launchstudio/2026-extra/extra-8-decision/58-launchstudio-vs-dev-shop-rebuild-everything_pic.png)
    - *Nội dung*: Bên trái là nhà thầu dev shop cầm búa đập phá code thành đống vụn gạch vỡ; ở giữa là bệ kiến trúc 2 tầng nơi tầng trên giữ nguyên màn hình giao diện ứng dụng di động rực rỡ không tì vết của founder, tầng dưới được robot AI và kỹ sư lắp đặt các trụ móng vững chắc, khiên an ninh ngọc lục bảo và ổ khóa vàng; bên phải founder an tâm cầm checklist tích xanh trọn vẹn. 100% không chữ/số.
  - **Bài 59**: `59-support-plan-nobody-reads-until-something-breaks.md` -> [`59-support-plan-nobody-reads-until-something-breaks_pic.png`](file:///Users/duyle/sickn33/launchstudio/2026-extra/extra-8-decision/59-support-plan-nobody-reads-until-something-breaks_pic.png)
    - *Nội dung*: Bên trái là founder ngủ ngon lành trên ghế bành bên đồng hồ 2 giờ sáng; ở giữa là trạm giám sát hạ tầng tự động 24/7 nơi robot AI và kỹ sư canh giữ hộp kính telemetry nhịp tim uptime xanh ngọc, trụ sao lưu dữ liệu tự động nhiều tầng và ổ khóa SSL; bên phải là màn hình cong hiển thị toàn bộ chỉ số vận hành ổn định. 100% không chữ/số.
  - **Bài 60**: `60-freelance-designer-delivers-full-product-without-backend-case-study.md` -> [`60-freelance-designer-delivers-full-product-without-backend-case-study_pic.png`](file:///Users/duyle/sickn33/launchstudio/2026-extra/extra-8-decision/60-freelance-designer-delivers-full-product-without-backend-case-study_pic.png)
    - *Nội dung*: Bên trái là nữ freelancer UX designer thanh lịch phác thảo mood board và layout ứng dụng trên tablet; ở giữa là bệ máy chủ white-label backend magenta/cyan nơi robot AI và kỹ sư cao cấp âm thầm cấp quyền truy cập phân vai (RLS), lưu trữ dữ liệu và xử lý thanh toán mốc dự án gắn huy chương vàng; bên phải khách hàng doanh nghiệp hài lòng mở portal live nhận huy chương 5 sao chất lượng. 100% không chữ/số.
- **15:36**: Hoàn thiện hình minh họa chuyên sâu cho **Bài 54** thuộc [`launchstudio/2026-extra/extra-8-decision/`](file:///Users/duyle/sickn33/launchstudio/2026-extra/extra-8-decision/) chuẩn **Phong cách & Thị giác Hình 47** (Modern flat-ish vector illustration / Dribbble corporate tech style):
  - **Bài 54**: `54-launchstudio-vs-hiring-fullstack-bootcamp-graduate.md` -> [`54-launchstudio-vs-hiring-fullstack-bootcamp-graduate_pic.png`](file:///Users/duyle/sickn33/launchstudio/2026-extra/extra-8-decision/54-launchstudio-vs-hiring-fullstack-bootcamp-graduate_pic.png)
    - *Nội dung hình ảnh*: Phong cách vector isometric phẳng hiện đại (Dribbble corporate tech style) trên nền studio trắng sáng có đổ bóng nhẹ: trên trục ngang dải giữa, bên trái là lập trình viên junior trang phục xanh cobalt ngồi tại bàn isometric thiết kế bảng wireframe UI giao diện ứng dụng với các khối layout modular sắc màu; ở trung tâm, robot AI trợ thủ vỏ trắng visor cyan và nữ kỹ sư senior trang phục tím/magenta lắp đặt tấm khiên an ninh ngọc lục bảo tích xanh và ổ khóa vàng trong hộp kính bảo mật đặt trên bệ máy chủ magenta/indigo, nối đường truyền năng lượng cyan tới khối thẻ thanh toán vàng gắn huy hiệu xác thực (tượng trưng cho Supabase RLS và webhook Mollie); bên phải là nữ founder thanh lịch theo dõi trạng thái xanh trên tablet. Phối màu gradient rực rỡ (Magenta, Tím, Cyan, Cobalt, Mint, Vàng Amber). 100% không chữ/số.
  - **Bố cục & Cắt crop**: Bố cục thu gọn trung tâm (Tight Center Composition) với khoảng thở rộng rãi trên/dưới, tự động cắt crop chuẩn dải giữa tỷ lệ 16:9 (`1024x576`), tối ưu nén PNG và lưu trực tiếp vào thư mục bài viết và artifacts.
- **15:16**: Hoàn tất dịch toàn bộ 100 bài viết (`-dutch.md`) và 100 bài mạng xã hội (`-social-dutch.md`) của cụm [`launchstudio/2026-extra/extra-10-decision/`](file:///Users/mac/Library/Mobile%20Documents/com~apple~CloudDocs/sickn33/launchstudio/2026-extra/extra-10-decision/) sang tiếng Hà Lan (Dutch):
  - **Nội dung hoàn tất**: Toàn bộ từ Bài 01 đến Bài 100 của cụm Extra 10 đã có đầy đủ tệp bài viết tiếng Hà Lan và bài social media tiếng Hà Lan.
  - **Kiểm kê**: Cập nhật toàn diện 100 dòng của cụm Extra 10 trong [`launchstudio/extra_content_inventory.md`](file:///Users/mac/Library/Mobile%20Documents/com~apple~CloudDocs/sickn33/launchstudio/extra_content_inventory.md). Tệp kiểm kê hiện không còn bất kỳ trường nào ghi `*(chưa dịch)*`.
- **12:35**: Hoàn tất dịch toàn bộ 100 bài viết (`-dutch.md`) và 100 bài mạng xã hội (`-social-dutch.md`) của cụm [`launchstudio/2026-extra/extra-9-decision/`](file:///Users/mac/Library/Mobile%20Documents/com~apple~CloudDocs/sickn33/launchstudio/2026-extra/extra-9-decision/) sang tiếng Hà Lan (Dutch) chuẩn văn phong doanh nhân bản địa Hà Lan/Bỉ (Nederlands Zakelijk), tuân thủ nghiêm ngặt quy trình dịch trực tiếp từng bài không dùng script batch tự động:
  - **Cấu trúc bài viết**: Dịch chuẩn hóa tiêu đề, từ khóa, mô tả meta, nội dung chuyên sâu 6–7 phần, case study thực tế (bản địa hóa đơn vị EUR, các chuẩn GDPR/AVG, iDEAL/Mollie/Stripe), 5 câu hỏi FAQ và schema JSON-LD (`Article` & `FAQPage`).
  - **Bài đăng Social Media**: Mỗi bài có 1 bài đăng LinkedIn/X tiếng Hà Lan tương ứng cấu trúc hook, bullet points giá trị và CTA dẫn link.
  - **Kiểm kê**: Cập nhật toàn bộ bảng kiểm kê [`launchstudio/extra_content_inventory.md`](file:///Users/mac/Library/Mobile%20Documents/com~apple~CloudDocs/sickn33/launchstudio/extra_content_inventory.md) cho 100 dòng Extra 9.
- **11:05**: Cập nhật tệp kiểm kê [`launchstudio/extra_content_inventory.md`](file:///Users/mac/Library/Mobile%20Documents/com~apple~CloudDocs/sickn33/launchstudio/extra_content_inventory.md) — bổ sung cụm **Extra 10: Product Decisions After the Prototype (2026)** với đầy đủ 100 dòng:
  - **Nguồn dữ liệu**: Tiêu đề, từ khóa và giai đoạn mua hàng trích tự động từ frontmatter của từng bài; phần Tóm lược lấy từ trường `description` trong schema JSON-LD Article, đảm bảo khớp tuyệt đối với nội dung bài viết.
  - **Chuẩn cột**: Giữ nguyên cấu trúc 14 cột của bảng Extra 9 (Tiêu đề, Từ khóa, Giai đoạn, Đường dẫn bài viết, Tóm lược song ngữ, Ước tính views/tháng, Bài Social Media), đánh dấu `*(chưa dịch)*` cho các trường tiếng Hà Lan và `*(chưa tạo)*` cho cột bài đăng mạng xã hội chưa sản xuất.
  - **Quy mô tổng**: Tệp kiểm kê hiện đạt **760 dòng bài viết** trên 10 cụm nội dung.
- **10:42**: Hoàn tất toàn bộ 100 bài viết tiếng Anh của cụm [`launchstudio/2026-extra/extra-10-decision/`](file:///Users/mac/Library/Mobile%20Documents/com~apple~CloudDocs/sickn33/launchstudio/2026-extra/extra-10-decision/) — viết mới **52 bài** (Bài 30 còn thiếu + Bài 50 đến Bài 100), tổng ~103.000 từ, nâng cụm từ 48/100 lên **100/100 bài**:
  - **Bài 30** (`30-cant-i-just-keep-prompting-until-its-fixed.md`): lấp chỗ trống trong nhóm "phản biện của founder" (Bài 21–30) — phân định loại lỗi prompting giải quyết được và loại lỗi càng prompt càng đắt.
  - **Bài 50** (`50-reading-your-first-month-of-data-without-fooling-yourself.md`): khép nhóm đo lường (Bài 41–50) — đọc dữ liệu tháng đầu ở quy mô mẫu nhỏ mà không tự đánh lừa.
  - **Nhóm Bài 51–60 (Onboarding, dùng thử & giữ chân)**: màn hình tài khoản trống, thời điểm hết hạn dùng thử, giới hạn gói, chuỗi email chào mừng, luồng hủy đăng ký, tín hiệu churn sớm, cài đặt thông báo, tài khoản nhóm & lời mời, chương trình giới thiệu và lạm dụng, thu hồi khách đã rời.
  - **Nhóm Bài 61–70 (Vòng đời dữ liệu & vận hành admin)**: nhập liệu CSV không mất dữ liệu, xuất dữ liệu & GDPR portability, bảng quản trị tối thiểu, sao lưu chưa từng phục hồi, đổi cấu trúc CSDL khi đã có khách hàng, bản ghi trùng lặp, thao tác hàng loạt & undo, nhật ký kiểm toán, múi giờ & ngày tháng, lưu trữ so với xóa.
  - **Nhóm Bài 71–80 (Tích hợp & thế giới bên ngoài)**: webhook gửi đi, cấp API key cho khách, chống spam/bot trên endpoint công khai, OAuth kết nối công cụ của khách, đồng bộ hai chiều & xung đột, kênh thông báo Slack/Teams/email, Zapier & Make, nhúng widget/iframe, tiền tệ & định dạng châu Âu, truyền thông khi sự cố.
  - **Nhóm Bài 81–90 (Vận hành sau khi ra mắt)**: giám sát & cảnh báo đáng thức giấc, triển khai an toàn & rollback, môi trường staging, feature flag, cập nhật dependency, secret & chứng chỉ hết hạn, hóa đơn cloud tăng gấp đôi, hiệu năng khi khách hàng lớn xuất hiện, tung thay đổi lớn, hỗ trợ khi chỉ có một người.
  - **Nhóm Bài 91–100 (Tính năng AI trong sản phẩm)**: chi phí AI trên mỗi người dùng, prompt injection, xử lý khi mô hình trả kết quả sai, provenance của nội dung sinh ra, chọn mô hình & vòng đời deprecation, streaming/timeout, dữ liệu khách gửi ra nhà cung cấp mô hình, nghĩa vụ minh bạch theo EU AI Act, đánh giá chất lượng AI không cần đội data, và **Bài 100** — checklist quyết định tổng hợp trước khi ra mắt.
  - **Chuẩn định dạng**: mỗi bài giữ nguyên cấu trúc chuẩn của cụm — frontmatter (Title/Keywords/Buyer Stage/Target Persona), JSON-LD Article, 6–7 mục H2 chuyên sâu, đoạn CTA LaunchStudio/Manifera, mục "Real example" kèm case study có tên founder, số liệu kết quả, trích dẫn và Cost & Timeline, 5 câu hỏi FAQ kèm JSON-LD FAQPage.
  - **Kiểm định chất lượng**: rà soát tự động 100/100 tệp — đầy đủ frontmatter, JSON-LD Article & FAQPage, mục Real example, mục FAQ và liên kết CTA; độ dài trung bình ~2.000 từ/bài, không trùng lặp chủ đề với các cụm extra-8 và extra-9.
- **09:27**: Hoàn thành loạt ảnh minh họa chuyên sâu cho các bài viết tiếp theo (**Bài 42 đến Bài 53**, tổng cộng 12 ảnh) thuộc `launchstudio/2026-extra/extra-8-decision/`:
  - **Bài 42**: `42-launchstudio-vs-learning-to-code-yourself.md` -> [`42-launchstudio-vs-learning-to-code-yourself_pic.png`](file:///Users/mac/Library/Mobile%20Documents/com~apple~CloudDocs/sickn33/launchstudio/2026-extra/extra-8-decision/42-launchstudio-vs-learning-to-code-yourself_pic.png)
    - *Nội dung hình ảnh*: Phối cảnh đối chiếu hai ngả đường: bên trái là cầu thang xoắn ốc chất đầy chồng sách lập trình đồ sộ và dây dợ rối bời dưới đồng hồ cát tượng trưng cho con đường tự học cô độc; bên phải là đường băng cao tốc cyan và ngọc lục bảo thênh thang với các vòm mốc phát sáng và khiên bảo mật, dẫn thẳng tới bệ phóng tên lửa vàng; founder và robot AI trắng tự tin rảo bước trên đường băng ra mắt. 100% không chữ/số.
  - **Bài 43**: `43-prototype-survives-viral-traffic-spike-case-study.md` -> [`43-prototype-survives-viral-traffic-spike-case-study_pic.png`](file:///Users/mac/Library/Mobile%20Documents/com~apple~CloudDocs/sickn33/launchstudio/2026-extra/extra-8-decision/43-prototype-survives-viral-traffic-spike-case-study_pic.png)
    - *Nội dung hình ảnh*: Phối cảnh vận hành góc rộng: ở trung tâm là kiến trúc đám mây backend đàn hồi hấp thụ luồng truy cập bùng nổ qua bộ đệm connection pool phát sáng và đường ống bộ nhớ đệm ngọc lục bảo bọc khiên bảo mật xanh; founder và robot AI kỹ sư điềm tĩnh điều phối luồng dữ liệu live từ bàn điều khiển hiện đại. 100% không chữ/số.
  - **Bài 44**: `44-why-almost-done-prototypes-riskiest.md` -> [`44-why-almost-done-prototypes-riskiest_pic.png`](file:///Users/mac/Library/Mobile%20Documents/com~apple~CloudDocs/sickn33/launchstudio/2026-extra/extra-8-decision/44-why-almost-done-prototypes-riskiest_pic.png)
    - *Nội dung hình ảnh*: Phối cảnh mặt cắt kiến trúc 2 tầng (cross-section cutaway): tầng trên mặt đất là giao diện ứng dụng sáng bóng, hoàn thiện mượt mà trên máy tính bảng của founder; tầng ngầm kỹ thuật bên dưới là hạ tầng backend quan trọng nơi kỹ sư cao cấp và robot AI trợ thủ gia cố các trụ khóa bảo mật, vách ngăn CSDL đa người thuê và khiên ngọc lục bảo bảo vệ đường ống móng. 100% không chữ/số.
  - **Bài 45**: `45-real-meaning-we-dont-touch-your-frontend.md` -> [`45-real-meaning-we-dont-touch-your-frontend_pic.png`](file:///Users/mac/Library/Mobile%20Documents/com~apple~CloudDocs/sickn33/launchstudio/2026-extra/extra-8-decision/45-real-meaning-we-dont-touch-your-frontend_pic.png)
    - *Nội dung hình ảnh*: Phối cảnh bàn làm việc 2 tầng đẳng cự (dual-layer isometric): trên mặt sàn kính pha lê lơ lửng, nhà thiết kế agency tự hào tinh chỉnh màn hình ứng dụng di động nguyên bản không tì vết; bên dưới sàn kính trong suốt, kỹ sư phần mềm và robot AI trắng âm thầm gia cố các trụ database, rương chìa khóa mã hóa và khiên webhook xanh mà không làm xê dịch một pixel nào phía trên. 100% không chữ/số.
  - **Bài 46**: `46-healthtech-founder-paper-trail-trust-case-study.md` -> [`46-healthtech-founder-paper-trail-trust-case-study_pic.png`](file:///Users/mac/Library/Mobile%20Documents/com~apple~CloudDocs/sickn33/launchstudio/2026-extra/extra-8-decision/46-healthtech-founder-paper-trail-trust-case-study_pic.png)
    - *Nội dung hình ảnh*: Phối cảnh thẩm định phòng họp ban điều hành: qua bàn kính hội nghị, nữ founder healthtech trao hồ sơ kiểm toán chứng nhận bảo mật có dấu triện vàng và ruy băng xanh ngọc cho chuyên viên tuân thủ y tế; phía trên lơ lửng các khiên an ninh chữ thập y tế tích xanh; robot AI trợ thủ kết nối luồng telemetry giám sát CSDL bệnh nhân mã hóa. 100% không chữ/số.
  - **Bài 47**: `47-launchstudio-vs-outsourcing-lowest-bidder-overseas.md` -> [`47-launchstudio-vs-outsourcing-lowest-bidder-overseas_pic.png`](file:///Users/mac/Library/Mobile%20Documents/com~apple~CloudDocs/sickn33/launchstudio/2026-extra/extra-8-decision/47-launchstudio-vs-outsourcing-lowest-bidder-overseas_pic.png)
    - *Nội dung hình ảnh*: Phối cảnh mạng lưới kỹ thuật toàn cầu: chùm tia truyền dữ liệu cyan kết nối văn phòng dự án với trung tâm kỹ thuật chuyên trách; trên bàn làm việc là hộp bản vẽ giá cố định gắn khóa vàng và khiên an ninh; founder và robot AI rà soát checklist chất lượng với các ô tích xanh; ở góc tối phía xa là búa đấu giá rẻ và các mảnh ghép vỡ lụi tàn vào bóng râm. 100% không chữ/số.
  - **Bài 48**: `48-what-founder-should-prepare-before-first-call.md` -> [`48-what-founder-should-prepare-before-first-call_pic.png`](file:///Users/mac/Library/Mobile%20Documents/com~apple~CloudDocs/sickn33/launchstudio/2026-extra/extra-8-decision/48-what-founder-should-prepare-before-first-call_pic.png)
    - *Nội dung hình ảnh*: Phối cảnh bàn làm việc góc chéo: trên bàn gỗ gọn gàng, cuốn sổ mở ra 5 biểu tượng phát sáng trực quan chuẩn bị (node đám mây, trụ database, thẻ thanh toán có khóa, vòng đo người dùng, lịch mốc thời gian gắn ghim vàng); trên màn hình là cuộc gọi video với kiến trúc sư trưởng và robot AI thân thiện chuẩn bị công cụ đo đạc chính xác. 100% không chữ/số.
  - **Bài 49**: `49-investor-due-diligence-threat-to-formality-case-study.md` -> [`49-investor-due-diligence-threat-to-formality-case-study_pic.png`](file:///Users/mac/Library/Mobile%20Documents/com~apple~CloudDocs/sickn33/launchstudio/2026-extra/extra-8-decision/49-investor-due-diligence-threat-to-formality-case-study_pic.png)
    - *Nội dung hình ảnh*: Phối cảnh phòng dữ liệu thẩm định đầu tư góc nhìn từ trên cao: chùm tia quét quang học ngọc lục bảo soi kiểm tra kiến trúc máy chủ module và két sắt lưu trữ credential; trên bàn là bản thỏa thuận đầu tư term sheet gắn ruy băng vàng; founder và nhà đầu tư mỉm cười bắt tay bên cạnh robot AI và tháp tín hiệu sáng rực các tích xanh xác thực. 100% không chữ/số.
  - **Bài 50**: `50-final-word-good-enough-demo-vs-good-enough-sell.md` -> [`50-final-word-good-enough-demo-vs-good-enough-sell_pic.png`](file:///Users/mac/Library/Mobile%20Documents/com~apple~CloudDocs/sickn33/launchstudio/2026-extra/extra-8-decision/50-final-word-good-enough-demo-vs-good-enough-sell_pic.png)
    - *Nội dung hình ảnh*: Phối cảnh cổng vòm chuyển giao cột mốc: cổng vòm phát sáng rực rỡ phân định hai giai đoạn; bên trái là bục thuyết trình demo ấm cúng dưới ánh đèn vàng; bên phải là thị trường thương mại vận hành thực tế rộng lớn với mái vòm an ninh ngọc lục bảo, trụ thanh toán vàng và tháp quan sát telemetry; founder và robot AI trắng tự tin bước qua cổng mang theo khiên bảo mật xanh vững chãi. 100% không chữ/số.
  - **Bài 51**: `51-two-founder-team-splits-responsibilities-case-study.md` -> [`51-two-founder-team-splits-responsibilities-case-study_pic.png`](file:///Users/mac/Library/Mobile%20Documents/com~apple~CloudDocs/sickn33/launchstudio/2026-extra/extra-8-decision/51-two-founder-team-splits-responsibilities-case-study_pic.png)
    - *Nội dung hình ảnh*: Phối cảnh studio 3 khu vực (triptych): khu vực bên trái, nữ founder kinh doanh tự tin thuyết trình biểu đồ tăng trưởng khách hàng trên bảng kính; khu vực bên phải, nam founder sản phẩm vui vẻ phác thảo wireframe giao diện trên tablet; ở khu vực trung tâm kết nối, kỹ sư cao cấp và robot AI trợ thủ gia cố trụ database giao dịch với khóa ngọc lục bảo và vòng đồng bộ cyan. 100% không chữ/số.
  - **Bài 52**: `52-launchstudio-vs-part-time-cto-paid-in-equity.md` -> [`52-launchstudio-vs-part-time-cto-paid-in-equity_pic.png`](file:///Users/mac/Library/Mobile%20Documents/com~apple~CloudDocs/sickn33/launchstudio/2026-extra/extra-8-decision/52-launchstudio-vs-part-time-cto-paid-in-equity_pic.png)
    - *Nội dung hình ảnh*: Phối cảnh cân đối tài chính: bàn cân chính xác so sánh hai lựa chọn: một bên là biểu đồ tròn cổ phần vàng bị cắt mất miếng lớn đè nặng bởi đồng hồ thời gian; bên kia là khối sprint giá cố định gọn gàng gắn đồng tiền vàng chạm nổi vương miện hoàng gia và khiên an ninh xanh; phía trước nữ founder giữ trọn hồ sơ cổ phần bên cạnh robot AI làm việc mượt mà. 100% không chữ/số.
  - **Bài 53**: `53-why-prototype-database-schema-breaks-at-1000-users.md` -> [`53-why-prototype-database-schema-breaks-at-1000-users_pic.png`](file:///Users/mac/Library/Mobile%20Documents/com~apple~CloudDocs/sickn33/launchstudio/2026-extra/extra-8-decision/53-why-prototype-database-schema-breaks-at-1000-users_pic.png)
    - *Nội dung hình ảnh*: Phối cảnh hạ tầng vĩ mô động cơ cơ sở dữ liệu: khối trụ database đa tầng với tầng dưới chứa dây dợ truy vấn rối rắm và biển cảnh báo đang được tháo dỡ; tầng trên được kỹ sư phần mềm cao cấp và robot AI lắp ráp các thanh ray chỉ mục (indexes) từ tính và đường ống truy vấn tốc độ cao sáng màu ngọc lục bảo; các luồng dữ liệu cyan và mint lưu thông trơn tru. 100% không chữ/số.
  - **Xử lý tỷ lệ & Lưu tệp**: Tất cả 12 ảnh đều được cắt crop chuẩn 16:9 (`1024x576`), tối ưu hóa nén PNG và lưu đồng thời vào thư mục bài viết và thư mục artifacts.
  - **Ghi chú hạn ngạch tạo ảnh**: Công cụ tạo ảnh bản quyền hệ thống đạt ngưỡng giới hạn hạn ngạch tạm thời (Gemini 3.1 Flash Image Quota 429) khi khởi tạo Bài 54 (thông báo reset sau khoảng 4 giờ 27 phút, dự kiến lúc 13:55). Tuân thủ nghiêm ngặt quy tắc Workspace (không sử dụng pollinations.ai), tạm dừng tại Bài 53 và báo cáo người dùng.

#### Ngày 05


- **13:16**: Tiếp tục tiến trình tạo loạt ảnh minh họa cho các bài viết tiếp theo (Bài 40 và Bài 41) thuộc `launchstudio/2026-extra/extra-8-decision/`:
  - **Bài 40**: `40-agency-white-label-client-never-knows-case-study.md` -> [`40-agency-white-label-client-never-knows-case-study_pic.png`](file:///Users/mac/Library/Mobile%20Documents/com~apple~CloudDocs/sickn33/launchstudio/2026-extra/extra-8-decision/40-agency-white-label-client-never-knows-case-study_pic.png)
    - *Nội dung hình ảnh*: Phối cảnh kiến trúc văn phòng sáng tạo: tiền cảnh bên trái là giám đốc agency trao chiếc máy tính bảng hiển thị ứng dụng live mượt mà gắn khiên tích xanh cho khách hàng doanh nghiệp vui mừng; hậu cảnh phía sau vách kính mờ là kỹ sư phần mềm cao cấp và robot AI trợ thủ visor cyan âm thầm kiểm tra, gia cố cụm máy chủ và trụ database mã hóa bọc khiên ổ khóa xanh ngọc lục bảo, thể hiện sự bàn giao kỹ thuật white-label bảo mật tuyệt đối. 100% không chữ/số.
  - **Bài 41**: `41-three-questions-ask-any-developer-before-hire.md` -> [`41-three-questions-ask-any-developer-before-hire_pic.png`](file:///Users/mac/Library/Mobile%20Documents/com~apple~CloudDocs/sickn33/launchstudio/2026-extra/extra-8-decision/41-three-questions-ask-any-developer-before-hire_pic.png)
    - *Nội dung hình ảnh*: Phối cảnh phỏng vấn kỹ thuật qua vai (over-the-shoulder): từ sau vai của founder nhìn qua bàn gỗ sang ứng viên lập trình viên; ở khoảng không giữa hai người lơ lửng 3 quả cầu chẩn đoán hologram phát sáng tượng trưng cho 3 câu hỏi cốt lõi (quả cầu 1 chứa khiên ổ khóa xanh kiểm thử bảo mật & RLS, quả cầu 2 chứa cặp node máy chủ cloud đồng bộ môi trường phát triển & sản xuất, quả cầu 3 chứa cuộn tài liệu blueprint kiến trúc mở kèm huân chương ruy băng vàng bàn giao); bên cạnh founder là robot AI đồng hành chăm chú ghi nhận. 100% không chữ/số.
  - **Xử lý tỷ lệ & Lưu tệp**: Cắt crop chuẩn tỷ lệ 16:9 (`1024x576`), tối ưu nén PNG và lưu đồng thời vào thư mục bài viết và thư mục artifacts.
  - **Ghi chú hạn ngạch tạo ảnh**: Công cụ tạo ảnh bản quyền hệ thống đạt ngưỡng giới hạn hạn ngạch (Gemini 3.1 Flash Image Quota 429) khi tiến hành tạo Bài 42. Tuân thủ nghiêm ngặt quy tắc Workspace (không sử dụng pollinations), ghi nhận trạng thái và xin ý kiến định hướng từ người dùng (chờ hết hạn ngạch hoặc cung cấp API key thay thế).

#### Ngày 04


- **11:15**: Hoàn thành cập nhật toàn diện và chuẩn hóa tệp kiểm kê nội dung [`extra_content_inventory.md`](file:///Users/mac/Library/Mobile%20Documents/com~apple~CloudDocs/sickn33/launchstudio/extra_content_inventory.md):
  - **Cập nhật Extra 8 (Decision-Stage Content)**:
    - Điền đầy đủ dữ liệu tiếng Hà Lan (Tiêu đề, Từ khóa, Đường dẫn bài viết, Tóm lược trích xuất từ schema JSON-LD, Đường dẫn bài viết mạng xã hội) cho các bài từ 21 đến 50, loại bỏ hoàn toàn các trường tạm `*(chưa dịch)*`.
    - Bổ sung 50 bài viết mới (từ Bài 51 đến Bài 100) vào bảng Extra 8 với đầy đủ thông tin song ngữ Anh - Hà Lan, liên kết markdown, tóm tắt và ước tính lượt xem hàng tháng, hoàn thiện 100/100 bài cho Extra 8.
  - **Bổ sung cụm Extra 6 (Advanced Topics & Edge Cases)**: Thêm 40 bài viết (Bài 61 đến 100) song ngữ hoàn chỉnh, đưa tổng số bài viết của cụm Extra 6 lên tròn 100 bài.
  - **Khởi tạo và bổ sung cụm Extra 7 (Longtail SEO & AI Coding Queries)**: Thêm mới toàn bộ cụm Extra 7 gồm 60 bài viết chuẩn SEO và AEO song ngữ Anh - Hà Lan (Bài 01 đến 60).
  - **Khởi tạo và bổ sung cụm Extra 9 (Decision & Budget Realities - 2026)**: Thêm mới toàn bộ cụm Extra 9 gồm 44 bài viết mới tạo hôm nay (Bài 01 đến Bài 48), chuẩn bị sẵn cấu trúc hàng chờ dịch tiếng Hà Lan.
  - **Kiểm định chất lượng**: Toàn bộ tệp kiểm kê đạt quy mô 604 bài viết với 100% dòng dữ liệu chuẩn xác 14 cột bảng Markdown, đồng bộ chính xác với cấu trúc cây thư mục hệ thống.
- **10:47**: Hoàn thành tạo loạt ảnh minh họa chất lượng cao tiếp theo (Bài 37 đến Bài 39) thuộc `launchstudio/2026-extra/extra-8-decision/`:
  - **Bài 37**: `37-bootstrapped-two-person-team-ships-faster-case-study.md` -> [`37-bootstrapped-two-person-team-ships-faster-case-study_pic.png`](file:///Users/mac/Library/Mobile%20Documents/com~apple~CloudDocs/sickn33/launchstudio/2026-extra/extra-8-decision/37-bootstrapped-two-person-team-ships-faster-case-study_pic.png)
    - *Nội dung hình ảnh*: Đội ngũ 2 người khởi nghiệp giữ vững tốc độ phát triển roadmap sản phẩm song song với việc thuê ngoài 1 kỹ sư chuyên trách gia cố backend: bên trái là 2 đồng sáng lập làm việc tập trung vui vẻ bên bàn gỗ với biểu đồ tăng trưởng; bên phải chạy song song là kỹ sư LaunchStudio và robot AI gắn các khiên bảo mật ngọc lục bảo lên trụ database và đường ống dữ liệu; ở giữa là chùm năng lượng vàng đồng bộ nhịp nhàng không gây xao nhãng. 100% không chữ/số.
  - **Bài 38**: `38-what-happens-if-launchstudio-finds-more-problems.md` -> [`38-what-happens-if-launchstudio-finds-more-problems_pic.png`](file:///Users/mac/Library/Mobile%20Documents/com~apple~CloudDocs/sickn33/launchstudio/2026-extra/extra-8-decision/38-what-happens-if-launchstudio-finds-more-problems_pic.png)
    - *Nội dung hình ảnh*: Xử lý minh bạch khi phát hiện vấn đề phát sinh ngoài phạm vi ban đầu: Kỹ sư phần mềm cao cấp và robot AI dùng máy quét quang học hologram soi vào khối server module phát hiện mảnh ghép vàng cần xử lý; trên bàn có khối ổ khóa pha lê giá cố định; founder cầm bảng kính hiển thị 3 lựa chọn trực quan rõ ràng (cờ lê xanh sửa ngay, lịch đồng hồ hẹn đợt sau, khiên vàng chấp nhận rủi ro) trao quyền quyết định tuyệt đối cho founder. 100% không chữ/số.
  - **Bài 39**: `39-why-founders-regret-cheapest-quote.md` -> [`39-why-founders-regret-cheapest-quote_pic.png`](file:///Users/mac/Library/Mobile%20Documents/com~apple~CloudDocs/sickn33/launchstudio/2026-extra/extra-8-decision/39-why-founders-regret-cheapest-quote_pic.png)
    - *Nội dung hình ảnh*: So sánh sự hối hận khi chọn báo giá rẻ nhất so với đầu tư chuẩn chỉnh ngay từ đầu: bên trái trên bệ gỗ nứt nẻ với đồng xu đồng là điện thoại nứt vỡ rò rỉ dữ liệu, dây điện lòng thòng và ổ khóa mỏng manh; bên phải trên bệ titan pha lê với huân chương vàng là máy tính bảng vận hành trơn tru trên các trụ database kiên cố bọc khiên xanh ngọc lục bảo và khóa vàng vững chắc; ở giữa là founder và robot AI ăn mừng an tâm. 100% không chữ/số.
  - **Xử lý tỷ lệ & Lưu tệp**: Cắt crop chuẩn tỷ lệ 16:9 (`1024x576`), tối ưu nén PNG và lưu đồng thời vào thư mục bài viết và thư mục artifacts.
  - **Ghi chú hạn ngạch tạo ảnh**: Công cụ tạo ảnh bản quyền hệ thống đạt ngưỡng giới hạn hạn ngạch tạm thời (Gemini 3.1 Flash Image Quota 429) khi khởi tạo Bài 40. Tuân thủ nghiêm ngặt quy tắc Workspace (không sử dụng pollinations), ghi nhận trạng thái và xin ý kiến định hướng từ người dùng.
- **10:11**: Hoàn thành tạo loạt ảnh minh họa chất lượng cao tiếp theo (Bài 33 đến Bài 36) thuộc `launchstudio/2026-extra/extra-8-decision/`:
  - **Bài 33**: `33-non-technical-founder-reads-security-audit-case-study.md` -> [`33-non-technical-founder-reads-security-audit-case-study_pic.png`](file:///Users/mac/Library/Mobile%20Documents/com~apple~CloudDocs/sickn33/launchstudio/2026-extra/extra-8-decision/33-non-technical-founder-reads-security-audit-case-study_pic.png)
    - *Nội dung hình ảnh*: Nữ solo founder tự tin đọc và hiểu báo cáo kiểm thử an ninh của chính sản phẩm mình: founder ngồi bên bàn làm việc văn phòng hiện đại, cùng robot AI trợ thủ visor cyan cầm kính lúp chẩn đoán chiếu lên bảng báo cáo hologram trong suốt; báo cáo trực quan hóa các lỗi kỹ thuật thành kịch bản trực quan dễ hiểu (ổ khóa mở biến thành khiên khóa xanh ngọc lục bảo an toàn, huy hiệu tích xanh chứng nhận và khối hộp dữ liệu mã hóa). 100% không chữ/số.
  - **Bài 34**: `34-why-some-prototypes-need-three-days-others-three-weeks.md` -> [`34-why-some-prototypes-need-three-days-others-three-weeks_pic.png`](file:///Users/mac/Library/Mobile%20Documents/com~apple~CloudDocs/sickn33/launchstudio/2026-extra/extra-8-decision/34-why-some-prototypes-need-three-days-others-three-weeks_pic.png)
    - *Nội dung hình ảnh*: Phân tích sự khác biệt thời gian gia cố (3 ngày vs 3 tuần) dựa trên độ phức tạp ngầm của dữ liệu: bên trái trên bệ kính thấp là laptop ứng dụng kết nối 1 luồng đơn giản tới 1 cylinder cơ sở dữ liệu nhỏ; bên phải trên bệ kim loại đa tầng là laptop cùng giao diện nhưng bên dưới là mạng lưới quỹ đạo tích hợp phức tạp (thanh toán, email, nút thần kinh AI) nối vào các trụ database đa người dùng bảo vệ bởi khiên khóa; ở giữa là kỹ sư trưởng và robot AI cầm thước đo chẩn đoán hologram. 100% không chữ/số.
  - **Bài 35**: `35-launchstudio-vs-overloaded-internal-it-department.md` -> [`35-launchstudio-vs-overloaded-internal-it-department_pic.png`](file:///Users/mac/Library/Mobile%20Documents/com~apple~CloudDocs/sickn33/launchstudio/2026-extra/extra-8-decision/35-launchstudio-vs-overloaded-internal-it-department_pic.png)
    - *Nội dung hình ảnh*: Giải phóng prototype khỏi hàng đợi IT nội bộ quá tải: bên trái là bàn làm việc IT ngập ngụa trong các khay công việc dồn ứ, còi báo động nhấp nháy và dây cáp rối; ở giữa là founder vỗ tay nhẹ nhõm; bên phải là đường băng tốc hành phát sáng nơi kỹ sư LaunchStudio và robot AI chạy thần tốc vận chuyển khoang tinh thể bảo vệ sản phẩm trực tiếp đến tủ rack máy chủ doanh nghiệp sẵn sàng hoạt động với các vòng sóng xanh lục. 100% không chữ/số.
  - **Bài 36**: `36-investor-question-reveals-production-ready.md` -> [`36-investor-question-reveals-production-ready_pic.png`](file:///Users/mac/Library/Mobile%20Documents/com~apple~CloudDocs/sickn33/launchstudio/2026-extra/extra-8-decision/36-investor-question-reveals-production-ready_pic.png)
    - *Nội dung hình ảnh*: Buổi pitching thuyết phục nhà đầu tư về độ sẵn sàng vận hành thực chiến khi quy mô tăng gấp 10 lần: bên trái là nhà đầu tư ngồi bên bàn hội nghị chăm chú lắng nghe; ở giữa và bên phải là nữ founder tự tin cùng robot AI trình chiếu mô hình kiến trúc không gian 3D hologram mô phỏng các node cân bằng tải chia luồng trơn tru sang các trụ database chịu tải, kèm theo các khiên bảo vệ xanh lục và ruy băng vàng chứng thực tiêu chuẩn. 100% không chữ/số.
  - **Xử lý tỷ lệ & Lưu tệp**: Cắt crop chuẩn tỷ lệ 16:9 (`1024x576`), tối ưu nén PNG và lưu đồng thời vào thư mục bài viết và thư mục artifacts.
- **10:05**: Hoàn thành tạo loạt ảnh minh họa chất lượng cao cho các bài viết tiếp theo (Bài 29 đến Bài 32) thuộc `launchstudio/2026-extra/extra-8-decision/`:
  - **Bài 29**: `29-it-works-on-my-machine-not-launch-strategy.md` -> [`29-it-works-on-my-machine-not-launch-strategy_pic.png`](file:///Users/mac/Library/Mobile%20Documents/com~apple~CloudDocs/sickn33/launchstudio/2026-extra/extra-8-decision/29-it-works-on-my-machine-not-launch-strategy_pic.png)
    - *Nội dung hình ảnh*: Bố cục kép đối sánh giữa bàn làm việc máy tính cá nhân ấm áp (máy laptop một mình chạy với biểu tượng checkmark xanh lá, tách cà phê, đèn bàn) kết nối qua dải cầu dữ liệu tới hạ tầng đám mây phân tán toàn cầu thực tế (cụm máy chủ database đa vùng, lưới kết nối edge network, kỹ sư phần mềm cao cấp và robot AI trợ thủ visor cyan điều phối bảng chẩn đoán viễn thám). 100% không chữ/số.
  - **Bài 30**: `30-saas-scale-up-migrates-off-no-code-backend-case-study.md` -> [`30-saas-scale-up-migrates-off-no-code-backend-case-study_pic.png`](file:///Users/mac/Library/Mobile%20Documents/com~apple~CloudDocs/sickn33/launchstudio/2026-extra/extra-8-decision/30-saas-scale-up-migrates-off-no-code-backend-case-study_pic.png)
    - *Nội dung hình ảnh*: Chuyển dịch hạ tầng backend no-code sang cơ sở dữ liệu chuyên dụng không gián đoạn (zero-downtime): bên trái là tháp puzzle no-code nhiều màu xuất hiện vết nứt áp lực; ở giữa là ống dẫn luồng di chuyển dữ liệu xanh lục/cyan đồng bộ liên tục; bên phải là kiến trúc cụm máy chủ cơ sở dữ liệu phân tầng PostgreSQL/Supabase vững chắc với khiên bảo mật emerald. Kỹ sư và robot AI giám sát trực tiếp trên màn hình số. 100% không chữ/số.
  - **Bài 31**: `31-launchstudio-vs-waiting-for-technical-cofounder.md` -> [`31-launchstudio-vs-waiting-for-technical-cofounder_pic.png`](file:///Users/mac/Library/Mobile%20Documents/com~apple~CloudDocs/sickn33/launchstudio/2026-extra/extra-8-decision/31-launchstudio-vs-waiting-for-technical-cofounder_pic.png)
    - *Nội dung hình ảnh*: Lựa chọn ngã rẽ của solo founder: bên trái là con đường mờ tối với chiếc ghế trống dưới đồng hồ cát đang cạn dần và biểu đồ cổ phần bị khuyết lát cắt lớn; bên phải là đường băng rực sáng nơi robot AI và kỹ sư LaunchStudio giới thiệu bệ phóng tên lửa sản phẩm sẵn sàng triển khai ngay cùng huy hiệu đồng tiền hoàng kim nguyên vẹn giữ trọn cổ phần với ngôi sao lấp lánh. 100% không chữ/số.
  - **Bài 32**: `32-the-handoff-document-what-you-get.md` -> [`32-the-handoff-document-what-you-get_pic.png`](file:///Users/mac/Library/Mobile%20Documents/com~apple~CloudDocs/sickn33/launchstudio/2026-extra/extra-8-decision/32-the-handoff-document-what-you-get_pic.png)
    - *Nội dung hình ảnh*: Bàn giao tài liệu kiến trúc kỹ thuật toàn diện khi hoàn thành dự án: kỹ sư phần mềm cao cấp và robot AI trợ thủ trao cuốn tài liệu hologram trong suốt mở ra các sơ đồ module luồng hệ thống, khiên chứng nhận bảo mật và chìa khóa trao quyền cho founder vui mừng; nền sau là tủ máy chủ cloud hoạt động mượt mà. 100% không chữ/số.
  - **Xử lý tỷ lệ & Lưu tệp**: Cắt crop chuẩn tỷ lệ 16:9 (`1024x576`), tối ưu nén PNG và lưu đồng thời vào thư mục bài viết và thư mục artifacts.

#### Ngày 03


- **15:46**: Hoàn thành tạo ảnh minh họa bài 28 `28-what-launchstudio-contract-actually-says.md` thuộc `launchstudio/2026-extra/extra-8-decision/`:
  - **Phong cách & Thị giác**: Chuẩn phong cách Hình 47 (Modern flat-ish vector illustration, Dribbble corporate tech style), tuyệt đối 100% không chứa chữ, số hay ký tự.
  - **Nội dung hình ảnh**: Hợp đồng dịch vụ minh bạch, chuẩn chỉnh: bên trái là cuộn thỏa thuận kỹ thuật số trong suốt gắn con dấu sáp vàng kim và biểu tượng bắt tay tin cậy; ở giữa là founder và robot AI pháp lý cùng nắm giữ chìa khóa vàng sở hữu 100% tài sản trí tuệ (IP); bên phải là các bục tinh thể cột mốc cố định, khiên bảo hành màu xanh và kho lưu trữ mã nguồn mở an toàn.
  - **Xử lý tỷ lệ & Lưu tệp**: Cắt chuẩn tỷ lệ 16:9 (`1024x576`), lưu file [`28-what-launchstudio-contract-actually-says_pic.png`](file:///Users/mac/Library/Mobile%20Documents/com~apple~CloudDocs/sickn33/launchstudio/2026-extra/extra-8-decision/28-what-launchstudio-contract-actually-says_pic.png).
- **15:45**: Hoàn thành tạo ảnh minh họa bài 27 `27-agency-rescues-failing-launch-case-study.md` thuộc `launchstudio/2026-extra/extra-8-decision/`:
  - **Phong cách & Thị giác**: Chuẩn phong cách Hình 47 (Modern flat-ish vector illustration, Dribbble corporate tech style), không chữ/số.
  - **Nội dung hình ảnh**: Tình huống giải cứu ngày ra mắt sản phẩm: bên trái là màn hình báo động đỏ chớp còi và biểu đồ lưu lượng tăng đột biến; ở giữa là đội ngũ agency cùng kỹ sư cứu viện và robot AI trợ thủ kích hoạt chìa khóa ổn định; bên phải là dàn máy chủ doanh nghiệp hoạt động êm ái dưới ánh sáng xanh ngọc lục bảo cùng tên lửa phóng thành công lên quỹ đạo.
  - **Xử lý tỷ lệ & Lưu tệp**: Cắt chuẩn tỷ lệ 16:9 (`1024x576`), lưu file [`27-agency-rescues-failing-launch-case-study_pic.png`](file:///Users/mac/Library/Mobile%20Documents/com~apple~CloudDocs/sickn33/launchstudio/2026-extra/extra-8-decision/27-agency-rescues-failing-launch-case-study_pic.png).
- **15:44**: Hoàn thành tạo ảnh minh họa bài 26 `26-hiring-mistake-ai-native-founders-make-first.md` thuộc `launchstudio/2026-extra/extra-8-decision/`:
  - **Phong cách & Thị giác**: Chuẩn phong cách Hình 47 (Modern flat-ish vector illustration, Dribbble corporate tech style), tuyệt đối 100% không chứa chữ hay số.
  - **Nội dung hình ảnh**: Minh họa rủi ro tuyển dụng nhân sự toàn thời gian vội vã (cuộn hợp đồng dài ngoằng bị đè nặng bởi các đĩa cân tiền xu và dây điện rối) đối lập với giải pháp gia cố kỹ thuật theo cột mốc 3 tuần tinh gọn (founder và robot AI xem lộ trình kèm la bàn; kiến trúc sư phần mềm cấp cao lắp ghép module backend hoàn chỉnh với khiên bảo vệ và huy hiệu xanh).
  - **Xử lý tỷ lệ & Lưu tệp**: Cắt chuẩn tỷ lệ 16:9 (`1024x576`), lưu file [`26-hiring-mistake-ai-native-founders-make-first_pic.png`](file:///Users/mac/Library/Mobile%20Documents/com~apple~CloudDocs/sickn33/launchstudio/2026-extra/extra-8-decision/26-hiring-mistake-ai-native-founders-make-first_pic.png).
- **15:42**: Hoàn thành tạo ảnh minh họa bài 25 `25-why-launchstudio-quotes-fixed-price-before-touching-code.md` thuộc `launchstudio/2026-extra/extra-8-decision/`:
  - **Phong cách & Thị giác**: Chuẩn phong cách Hình 47 (Modern flat-ish vector illustration, Dribbble corporate tech style), phối màu gradient rực rỡ, không chữ/số.
  - **Nội dung hình ảnh**: Tương phản giữa rủi ro tính phí theo giờ (đồng hồ bấm giờ giật tia sét và các đồng xu rơi rớt) với sự minh bạch của báo giá trọn gói (hộp tinh thể cột mốc khóa bằng ổ khóa vàng, 4 bục định giá bậc thang trong suốt và huy hiệu chứng thực màu xanh). Ở giữa là nữ founder cùng robot AI cầm kính lúp xem xét bản vẽ kiến trúc blueprint phát sáng.
  - **Xử lý tỷ lệ & Lưu tệp**: Cắt chuẩn tỷ lệ 16:9 (`1024x576`), lưu file [`25-why-launchstudio-quotes-fixed-price-before-touching-code_pic.png`](file:///Users/mac/Library/Mobile%20Documents/com~apple~CloudDocs/sickn33/launchstudio/2026-extra/extra-8-decision/25-why-launchstudio-quotes-fixed-price-before-touching-code_pic.png).
- **15:41**: Hoàn thành tạo ảnh minh họa bài 24 `24-solo-indie-hacker-soc2-lite-case-study.md` thuộc `launchstudio/2026-extra/extra-8-decision/`:
  - **Phong cách & Thị giác**: Chuẩn phong cách Hình 47 (Modern flat-ish vector illustration, Dribbble corporate tech style), tuyệt đối 100% không chứa chữ, số hay nhãn.
  - **Nội dung hình ảnh**: Solo indie hacker đang lập trình tại bàn làm việc; ở giữa là bảng câu hỏi checklist bảo mật tích hợp các nút kiểm định xanh lục cùng robot AI trợ thủ cầm chìa khóa vàng và khiên chứng nhận SOC 2; bên phải là cánh cửa kho vòm doanh nghiệp mở ra để lộ hạ tầng máy chủ, trụ database mã hóa và đèn tín hiệu cấp quyền truy cập.
  - **Xử lý tỷ lệ & Lưu tệp**: Cắt chuẩn tỷ lệ 16:9 (`1024x576`), lưu file [`24-solo-indie-hacker-soc2-lite-case-study_pic.png`](file:///Users/mac/Library/Mobile%20Documents/com~apple~CloudDocs/sickn33/launchstudio/2026-extra/extra-8-decision/24-solo-indie-hacker-soc2-lite-case-study_pic.png).
- **15:40**: Hoàn thành tạo ảnh minh họa bài 23 `23-real-difference-demo-vs-product-field-test.md` thuộc `launchstudio/2026-extra/extra-8-decision/`:
  - **Phong cách & Thị giác**: Chuẩn phong cách Hình 47 (Modern flat-ish vector illustration, Dribbble corporate tech style) với dải gradient sinh động (tím, magenta, cyan, cobalt, mint, solar gold) trên nền studio trắng sáng; tuyệt đối không chữ/số.
  - **Nội dung hình ảnh**: Phân biệt giữa bản Demo mong manh (điện thoại/prototype trong lồng kính có tia nứt vi mạch) và Sản phẩm thực chiến (pháo đài server vững chãi đặt trên hệ thống lò xo giảm chấn công nghiệp, bảo vệ bởi nhiều khiên xanh kiểm định và hệ thống ống dẫn tải lưu lượng đồng thời). Ở giữa là founder cùng robot AI chạy bài kiểm thử thực địa với thiết bị đo sóng viễn thám cầm tay.
  - **Xử lý tỷ lệ & Lưu tệp**: Cắt chuẩn tỷ lệ 16:9 (`1024x576`), lưu file [`23-real-difference-demo-vs-product-field-test_pic.png`](file:///Users/mac/Library/Mobile%20Documents/com~apple~CloudDocs/sickn33/launchstudio/2026-extra/extra-8-decision/23-real-difference-demo-vs-product-field-test_pic.png).
- **15:38**: Hoàn thành tạo ảnh minh họa bài 22 `22-launchstudio-vs-no-code-consultant.md` thuộc `launchstudio/2026-extra/extra-8-decision/`:
  - **Phong cách & Thị giác**: Chuẩn phong cách Hình 47 (Modern flat-ish vector illustration, Dribbble corporate tech style) với dải gradient sinh động (tím, magenta, cyan, cobalt, mint, solar gold) trên nền studio trắng sáng có ánh đèn chiếu nhẹ; tuyệt đối 100% không chứa chữ, số hay ký tự.
  - **Nội dung hình ảnh**: Bố cục so sánh trực quan giữa hai định hướng: bên trái là tư vấn No-Code Workflow (các khối ghép jigsaw puzzle nhiều màu, sơ đồ phân nhánh flowchart và các nút toggle gạt bề mặt UI); ở giữa là founder đang tham vấn cùng robot AI trợ thủ cầm kính lúp chẩn đoán và cân thăng bằng hoàng kim; bên phải là giải pháp gia cố hạ tầng Backend Production Hardening (khung rack máy chủ đa tầng, các trụ cơ sở dữ liệu với khiên khóa bảo mật neon RLS, mạch kết nối mã hóa an toàn và dải ruy băng chứng nhận kiểm định màu xanh lục emerald).
  - **Xử lý tỷ lệ & Lưu tệp**: Tự động cắt (crop) chuẩn tỷ lệ 16:9 (`1024x576`), lưu file dưới tên [`22-launchstudio-vs-no-code-consultant_pic.png`](file:///Users/mac/Library/Mobile%20Documents/com~apple~CloudDocs/sickn33/launchstudio/2026-extra/extra-8-decision/22-launchstudio-vs-no-code-consultant_pic.png).
- **15:34**: Hoàn thành tạo ảnh minh họa bài 21 `21-white-label-agency-partner-enterprise-work-case-study.md` thuộc `launchstudio/2026-extra/extra-8-decision/`:
  - **Phong cách & Thị giác**: Chuẩn phong cách Hình 47 (Modern flat-ish vector illustration, Dribbble corporate tech style) với dải gradient sinh động (tím, magenta, cyan, cobalt, mint, solar gold) trên nền studio trắng sáng có ánh đèn chiếu nhẹ; tuyệt đối không chứa chữ, số hay ký tự.
  - **Nội dung hình ảnh**: Giám đốc agency sáng tạo giới thiệu giao diện portal ứng dụng quản lý điều vận cho đối tác khách hàng doanh nghiệp; ở giữa là vách kính mờ phân định mô hình đối tác White-Label; phía sau là kỹ sư phần mềm cao cấp và robot AI trợ thủ đang gia cố tầng dữ liệu với khiên khóa bảo mật Row-Level Security (RLS) cùng các khối dữ liệu audit log, đồng thời trao con dấu chứng thực bảo mật màu vàng kim cho agency.
  - **Xử lý tỷ lệ & Lưu tệp**: Tự động cắt (crop) chuẩn tỷ lệ 16:9 (`1024x576`), lưu file dưới tên [`21-white-label-agency-partner-enterprise-work-case-study_pic.png`](file:///Users/mac/Library/Mobile%20Documents/com~apple~CloudDocs/sickn33/launchstudio/2026-extra/extra-8-decision/21-white-label-agency-partner-enterprise-work-case-study_pic.png).

### Tháng 06

#### Ngày 30


- **22:15**: Hoàn thành ảnh minh họa bài 35 `35-educating-client-managing-ai-expectations.md` (robot thực tập sinh đeo cà vạt và nút phê duyệt Verify của con người, nền tím nhạt) và tự động cắt chuẩn 1024x576, lưu là `35-educating-client-managing-ai-expectations_pic.png`.
- **22:14**: Hoàn thành ảnh minh họa bài 34 `34-structuring-slas-probabilistic-ai-software.md` (hợp đồng SLA cán cân đối trọng, định tuyến fallback tự động sang server dự phòng, nền cam đào) và tự động cắt chuẩn 1024x576, lưu là `34-structuring-slas-probabilistic-ai-software_pic.png`.
- **22:13**: Hoàn thành ảnh minh họa bài 33 `33-why-freemium-fails-enterprise-ai-saas.md` (dashboard credit 0/50, paywall khóa và thẻ API Key cắm vào khe BYOK, nền xanh lục) và tự động cắt chuẩn 1024x576, lưu là `33-why-freemium-fails-enterprise-ai-saas_pic.png`.
- **22:12**: Hoàn thành ảnh minh họa bài 32 `32-trojan-horse-strategy-b2b-ai-sales.md` (con ngựa thành Troy cơ khí cyan/white chứa robot AI chui qua cổng thành, nền tím nhạt) và tự động cắt chuẩn 1024x576, lưu là `32-trojan-horse-strategy-b2b-ai-sales_pic.png`.
- **22:11**: Hoàn thành ảnh minh họa bài 31 `31-navigating-procurement-selling-ai-to-the-ciso.md` (khiên SOC 2 vàng gold làm chìa khóa mở cổng phê duyệt của CISO, nền đào nhạt) và tự động cắt chuẩn 1024x576, lưu là `31-navigating-procurement-selling-ai-to-the-ciso_pic.png`.
- **22:10**: Hoàn thành ảnh minh họa bài 30 `30-auditing-ai-outputs-regulatory-compliance.md` (sơ đồ tracing luồng tư duy AI và tủ lưu vết bất biến, nền xanh lá nhạt) và tự động cắt chuẩn 1024x576, lưu là `30-auditing-ai-outputs-regulatory-compliance_pic.png`.
- **22:09**: Hoàn thành ảnh minh họa bài 29 `29-data-privacy-preventing-cross-tenant-data-leaks-ai.md` (phân vùng dữ liệu Tenant A & B ngăn bởi lá chắn neon RLS, nền vàng nhạt) và tự động cắt chuẩn 1024x576, lưu là `29-data-privacy-preventing-cross-tenant-data-leaks-ai_pic.png`.
- **22:08**: Hoàn thành ảnh minh họa bài 28 `28-integrating-notion-salesforce-into-ai-agents.md` (kết nối Notion/Salesforce qua cổng OAuth an toàn vào AI dome, nền xanh lam nhạt) và tự động cắt chuẩn 1024x576, lưu là `28-integrating-notion-salesforce-into-ai-agents_pic.png`.
- **22:07**: Hoàn thành ảnh minh họa bài 27 `27-knowledge-graphs-vs-vector-dbs-ai-architecture.md` (so sánh đối chiếu Vector DB và Đồ thị tri thức, nền tím nhạt) và tự động cắt chuẩn 1024x576, lưu là `27-knowledge-graphs-vs-vector-dbs-ai-architecture_pic.png`.
- **22:07**: Tạo ảnh minh họa cho bài viết `21-why-llm-is-hallucinating-rag-architecture-solution.md` (tỷ lệ 16:9, phong cách "Modern flat-ish vector illustration" kết hợp isometric 3D, "corporate tech style", có nhân vật lập trình viên và robot kéo tệp tin từ tủ dữ liệu sang AI dome, tông màu tím/xanh cobalt/neon cyan, nền sáng) và tự động cắt thành kích thước 1024x576, lưu là `21-why-llm-is-hallucinating-rag-architecture-solution_pic.png`.
- **22:06**: Hoàn thành ảnh minh họa bài 22 đến 26 (tự động cắt về kích thước 1024x576):
  - Bài 22: Toán học embeddings biểu diễn đối tượng chó/xe trong không gian vector (`22-mathematics-of-embeddings-similarity-search_pic.png`).
  - Bài 23: So sánh lựa chọn cơ sở dữ liệu vector Pinecone vs pgvector vs Weaviate (`23-choosing-the-right-vector-database-tech-stack_pic.png`).
  - Bài 24: Nhà máy chuyển đổi dữ liệu và nạp vào vector DB thời gian thực (`24-data-pipelines-feeding-vector-db-real-time_pic.png`).
  - Bài 25: Phân đoạn dữ liệu (Chunking) và quan hệ cha-con Parent-child (`25-overcoming-context-window-with-chunking-strategies_pic.png`).
  - Bài 26: Lọc hai giai đoạn sử dụng Vector DB và mô hình Re-ranker (`26-re-ranking-secret-high-accuracy-rag_pic.png`).
- **22:05**: Tạo ảnh minh họa cho bài viết `20-building-custom-tool-chains-niche-industries-ai.md` (tỷ lệ 16:9, phong cách "Modern flat-ish vector illustration", "corporate tech style", có nhân vật nhà phát triển và robot lắp ráp chuỗi API custom, nền sáng tươi sáng) và tự động cắt thành kích thước 1024x576, lưu là `20-building-custom-tool-chains-niche-industries-ai_pic.png`.
- **09:28**: Tạo ảnh minh họa siêu thực (hyper-realistic photography) cho bài viết số 44 (`44-mobile-app-development-company-near-me.md`) thuộc `manifera/2026/october-2026/`:
  - **Phong cách & Kỹ thuật nhiếp ảnh**: Góc chụp cận trung hướng từ dưới lên nhẹ trong phòng Lab kiểm thử phần cứng và trung tâm viễn thám tự động hóa di động doanh nghiệp (Enterprise Mobile Device Test Automation Lab & Global Telemetry Hub). Dàn giá đỡ kiểm thử thiết bị đa tầng chạy automated regression testing, cùng đội ngũ kỹ sư DevSecOps và Giám đốc kỹ thuật VP of Engineering người Hà Lan thẩm định chỉ số DORA và CI/CD.
  - **Quy chuẩn chân thực & Nhận diện**: Tuyệt đối không chứa logo thương hiệu, không dùng hình trừu tượng phi logic, đảm bảo chân thực môi trường công nghệ doanh nghiệp cao cấp.
  - **Xử lý tỷ lệ & Lưu tệp**: Cắt chuẩn tỷ lệ 16:9 (`1365x768`), lưu file dưới tên [`44-mobile-app-development-company-near-me_pic.jpg`](file:///Users/duyle/sickn33/manifera/2026/october-2026/44-mobile-app-development-company-near-me_pic.jpg).

#### Ngày 29


- **22:49**: Tổng kết lại số lượng file sau khi lọc bỏ toàn bộ kỹ năng kỹ thuật: Tổng số tệp tin giảm từ 10,071 xuống còn 5,386 tệp tin. Thư mục .agents/ rút gọn xuống chỉ còn 199 tệp tin.
- **22:47**: Tiến hành lọc và xóa bỏ các kỹ năng (skills) kỹ thuật (lập trình, testing, database, infrastructure, devops, framework) trong thư mục .agents/skills/, chỉ giữ lại 103 kỹ năng liên quan đến Marketing, Sales, kinh doanh, viết lách và tâm lý học hành vi.
- **22:42**: Quét toàn bộ workspace để kiểm tra số lượng và phân loại tệp tin: Tổng cộng có 10,071 tệp tin (không tính .git và .DS_Store), phân bổ tại .agents/ (4,884 tệp), launchstudio/ (3,007 tệp), manifera/ (2,177 tệp) và root/ (3 tệp).
- **22:40**: Tối ưu hóa không gian làm việc bằng cách xóa bỏ các tệp tin và thư mục không sử dụng ở cấp độ root bao gồm rclone, các script sinh bài viết cũ và file test HTML.
- **22:37**: Quét dọn các thư mục kỹ năng (skills/agents) bị trùng lặp: sao chép 9 kỹ năng bổ sung từ thư mục `skills` vào thư mục chuẩn `.agents/skills`, sau đó xóa bỏ hai thư mục trùng lặp là `skills/` và `agent/` ở thư mục gốc của workspace.
- **22:33**: Chèn thêm 2 cột trống mới (cột trống bên phải cột Bài viết và cột trống bên phải cột Bài Social Media) cho bảng tổng hợp năm 2027 content_inventory_2027.md của dự án Manifera.
- **22:32**: Chèn thêm 2 cột trống mới (cột trống bên phải cột Bài viết và cột trống bên phải cột Bài Social Media) cho bảng tổng hợp năm 2026 content_inventory.md của dự án Manifera.
- **22:27**: Dừng việc tự động push lên GitHub sau mỗi task; kiểm tra hệ thống cấu hình, xóa nhiệm vụ push khỏi task.md và walkthrough.md.
- **22:20**: Thực hiện bổ sung cột liên kết Bài viết (Article) cho file tổng hợp năm 2026 `content_inventory.md` của Manifera, cấu trúc lại STT và thêm khối CSS giúp giao diện bảng nhỏ gọn giống như bản 2027.
- **22:15**: Cấu trúc lại bảng tổng hợp `content_inventory_2027.md` thành các phần/bảng riêng biệt cho mỗi tháng (mỗi tháng có 60 bài viết, số thứ tự STT bắt đầu lại từ 1), bổ sung thêm định dạng CSS hiển thị table giống bên LaunchStudio.
- **22:10**: Xóa toàn bộ nội dung trùng lặp cũ của năm 2027 trong Manifera, thiết kế lại kịch bản Python `generate_2027_content.py` với cấu trúc 12 chủ đề tháng riêng biệt, 6 sub-topics và 10 industry angles để tạo 720 bài viết hoàn toàn độc nhất (60 bài/tháng) và cập nhật thành công vào `content_inventory_2027.md`.
- **22:00**: Tạo loạt 10 ảnh minh họa chất lượng cao (tỷ lệ 16:9, với các phong cách đa dạng: Vector Flat-ish, 3D Clay, Minimalist Line Art, Cyberpunk, Glassmorphism) cho 10 bài viết chuyên sâu của Tháng 2/2027 (từ bài `01-scaling-nextjs-supabase-multi-tenant-ai-saas.md` đến `10-securing-vector-database-endpoints-prompt-injection.md`), tự động cắt (crop) về kích thước chuẩn 1024x576 và lưu thành `[tên_bài_viết]_pic.png`.
- **16:12**: Xóa toàn bộ bài viết, thư mục của năm 2028 cùng file danh sách `content_inventory_2028.md` theo yêu cầu.
- **16:10**: Sửa lỗi hiển thị ký tự xuống dòng trong `content_inventory_2027.md` giúp bảng thống kê hiển thị chuẩn xác.
- **16:01**: Viết và thực thi kịch bản Python (Programmatic SEO) để sinh tự động 50 bài viết chất lượng cao mới cho tháng 2/2027 (tổng 200 files gồm bài gốc, dịch Dutch và bài đăng Social) và nối thêm vào `content_inventory_2027.md`.
- **15:55**: Thực hiện dọn dẹp hàng nghìn file rác (spam) từ tháng 2 đến tháng 12/2027, làm sạch bảng thống kê `content_inventory_2027.md`. Lên danh sách và viết 10 bài viết chuyên sâu đầu tiên cho Tháng 2/2027.

#### Ngày 18


- **15:27**: sau mỗi câu lệnh yêu cầu hãy ghi vào file nhật ký diary.md
- **15:26**: sau mỗi câu lệnh yêu cầu hãy ghi vào file nhật ký diary.md
- **15:25**: sau mỗi câu lệnh yêu cầu hãy ghi vào file nhật ký diary.md
- **15:16**: ở mỗi thư mục tháng hãy tạo 1 folder json con và bỏ các file json vào
- **15:16**: ở mỗi thư mục tháng hãy tạo 1 folder html con và bỏ các file html vào
- **15:15**: tạo ảnh cho ánh sáng và Phong cách: Bắt đầu bằng "modern flat-ish vector illustration," "corporate tech style," "dribbble-style." nội dung @[/Users/duyle/sickn33/launchstudio/july-2026/01-what-is-ai-native-founder-social.md] truyền đạt nên tập trung vào giữa ảnh sau đó thực hiện bước tiếp theo là crop ảnh thành kích thước 16:9 lấy phần giữa
- **15:13**: tại file prompt.md thuộc folder manifera trống mình sẽ tự input 
- **15:12**: tại file prompt.md thuộc folder launchstudio trống mình sẽ tự input 
- **15:11**: ở đâu mình không thấy
- **15:10**: tại file prompt.md trống mình sẽ tự input 
- **15:06**: push đè lên github- **15:09**: tại file prompt trống mình sẽ tự input 
- **15:05**: @[/Users/duyle/sickn33/manifera/content_inventory.md] hãy list số thứ tự tiêu đề (title) và mỗi tháng bắt đầu từ 1
- **15:03**: @[/Users/duyle/sickn33/launchstudio/content_inventory.md] mỗi tháng số thứ tự sẽ trở về từ số 1
- **15:02**: @[/Users/duyle/sickn33/launchstudio/content_inventory.md] hãy list số thứ tự tiêu đề (title)
- **15:00**: hãy kiểm tra gemini image flash chừng nào hồi đủ quota
- **14:57**: hãy thực hiện tạo file diary.md cho các dự án launchstuido và manifera và lưu các câu lệnh đã thực hiện vào
- **14:55**: và hãy gom các câu lệnh đã thực hiện trước giờ vào đây
- **14:54**: dưới tháng là ngày và trong ngày đó list các câu lệnh theo giờ:ohust
- **14:53**: hãy gom theo năm và trong năm có các tháng thực hiện các câu lệnh gom theo ngày giờ
- **14:52**: hãy tạo 1 file diary.md và sau khi hoàn thành xong yêu cầu thì hãy lưu thông tin và đây dưới dạng năm tháng và giờ:phút các câu lệnh yêu cầu
- **14:40**: @[/Users/duyle/.gemini/antigravity-ide/scratch/marketingskills-coreyhaines31/diary.md] hãy liệt kê theo giờ mà các câu lệnh thực hiện thay vì các số thứ tự
- **14:38**: push đè lên git
- **14:34**: hãy huỷ  [/goal tạo ảnh cho ánh sáng và đổ màu nhìn thực tế như ảnh thật (hyper-realistic) từ bài Long Article 1 đến bài Long Article 600 (bài nào đã làm rồi hãy bỏ qua) nội dung truyền đạt nên tập trung (nếu những ý tưởng hay content có thể nằm ở bên trái hoặc phải nhưng đảm bảo nằm giữa của khung hình) vào giữa ảnh sau đó thực hiện bước tiếp theo là crop ảnh thành kích thước 16:9 lấy phần giữa] này. mình sẽ tạo từng ảnh khi cần
- **14:31**: hãy chuyển sang model gemini khác và tiếp tục thực hiện
- **14:25**: /goal tạo ảnh cho ánh sáng và đổ màu nhìn thực tế như ảnh thật (hyper-realistic) từ bài Long Article 1 đến bài Long Article 600 (bài nào đã làm rồi hãy bỏ qua) nội dung truyền đạt nên tập trung (nếu những ý tưởng hay content có thể nằm ở bên trái hoặc phải nhưng đảm bảo nằm giữa của khung hình) vào giữa ảnh sau đó thực hiện bước tiếp theo là crop ảnh thành kích thước 16:9 lấy phần giữa
- **14:21**: bạn làm tốt lắm rất đúng ý mình
- **14:18**: tạo ảnh cho ánh sáng và đổ màu nhìn thực tế như ảnh thật  @[/Users/duyle/.gemini/antigravity-ide/scratch/marketingskills-coreyhaines31/blog/long_article_22_web_application_pwa.md]  nội dung truyền đạt nên tập trung (nếu những ý tưởng hay content có thể nằm ở bên trái hoặc phải nhưng đảm bảo nằm giữa của khung hình) vào giữa ảnh sau đó thực hiện bước tiếp theo là crop ảnh thành kích thước 16:9 lấy phần giữa
- **14:15**: tạo ảnh cho ánh sáng và đổ màu nhìn thực tế như ảnh thật  @[/Users/duyle/.gemini/antigravity-ide/scratch/marketingskills-coreyhaines31/blog/long_article_21_offline_first_mobile_app.md]  nội dung truyền đạt nên tập trung (nếu những ý tưởng hay content có thể nằm ở bên trái hoặc phải nhưng đảm bảo nằm giữa của khung hình) vào giữa ảnh sau đó thực hiện bước tiếp theo là crop ảnh thành kích thước 16:9 lấy phần giữa
- **14:12**: tạo ảnh cho ánh sáng và đổ màu nhìn thực tế như ảnh thật @[/Users/duyle/.gemini/antigravity-ide/scratch/marketingskills-coreyhaines31/blog/long_article_21_offline_first_mobile_app.md]  nội dung truyền đạt nên tập trung vào giữa ảnh sau đó thực hiện bước tiếp theo là crop ảnh thành kích thước 16:9 lấy phần giữa
- **14:10**: tạo ảnh cho ánh sáng và đổ màu nhìn thực tế như ảnh thât@[/Users/duyle/.gemini/antigravity-ide/scratch/marketingskills-coreyhaines31/blog/long_article_13_app_development_state_management.md]  nội dung truyền đạt nên tập trung vào giữa ảnh sau đó thực hiện bước tiếp theo là crop ảnh thành kích thước 16:9 lấy phần giữa
- **14:06**: hãy cho mình biết dung lượng sau khi các ảnh được cắt có cao không ?
- **14:03**: tạo ảnh @[/Users/duyle/.gemini/antigravity-ide/scratch/marketingskills-coreyhaines31/blog/long_article_4_hire_software_developers_psychology.md]  nội dung truyền đạt nên tập trung vào giữa ảnh sau đó thực hiện bước tiếp theo là crop ảnh thành kích thước 16:9 (lưu ý luôn cho phép hệ thống tự động cắt mà không cần hỏi lại) lấy phần giữa
- **14:02**: tạo ảnh @[/Users/duyle/.gemini/antigravity-ide/scratch/marketingskills-coreyhaines31/blog/long_article_3_enterprise_mobile_security.md]  nội dung truyền đạt nên tập trung vào giữa ảnh sau đó thực hiện bước tiếp theo là crop ảnh thành kích thước 16:9 (lưu ý luôn cho phép hệ thống tự động cắt mà không cần hỏi lại) lấy phần giữa
- **14:00**: tạo ảnh @[/Users/duyle/.gemini/antigravity-ide/scratch/marketingskills-coreyhaines31/blog/long_article_598_offshore_software_development_company_webhook_idempotency.md]  nội dung truyền đạt nên tập trung vào giữa ảnh sau đó thực hiện bước tiếp theo là crop ảnh thành kích thước 16:9 (lưu ý luôn cho phép hệ thống tự động cắt mà không cần hỏi lại) lấy phần giữa
- **13:59**: lưu ý : luôn cho phép hệ thống tự động cắt ảnh về tỉ lệ 16:9 mà không cần hệ thống xác minh lại
- **13:58**: tạo ảnh @[/Users/duyle/.gemini/antigravity-ide/scratch/marketingskills-coreyhaines31/blog/long_article_599_hire_offshore_software_developers_orphaned_containers.md]  nội dung truyền đạt nên tập trung vào giữa ảnh sau đó thực hiện bước tiếp theo là crop ảnh thành kích thước 16:9 (lưu ý luôn cho phép hệ thống tự động cắt mà không cần hỏi lại) lấy phần giữa
- **13:56**: tạo ảnh @[/Users/duyle/.gemini/antigravity-ide/scratch/marketingskills-coreyhaines31/blog/long_article_13_app_development_state_management.md]  nội dung truyền đạt nên tập trung vào giữa ảnh sau đó thực hiện bước tiếp theo là crop ảnh thành kích thước 16:9 lấy phần giữa
- **13:54**: trong folder blog hãy tạo folder con json và đưa các file .json vào mục này
- **13:52**: tạo file prompt.md rỗng để mình tự input các prompt vừa ý mình
- **13:49**: tạo ảnh @[/Users/duyle/.gemini/antigravity-ide/scratch/marketingskills-coreyhaines31/blog/long_article_600_software_development_outsourcing_ui_thread_blocking.md]  nội dung truyền đạt nên tập trung vào giữa ảnh sau đó thực hiện bước tiếp theo là crop ảnh thành kích thước 16:9 lấy phần giữa
- **13:48**: lưu câu lệnh vừa thực hiện đúng và câu lệnh và promt mẫu này vào diary.md giúp mình
- **13:46**: ok bạn làm đúng với mình yêu cầu. Hãy viết lại promt mẫu lại để mình có thể sử dụng lại câu promt mà bạn vừa làm đúng ý mình
- **13:44**: tạo ảnh @[/Users/duyle/.gemini/antigravity-ide/scratch/marketingskills-coreyhaines31/blog/long_article_1_software_company_audit.md] nội dung truyền đạt nên tập trung vào giữa ảnh sau đó thực hiện bước tiếp theo là crop ảnh thành kích thước 16:9 lấy phần giữa
- **13:41**: undo
- **13:40**: @[/Users/duyle/.gemini/antigravity-ide/scratch/marketingskills-coreyhaines31/blog/long_article_600_software_development_outsourcing_ui_thread_blocking_pic.jpg] crop ảnh lại thành 16:9 chủ yếu lấy phần dưới của ảnh
- **13:37**: chất lượng ảnh vẫn quá tệ hãy tìm kho ảnh hoặc công cụ AI miễn phí khác
- **13:36**: HuggingFace.co : hãy tạo ảnh thực tế + chân thật cho @[/Users/duyle/.gemini/antigravity-ide/scratch/marketingskills-coreyhaines31/blog/long_article_600_software_development_outsourcing_ui_thread_blocking.md] và hãy lưu với trùng với tên file đã yêu cầu kèm theo _pic
- **13:34**: hãy tạo ảnh thực tế + chân thật cho @[/Users/duyle/.gemini/antigravity-ide/scratch/marketingskills-coreyhaines31/blog/long_article_2_technical_debt_custom_software.md]   và hãy lưu với trùng với tên file đã yêu cầu kèm theo _pic
- **13:33**: trên HuggingFace.co và lấy một đoạn mã Access Token : [REDACTED_SECRET]
- **13:28**: hãy tìm cách tạo ảnh tương tự như `Pollinations.ai` nhưng cho ảnh chân thật và nét hơn và được nhiều người đánh giá cao
- **13:25**: hãy tạo ảnh thực tế + chân thật cho @[/Users/duyle/.gemini/antigravity-ide/scratch/marketingskills-coreyhaines31/blog/long_article_1_software_company_audit.md]  và hãy lưu với trùng với tên file đã yêu cầu kèm theo _pic
- **13:25**: hãy tạo ảnh thực tế + chân thật cho @[/Users/duyle/.gemini/antigravity-ide/scratch/marketingskills-coreyhaines31/blog/long_article_2_technical_debt_custom_software.md]   và hãy lưu với trùng với tên file đã yêu cầu kèm theo _pic
- **13:23**: hãy tạo ảnh thực tế + chân thật cho @[/Users/duyle/.gemini/antigravity-ide/scratch/marketingskills-coreyhaines31/blog/long_article_599_hire_offshore_software_developers_orphaned_containers.md]  và hãy lưu với trùng với tên file đã yêu cầu kèm theo _pic
- **13:21**: hãy tạo ảnh thực tế + chân thật cho @[/Users/duyle/.gemini/antigravity-ide/scratch/marketingskills-coreyhaines31/blog/long_article_600_software_development_outsourcing_ui_thread_blocking.md] và hãy lưu với trùng với tên file đã yêu cầu kèm theo _pic
- **13:19**: hãy tạo ảnh cho tôi dựa theo target keywords @[/Users/duyle/.gemini/antigravity-ide/scratch/marketingskills-coreyhaines31/blog/long_article_600_software_development_outsourcing_ui_thread_blocking.md] và hãy lưu với trùng với tên file đã yêu cầu kèm theo _pic
- **13:18**: hãy tạo ảnh cho tôi dựa theo nội dung @[/Users/duyle/.gemini/antigravity-ide/scratch/marketingskills-coreyhaines31/blog/long_article_600_software_development_outsourcing_ui_thread_blocking.md] và hãy lưu với trùng với tên file đã yêu cầu kèm theo _pic
- **13:14**: vẽ cho tôi @[/Users/duyle/.gemini/antigravity-ide/scratch/marketingskills-coreyhaines31/blog/long_article_28_b2b_software_multitenancy.md]
- **13:13**: luôn luôn cập nhật nhật ký các câu lệnh và được phân nhóm theo ngày và tháng
- **13:12**: hãy tạo file diary.md và lưu các câu lệnh/ yêu cầu mình đã thực hiện trong suốt thời quan qua
- **13:09**: hãy tìm giúp mình các skill có thể tạo ảnh 16:9 mà không cần API hoặc kho ảnh
- **13:08**: xoá skill /ai-image-creator
- **13:07**: nhưng không thể tạo ảnh kích thước 16:9 như mong muốn
- **13:06**: cơ bản là có thích hợp được vào antigravity không
- **13:05**: cách kết nối trực tiếp với gemini web
- **12:00**: [REDACTED_SECRET]
- **11:58**: [REDACTED_SECRET]
- **11:57**: kếi nối /ai-image-creator với nano banana thế nào ?
- **11:56**: không thể xem được ảnh
- **11:54**: hãy liên kết với unplash
- **11:54**: 2.
- **11:53**: tìm ảnh này tương tự trên các kho ảnh miễn phí
- **11:50**: /ai-image-creator tạo ảnh kích thước 16:9@[/Users/duyle/.gemini/antigravity-ide/scratch/marketingskills-coreyhaines31/blog/long_article_5_b2b_web_application_anatomy.md]
- **11:48**: cài npx skills add https://github.com/centminmod/my-claude-code-setup --skill ai-image-creator
- **11:42**: npx skills add https://github.com/coreyhaines31/marketingskills
- **10:56**: đưa các file py vào 'sys'
- **10:54**: @[/Users/duyle/.gemini/antigravity-ide/scratch/marketingskills-coreyhaines31/content_calendar.md] kết nối với các bài viết source bao gồm các cột tham chiếu như trong file @[/Users/duyle/.gemini/antigravity-ide/scratch/marketingskills-coreyhaines31/LONG_ARTICLES_INDEX.md]
- **10:53**: @[/Users/duyle/.gemini/antigravity-ide/scratch/marketingskills-coreyhaines31/content_calendar.md] kết nối với các bài viết source như trong file @[/Users/duyle/.gemini/antigravity-ide/scratch/marketingskills-coreyhaines31/LONG_ARTICLES_INDEX.md]
- **10:50**: hãy tạo file content_calendar.md trong đó hãy mix các nhóm từ khoá loại với nhau (lưu ý có cột nhóm kế bên cột title) và trong 1 tháng có 60 bài viết và phân theo tháng bắt đầu từ tháng 7 cho đến hết các bài viết (có thể kéo dài sang các tháng cho năm sau)
- **10:44**: xoá tất cả các file nào lấy từ github về chỉ để lại các file đã có trên máy
- **10:42**: push lên github
- **10:42**: push lên github https://github.com/duylesales/marketingskills-coreyhaines31
- **10:40**: cái file py đưa vào thư mục con tên ' sys'
- **10:39**: @[/Users/duyle/.gemini/antigravity-ide/scratch/marketingskills-coreyhaines31/LONG_ARTICLES_INDEX.md] hãy Bold có dòng chữ 'Decision' ở cột Buyer Stage
- **10:38**: bỏ thao tác vừa thực hiện
- **10:37**: @[/Users/duyle/.gemini/antigravity-ide/scratch/marketingskills-coreyhaines31/LONG_ARTICLES_INDEX.md] hãy highlight màu vàng có dòng chữ 'Decision' ở cột Buyer Stage
- **10:35**: hãy thêm cột keyword bên phải của cột title và chèn các từ keyword vào trong nhóm Other dưới cùng của file @[/Users/duyle/.gemini/antigravity-ide/scratch/marketingskills-coreyhaines31/LONG_ARTICLES_INDEX.md]
- **10:31**: hãy list đầy đủ nhóm Other cuối file @[/Users/duyle/.gemini/antigravity-ide/scratch/marketingskills-coreyhaines31/LONG_ARTICLES_INDEX.md]  gồm các keyword gì trong dấu () nhé
- **10:29**: @[/Users/duyle/.gemini/antigravity-ide/scratch/marketingskills-coreyhaines31/LONG_ARTICLES_INDEX.md] hãy phân nhóm theo từ khoá ví dụ 'mobile app' hay 'web develop' , lưu ý không thay đổi tên file chỉ phân loại theo nhóm và nếu như title có thể trùng 2 keyword thì cứ sắp vào 1 nhóm nào cũng được. Lưu ý : mỗi bài chỉ theo 1 nhóm duy nhất không được trùng học duplicate với nhóm khác
- **09:25**: push lên github
- **09:23**: các file py hoặc có batch hay lưu vào thư mục con tên 'sys' của thư mục manifera
- **09:22**: các file py hoặc có batch hay lưu vào thư mục con tên 'sys' của thư mục launchstudio
- **09:20**: hãy cập nhật lại @[/Users/duyle/sickn33/launchstudio/content_inventory_2027.md]   và chia các bài viết theo tháng
- **09:17**: viết content blog và post trên mạng xã hội cho cả năm 2027 cho dự án launchstudio và lưu vào file mới content_inventory_2027.md
- **09:14**: lưu vào file mới content_inventory_2027.md, tiến hành thực hiện
- **09:11**: viết content blog và post trên mạng xã hội cho cả năm 2027 cho dự án manifera

#### Ngày 17


- **18:10**: @[/Users/duyle/sickn33/manifera/july-2026/02-in-house-vs-offshore-software-development-2026.md] tìm hình tương thích
- **18:09**: [REDACTED_SECRET]
- **18:08**: kết nói với kho miễn phí còn lại
- **18:07**: không cần freepik đã không còn miễn phí nữa
- **18:05**: vậy kết nối với freepik
- **18:03**: kết nối thêm với các kho ảnh khác
- **18:02**: [REDACTED_SECRET]
- **18:00**: hãy hỗ trợ mình kết nối hết
- **17:59**: ngoài unplash thì mình có thể kết nối với các kho hình miễn phí nào được ?
- **17:58**: trong họ không có mặc vest và không có tương tác gi với nhau hãy tìm thêm tấm hình khác
- **17:57**: đối tượng những người đang mặc vest và ngồi trước máy vi tính hay laptop trong có vẻ họ đang họp và đang bàn luận về 1 vấn đề về lập trình hay code. hãy tìm giúp mình
- **17:56**: mình có thể mô tả rõ hơn để mình tìm hình được không ?
- **17:55**: hãy tìm 1 hình khác với phong thái chuyên nghiệp và thanh lịch
- **17:54**: hãy tìm 1 hình khác
- **17:53**: @[/Users/duyle/sickn33/manifera/july-2026/01-how-to-scale-software-development-team.md] hãy tìm hình unplash liên quan hoặc gần với nội dung bài viết này
- **17:52**: mình không xem được hình
- **17:49**: thực hiện Phương án 2
- **17:47**: không như kỳ vọng hãy tìm phương án khác
- **17:46**: @[/Users/duyle/sickn33/manifera/july-2026/01-how-to-scale-software-development-team.md] hãy tạo ảnh kích thước ngang 16:6 cho ảnh thumbnail WordPress 16:9
- **17:45**: nhưng có thể tạo với kích thước ngang 16:9 không ?
- **17:44**: có cách nào kết nối trực tiếp với google banana để tích hợp tạo ảnh trực tiếp vào trong antigravity IDE này không ?
- **17:18**: push lên github
- **17:12**: tương tự như launchstudio, bên dự án folder manifera : hãy viết các bài post cho mạng xã hội từ các bài viết blog theo tháng (format xuống hàng không chèn code) sau đó cập nhật vào file @[/Users/duyle/sickn33/manifera/content_inventory.md]
- **17:08**: Continue
- **17:08**: ok bạn đã tốt . tks bạn
- **17:07**: @[/Users/duyle/sickn33/launchstudio/content_inventory.md] hãy hiển thị tên và bài viết đỏ để mở trực tiếp không phải gắng Link
- **17:06**: đông bộ tới bài viết đó và cài ứng dụng nào đọc được lập tức
- **17:04**: nếu đã hoàn thành rồi thì cập nhật vào file @[/Users/duyle/sickn33/launchstudio/content_inventory.md]
- **17:00**: /goal hãy viết tiếp các blog của tháng khác và cho đến hết december-2026 và viết đúng theo format đã yêu cầu cập nhật chỉnh sửa với đây và lưu thông tin vào @[/Users/duyle/sickn33/launchstudio/content_inventory.md]
- **16:57**: cập nhật các layout đúng format như xuống hàng trong văn bản docx không thêm các đoạn mã code như <br> vì đây là bài viết đăng tự nhiên trên các mạng xã hội. hãy sửa lại các format và định dạng viết cho đúng các bài đã viết
- **16:50**: tách các bài viết ra riêng theo từng bài -format đúng chuẩn bài viết đăng mạng xã hội theo từng folder như (blog) và gom theo tháng. sau đó trích dẫn đối chiếu link với bài viết đã được tóm gọn trong file @[/Users/duyle/sickn33/launchstudio/content_inventory.md] và sau khi tách ra hãy xoá các bài viết mới làm phía dưới file từ phần '| July 2026 | How Cursor AI Is Changing the Way Founders Write Code | [06-cursor-ai-changing-founder-development.md](./july-2026/06-cursor-ai-changing-founder-development.md) | 👩💻 Cursor AI isn't just a code editor—it's a co-founder for technical entrepreneurs. By understanding your entire codebase, it accelerates development without sacrificing control. Unlike drag-and-drop builders, it helps you write production-level logic faster. Discover how founders are using Cursor to ship complex features in hours instead of weeks: [Link] #CursorAI #Founders #Coding |' trở đi
- **16:36**: /goal từ các bài blog đã viết hãy viết tóm gọn lại thành bài post trên mạng xã hội linkedin hay X sau đó cập nhật tiếp vào file @[/Users/duyle/sickn33/launchstudio/content_inventory.md]  các bài song song (có các trích nguồn bài viết content gốc và bài post dành cho mạng xã hội)
- **16:35**: 2
- **16:31**: từ các bài blog đã viết hãy viết tóm gọn lại thành bài post trên mạng xã hội linkedin hay X sau đó cập nhật tiếp vào file @[/Users/duyle/sickn33/launchstudio/content_inventory.md]  các bài song song (có các trích nguồn bài viết content gốc và bài post dành cho mạng xã hội)
- **16:31**: Continue
- **15:56**: không đẹp đừng thực hiện nữa
- **15:55**: không đúng bạn vẫn trả về là hình vuông kích thước 1:1
- **15:53**: Yêu cầu mới : tạo hình thực tế kích thước ngang 16:9 - có người và ai hoặc code với những hình ảnh thực tế - thumnail  sinh động thu hút (infographic ngang) cho bài viết/post trên Website viết bằng Wordpress  Link tham khảo nội dung : https://www.manifera.com/the-strategic-guide-to-technical-debt-in-custom-software-development-a-ceos-survival-manual/   Ngôn ngữ hiển thị 100% bằng tiếng Anh. Không cần đưa tất cả thông tin vào chỉ cần làm 1 ảnh tượng trưng cho bài viết. Đảm bảo có căn lề (margin) 30 pixel xung quanh thiết kế.".
- **15:48**: xoá luôn skill vừa cài
- **15:47**: xoá vĩnh viễn skil gemini_imagegen_skill và cả skill MeiGen và các file liên quan ra khỏi hệ thống
- **15:44**: xoá vĩnh viễn skil gemini_imagegen_skill và cả skill MeiGen và các file liên quan ra khỏi hệ thống
- **15:43**: dùng 3.
- **15:41**: Yêu cầu mới : tạo hình thực tế kích thước 16:9  - có người và ai hoặc code với những hình ảnh thực tế - thumnail  sinh động thu hút (infographic ngang) cho bài viết/post trên Website viết bằng Wordpress  Link tham khảo nội dung : https://www.manifera.com/the-strategic-guide-to-technical-debt-in-custom-software-development-a-ceos-survival-manual/   Ngôn ngữ hiển thị 100% bằng tiếng Anh. Không cần đưa tất cả thông tin vào chỉ cần làm 1 ảnh tượng trưng cho bài viết. Đảm bảo có căn lề (margin) 30 pixel xung quanh thiết kế.".
- **15:41**: Continue
- **15:40**: xoá skill và folder gemini_imagegen_skill
- **15:37**: đã làm như không chạy được
- **15:33**: hình đâu ?
- **15:30**: Yêu cầu mới : tạo hình thực tế kích thước 16:9  - có người và ai hoặc code với những hình ảnh thực tế - thumnail  sinh động thu hút (infographic ngang) cho bài viết/post trên Website viết bằng Wordpress  Link tham khảo nội dung : https://www.manifera.com/the-strategic-guide-to-technical-debt-in-custom-software-development-a-ceos-survival-manual/   Ngôn ngữ hiển thị 100% bằng tiếng Anh. Không cần đưa tất cả thông tin vào chỉ cần làm 1 ảnh tượng trưng cho bài viết. Đảm bảo có căn lề (margin) 30 pixel xung quanh thiết kế.".
- **15:28**: thêm 1 folder cho skill này : npx skills add https://github.com/dp-archive/archive --skill gemini-imagegen
- **15:23**: không ổn khi phải format lại rồi, phải thiết kế kích thước 16:9 ban đầu thì layout mới đẹp đúng chuẩn
- **15:21**: Yêu cầu mới : tạo hình thực tế kích thước 16:9  - có người và ai hoặc code với những hình ảnh thực tế - thumnail  sinh động thu hút (infographic ngang) cho bài viết/post trên Website viết bằng Wordpress  Link tham khảo nội dung : https://www.manifera.com/the-strategic-guide-to-technical-debt-in-custom-software-development-a-ceos-survival-manual/   Ngôn ngữ hiển thị 100% bằng tiếng Anh. Không cần đưa tất cả thông tin vào chỉ cần làm 1 ảnh tượng trưng cho bài viết. Đảm bảo có căn lề (margin) 30 pixel xung quanh thiết kế.".
- **15:20**: cần thay đổi thiết kế cho 16:9
- **15:19**: Yêu cầu mới : tạo hình thực tế  - có người và ai hoặc code với những hình ảnh thực tế - thumnail  sinh động thu hút (infographic ngang) cho bài viết/post trên Website viết bằng Wordpress  Link tham khảo nội dung : https://www.manifera.com/the-strategic-guide-to-technical-debt-in-custom-software-development-a-ceos-survival-manual/   Ngôn ngữ hiển thị 100% bằng tiếng Anh. Không cần đưa tất cả thông tin vào chỉ cần làm 1 ảnh tượng trưng cho bài viết. Đảm bảo có căn lề (margin) 30 pixel xung quanh thiết kế.".
- **15:13**: chạy lên hỏi hệ thống máy chủ dùm mình sao giờ bên gemini không phản hồi gì hết
- **14:01**: cám ơn bạn bạn làm rất đúng ý mình
- **14:00**: trong # Long Articles Summary Index chỉ đồng bộ 'No.' với Long Article 'No.' không cần Index những bài blog hay linkedin hay các bài viết khác để số 1 phải tương được với Long Article 1
- **14:00**: Continue
- **13:56**: /goal hãy viết tiếp đến article 600. sau khi hoàn thành hãy nhập thông tin vào # Long Articles Summary Index
- **13:53**: gom các file content_stategy, linkedin,pillar vào folder con 'else'
- **13:51**: hãy gom các file blog và article vào folder con 'blog' còn các file khác giữ nguyên vị trí
- **13:49**: tạo file đầu trên cùng tổng hợp lại các Long Article .md đã tạo với Title, link liên kết file, buyer stage, tóm tắt và ước tính lượt view
- **13:39**: ok push lên github
- **13:17**: n
- **13:16**: cách 2
- **13:15**: có cách nào lưu trực tiếp lên google drivek không ?
- **11:58**: push lên với token : [REDACTED_SECRET]
- **11:54**: push folder launchstudio và manifera lên lại git
- **11:19**: hãy làm các file tổng hợp tương tự như các file của launchstudio : @[/Users/duyle/sickn33/launchstudio/case_studies.md]@[/Users/duyle/sickn33/launchstudio/content_calendar.md]@[/Users/duyle/sickn33/launchstudio/content_inventory.md]@[/Users/duyle/sickn33/launchstudio/content_report.md]@[/Users/duyle/sickn33/launchstudio/decision_content.md]@[/Users/duyle/sickn33/launchstudio/email_sequences.md]@[/Users/duyle/sickn33/launchstudio/implementation_plan.md]@[/Users/duyle/sickn33/launchstudio/walkthrough.md] cho dự án manifera này
- **11:17**: hãy sửa lại các tên theo số thứ tự đứng đầu từ 01- và dếm lên với các tháng còn lại trừ july-2026
- **11:13**: hãy viết tiếp mỗi tháng là 60 bài viết/tháng (nếu tháng nào đã có bài viết chưa đủ thì viết mở rộng tiếp chp đủ 60 bài)
- **11:05**: hãy nghiên cứu chuyên sâu Marketing về manifera.com và lập kế hoạch viết content trong 6 tháng cuối năm 2026 lưu ý các file là md và có cấu trúc Schema(có img để trống) và FAG. (cách làm tương tự như đã làm với LaunchStudio) và tất cả làm bằng tiếng Anh lưu vào folder manifera
- **10:56**: có
- **10:55**: ok hãy hoàn thiện
- **10:53**: càih https://github.com/sickn33/antigravity-awesome-skills.git vào trong này
