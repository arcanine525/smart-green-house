# Review presentation — BR-02 và BR-05

Chuẩn bị ngày **12/11/2026**, theo source commit `b0ea57e` và bộ video ClickHouse
đã nghiệm thu. Đây là tài liệu để review nội dung và luyện trình bày; chưa thay
báo cáo PDF, slide PDF hoặc kịch bản 24 phút của toàn nhóm.

Theo lựa chọn của bạn: **6–8 phút cho hai BR**. Bản chính nhắm **7 phút**,
có cách rút còn 6 phút hoặc thêm phần dự phòng lên 8 phút. Thời lượng là kế hoạch,
chưa đo bằng một lượt trình bày có người nói.

| Đọc để làm gì? | Tài liệu |
|---|---|
| Luyện phần nói 7 phút và nội dung sáu slide | [Talk track có mốc thời gian](talk-track.md) |
| Thuyết minh khi phát trọn hai video, khoảng 7 phút | [Transcript từng bước BR-02 và BR-05](demo-transcript.md) |
| Hiểu và trình bày lượng tưới/drain | [BR-02: nội dung, công thức, demo, phản biện](br-02.md) |
| Hiểu và trình bày thu hoạch A/B | [BR-05: nội dung, công thức, demo, phản biện](br-05.md) |
| Chốt nội dung trước khi sửa deck | [Checklist review](review-checklist.md) |
| Xem số liệu đã kiểm độc lập từ raw và exports | [Verified examples](verified-examples.json) |

## 1. Thông điệp chung của phần trình bày

> BR-02 giúp người vận hành biết nước tưới và drain diễn biến thế nào; BR-05 giúp
> quản lý biết thu được bao nhiêu sản phẩm A/B. Giá trị của Data Engineering là
> đưa dữ liệu khác grain thành các chỉ số có đúng tập tính, chất lượng, phiên bản
> và truy nguồn, để người dùng chọn giai đoạn cần kiểm tra.

Hai BR không chứng minh lượng cây hấp thu, tiết kiệm nước, nguyên nhân suy giảm
năng suất hoặc lợi nhuận. Đừng kết luận tưới/drain trong một ngày trực tiếp tạo
ra lượng quả thu trong chính ngày đó.

## 2. Khung sáu slide cho phần 7 phút

| Slide | Thời gian | Nội dung nên hiện trên slide | Điều cần nói |
|---|---|---|---|
| 1. Hai quyết định của người dùng | 00:00–00:30 | Người vận hành tưới; quản lý sản xuất; hai câu hỏi BR | Mục tiêu là tìm giai đoạn cần kiểm tra, không tự điều khiển nhà kính |
| 2. BR-02: từ nguồn đến dữ liệu dùng được | 00:30–01:20 | Resources theo ngày; quality từng measure; core → water mart → service/UI | Vì sao grain, paired days và basis quan trọng hơn một phép SUM đơn giản |
| 3. BR-02: công thức và demo | 01:20–02:50 | Fixture 35% khác 30%; ví dụ AGC 9,36/3,89 → 41,56%; coverage | Chèn khoảng 30 giây video, chỉ rõ ngày, đơn vị và version |
| 4. BR-05: dữ liệu sự kiện và KPI | 02:50–03:55 | Production theo lần thu; observed/paired; share B; lũy kế | Không dùng số ngày có lần thu làm coverage; không lấy trung bình tỷ lệ từng lần |
| 5. BR-05: tìm lần thu cần rà soát | 03:55–05:40 | Digilog 19/02: 0,05/0,10 → 66,67%; rule demo 10%; Reference incomplete | Chèn khoảng 35 giây video; phân biệt một record, toàn vụ và completeness |
| 6. Bằng chứng và giới hạn | 05:40–07:00 | Raw/fixture oracle; export/lineage; warm p95; giới hạn | Đọc đúng engine/workload, nhãn giả định và phạm vi nghiệm thu |

Các slide này là **nội dung gợi ý cho phần của bạn**, không phải sáu trang mới đã
được chèn vào deck 20 trang hiện tại. Tránh chiếu một trang toàn thuật ngữ hoặc
đọc mọi mục trong hai tài liệu chi tiết.

## 3. Chốt bối cảnh demo trước khi nói số

**Khuyến nghị cho buổi review: dùng hai video đã lưu, cùng publication gốc.**

| Bối cảnh | Publication | Cửa sổ Automatoes 02–03/03/2020 |
|---|---|---|
| Bộ video đã nghiệm thu, số liệu dùng chính trong tài liệu này | `4b08bd51c092465783304f887d766d47` | Irr 9,36; drain 3,89 L/m²; tỷ lệ 41,56% |
| Bản sau correction diễn tập, trước khi Docker được dọn | `5d455686a06649e789908b9708a9d436` | Irr 10,36; drain 3,89; tỷ lệ 37,55% |

Correction `cutover-resource-20261107` cộng **1 L/m² Irr ngày 02/03**. Raw không
đổi. Không ghép số của hai publication lên cùng một phép tính, và không nói số
10,36 là quan sát AGC gốc. BR-05 không đổi vì correction này chỉ sửa Irr.

Docker của project đã được dọn theo yêu cầu trước đó; lượt chuẩn bị này **không
khởi động app hoặc chạy lại pipeline**. Video/ảnh/export vẫn đọc được offline.
Muốn demo live cần chuẩn bị lại images và dựng/restore một môi trường riêng,
kiểm publication thực tế rồi mới dùng số trên slide. URL trong handoff cũ không
phải bằng chứng app đang chạy.

- [Trang xem bảy video](../../../project-submit/demo-videos/clickhouse/index.html).
- [MP4 BR-02](../../../project-submit/demo-videos/clickhouse/br-02/br-02.mp4).
- [MP4 BR-05](../../../project-submit/demo-videos/clickhouse/br-05/br-05.mp4).
- [Cutover và nguồn correction](../../evaluation/clickhouse-cutover.md).

## 4. So sánh hai BR để giải thích thiết kế

| Điểm | BR-02 | BR-05 |
|---|---|---|
| Người dùng | Người vận hành tưới | Quản lý sản xuất/trang trại |
| Nguồn chuẩn | Resources.csv | Production.csv |
| Grain nghiệp vụ | Một ngày/khoang/vụ | Một record thu hoạch/khoang/vụ |
| Đơn vị nguồn | L/m²/ngày | kg/m²/lần thu |
| Mẫu số của tỷ lệ | Tổng Irr trên cùng paired days | Tổng A+B trên cùng paired records |
| Độ đầy đủ | Calendar expected days, coverage riêng và paired | File/parse/conflict/unresolved/measure completeness của snapshot |
| Ngày không có dòng | Unknown/missing resource day | Chỉ known zero khi snapshot complete; còn lại unknown |
| Lũy kế | Tổng lượng trong cửa sổ yêu cầu | Có tổng cửa sổ và lũy kế từ đầu vụ, nhãn tách biệt |
| Liên hệ với BR khác | Bối cảnh cho EC/pH, không tự suy nhân quả | Accepted A và completeness dùng chung cho BR-04 |

**Điểm dễ bị hỏi:** cùng là tỷ lệ nhưng hai BR cần hai tập paired khác nhau;
độ đầy đủ của chuỗi ngày và độ đầy đủ của sự kiện thưa không thể dùng một công
thức coverage chung.

## 5. Bằng chứng nên trình bày, không cần đọc hết số test

1. **Đúng số:** hai ví dụ AGC khớp raw, CSV và JSON cùng publication; fixture có
   đáp án độc lập kiểm weighted ratio, missing, zero, quarantine và lũy kế.
2. **Đúng luồng:** video Playwright thao tác UI thật, chọn ngày/rule, mở lineage,
   xuất file; không có nghiên cứu người dùng hoặc chứng minh hiệu quả canh tác.
3. **Đúng version:** core revision, publication và config/rule đi cùng export;
   rerun/correction không thay đổi dữ liệu của pin cũ.
4. **Hiệu năng có phạm vi:** benchmark engine dùng Automatoes toàn vụ, 5 warm-up
   và 30 mẫu/BR, mỗi DB 1 CPU/2 GiB. Native warm p95 BR-02 **108,25 ms**, BR-05
   **99,19 ms**; PostgreSQL lần lượt **11,53 ms** và **5,18 ms**. Đây là service
   query warm trên workload đã đo, không phải cold startup hay toàn bộ thời gian UI.

[Full parity](../../evaluation/clickhouse-parity.md) ·
[Benchmark engine](../../evaluation/clickhouse-performance.md) ·
[Walkthrough acceptance](../../evaluation/assets/clickhouse-walkthrough/README.md).

Các báo cáo BR-02/05 ban đầu chứa số đo PostgreSQL và ghi chú giai đoạn cũ; không
lấy số đó giới thiệu như kết quả ClickHouse hoặc nói BR-04 vẫn chưa triển khai.

## 6. Điều chỉnh trong khung 6–8 phút

- **6 phút:** bỏ ví dụ partial chi tiết trên sân khấu, chỉ nói một câu về paired
  set; rút phần benchmark xuống một câu; dùng hai clip khoảng 25 giây mỗi BR.
- **7 phút:** theo [talk track](talk-track.md), hai clip khoảng 28 và 35 giây.
- **8 phút:** thêm 30 giây về Reference incomplete và 30 giây đối chiếu tử/mẫu khi
  thiếu một measure. Nếu cần Q&A thì dành riêng, không mặc định đã cộng vào 8 phút.

Fixture chi tiết, upstream duplicate-date limitation và các câu hỏi phản biện
được giữ trong hai tài liệu BR. Giữ nguyên nhãn chất lượng, giả định và version
khi rút ngắn lời nói.

## 7. Từ điển ngắn khi luyện nói

| Thuật ngữ | Có thể nói bằng tiếng Việt |
|---|---|
| Grain | Một hàng dữ liệu đại diện cho cái gì: ngày hay lần thu |
| Observed | Tổng từ các giá trị dùng được của riêng measure đó |
| Paired | Cùng tập ngày/record hợp lệ cho cả tử và mẫu |
| Basis | Cơ sở đo/chuẩn hóa, gồm diện tích và trạng thái giả định/xác minh |
| Coverage | Mức đủ ngày kỳ vọng của chuỗi ngày; không áp nguyên xi cho harvest |
| Completeness | Mức đầy đủ của nguồn/snapshot theo file, parse, issues và measure |
| Revision | Phiên bản một bản ghi, có thể thay đổi qua correction được audit |
| Publication | Bộ dữ liệu đã kiểm và công bố, được ghim cho cùng một kết quả |
| Lineage | Đường truy từ chỉ số về record, file/dòng nguồn và versions |
| Quarantine | Giữ record chưa dùng cho KPI, kèm lý do để điều tra |

Không cần đọc toàn bộ thuật ngữ trên slide; dùng một câu Việt ngắn trước khi
chuyển sang tên field/service khi bị hỏi kỹ thuật.
