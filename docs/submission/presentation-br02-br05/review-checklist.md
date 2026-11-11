# Checklist review trước khi chốt slide

[Trang review](README.md) · [Lời thoại 7 phút](talk-track.md).

## 1. Nội dung đã chuẩn bị/kiểm lại

- [x] Hai BR có stakeholder, mục tiêu, nguồn, grain và output rõ ràng.
- [x] Pipeline mô tả đúng native Python + ClickHouse; không gọi BR-02/05 là Spark streaming.
- [x] Công thức observed/paired, weighted ratio, NULL/zero và scope thời gian đã đối chiếu service.
- [x] Ví dụ AGC đã đọc lại từ raw khớp checksum manifest và JSON export được ghim.
- [x] BR-02:9,36/3,89→41,56%,2/2 ngày, 1 ngày ngoài rule demo đã kiểm.
- [x] BR-05:0,05/0,10→66,67%,1 record trong filter và 23 record trong snapshot đã kiểm.
- [x] Digilog toàn vụ 13,51 A/0,70322 B→4,947647% và Reference ngoài vụ 0,32 đã đọc lại.
- [x] Fixture synthetic dùng làm ví dụ riêng, không đổi nhãn thành dữ liệu AGC.
- [x] Screenshot BR-02 step 7 chưa chọn rule; notes không suy verdict từ ảnh đó.
- [x] Phân biệt publication gốc `4b08` với correction `5d45`; không trộn 9,36/10,36.
- [x] Bảng ISO week khi filter ngắn không được giới thiệu như đủ cả tuần.
- [x] Không nhận UI một khoang đã có leaderboard nhiều khoang hoặc hỗ trợ mọi multiple-harvest-date case.
- [x] Số performance lấy từ benchmark CH/PG cùng workload, có warm/cold và điều kiện đo.
- [x] BR-05 paired được mô tả đúng acceptance flags; không tuyên bố có guard basis giống BR-02.
- [x] Nguồn/clip/exports và phụ lục Q&A đã có link.

Dấu[x] chỉ xác nhận lượt chuẩn bị tài liệu và kiểm lại offline, **không** xác
nhận một lượt UI, DB hoặc đầy đủ AC mới. Kết quả ở [verified-examples.json](verified-examples.json).
Không dựng Docker trong lượt này.

## 2. Những điểm bạn cần review/chốt

- [ ] Luyện một lượt đủ hai BR trong 6–8 phút, ưu tiên target 7 phút.
- [ ] Chốt dùng 6 slide gợi ý hay ghép vào các slide hiện có của nhóm.
- [ ] Chọn đúng hai clip highlight, mở sẵn player offline; không phát hết 6 phút 10 giây video.
- [ ] Thống nhất chỉ dùng số gốc `4b08` trong phần nói chính và đề rõ “basis giả định”.
- [ ] Nói được vì sao BR-02 không dùng mean tỷ lệ, và vì sao ví dụ AGC hai ngày bằng Irr không tự chứng minh điều này.
- [ ] Nói được vì sao BR-05 không dùng 23/166 làm coverage và không đồng nhất 1 record với 23 record.
- [ ] Giải thích được Reference incomplete dù record ngoài vụ đã bị loại khỏi KPI.
- [ ] Quyết định có đưa bảng benchmark lên slide chính hay để dự phòng.
- [ ] Xác nhận cách diễn đạt hạng A/B; tránh tự gọiB là phế phẩm.
- [ ] Điền tên/MSSV và xác nhận đóng góp thực tế khi chốt deck cuối.

## 3. Những việc chưa làm trong lượt chuẩn bị này

- Chưa thay báo cáo/slide PDF 20 trang hiện tại hoặc quay video thuyết trình tổng thể.
- Chưa đo thời gian nói hoặc đánh giá người dùng thật.
- Chưa khởi động/restore app sau lần dọn Docker; demo offline dùng bộ đã nghiệm thu.
- Chưa thêm Rain/counter, điều khiển tưới, causal/yield model, multi-compartment ranking.

## 4. Cách kiểm lại số liệu khi cần

Có Python standard library và locked raw snapshot trên máy thì chạy:

```bash
python3 docs/submission/presentation-br02-br05/verify_examples.py --raw /duong/dan/den/locked-snapshot
```

Snapshot phải có `manifest.json` và đúng ba file Automatoes/Resources,
Digilog/Production, Reference/Production. Script chỉ đọc nguồn và exports đã lưu,
kiểm hash của các file được dùng so với manifest, tính Decimal độc lập và in JSON;
không kết nối DB, không sửa raw hoặc gọi kết quả đó là rerun pipeline.

Đây không phải phép kiểm lại toàn ZIP/toàn warehouse. Nếu muốn nghiệm thu một
publication/live deployment mới, cần các gate và manifest tương ứng trong
[ma trận yêu cầu](../../implementation/requirements-matrix.md).
