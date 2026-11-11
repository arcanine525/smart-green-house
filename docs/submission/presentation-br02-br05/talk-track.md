# Phần nói chính — 7 phút, sáu slide

[Trang review](README.md) · Khung user chọn: **6–8 phút**.

Các đoạn dưới là lời thoại để luyện, không phải bản chép bắt buộc. Đồng hồ gồm
khoảng một phút video. Chưa có lượt đọc/thuyết trình thật để xác nhận thời lượng;
nên tự bấm giờ, giữ nhịp giải thích và bớt các câu phụ khi vượt mốc.

Sử dụng số trong **video gốc `4b08`**, không lấy ví dụ correction `5d45`. Hai clip đều
không có audio; người trình bày có thể nói trên clip hoặc dừng ở frame KPI.

## Slide 1 — Hai câu hỏi nghiệp vụ · 00:00–00:30

**Chữ nên có trên slide:**

- BR-02: người vận hành theo dõi tưới/drain, chọn ngày cần kiểm tra.
- BR-05: quản lý theo dõi sản lượng A/B, chọn lần thu cần kiểm tra.
- Dữ liệu → KPI có quality, version và truy nguồn.

**Lời nói:**

> “Phần của em gồm hai yêu cầu. BR-02 trả lời lượng tưới, drain và ngày nào cần
> rà soát. BR-05 trả lời thu được bao nhiêu sản phẩm A/B và lần thu nào có tỷ lệ
> B cao. Hai đầu ra hỗ trợ người vận hành và quản lý chọn chỗ cần điều tra. Em
> sẽ tập trung vào cách chuẩn bị dữ liệu để không tính sai hoặc hiểu sai KPI.”

**Chuyển ý:** “Đầu tiên, dữ liệu nước được ghi theo ngày.”

## Slide 2 — BR-02: dữ liệu và xử lý · 00:30–01:20

**Chữ nên có trên slide:**

- Resources: ngày × khoang/vụ; Irr/Drain, L/m²/ngày.
- Quality riêng từng measure; core revision → water mart → complete publication.
- Cùng context cho UI, CSV và lineage.

**Lời nói:**

> “Nguồn chuẩn là Resources, mỗi dòng là một ngày của một khoang. Irr và Drain
> có quality riêng: nếu drain thiếu thì lượng tưới hợp lệ vẫn được giữ. Pipeline
> Python kiểm ngày, đơn vị và dữ liệu, lưu revision cùng nguồn, rồi tạo typed mart
> trong ClickHouse. App chỉ đọc publication đã kiểm xong, nên không thấy dữ liệu
> nạp dở. Rerun không nhân tổng, còn correction tạo bản mới, giữ nguyên kết quả
> cũ. Không join lượng nước ngày với từng dòng Climate năm phút rồi cộng lại vì
> sẽ làm lượng bị nhân lặp.”

**Nếu thiếu thời gian:** bỏ câu giải thích join, giữ ở Q&A.

## Slide 3 — BR-02: công thức và demo · 01:20–02:50

**Chữ nên có trên slide:**

```text
Tỷ lệ drain = 100 × tổng Drain paired / tổng Irr paired
Fixture: (2+12)/(10+30) = 35%; không phải (20%+40%)/2 = 30%
AGC: Automatoes 02–03/03/2020 → 9,36 / 3,89 L/m² → 41,56%, coverage 2/2
```

**Lời nói trước clip:**

> “Điểm quan trọng là tử và mẫu phải trên cùng các ngày paired hợp lệ. Hai ngày
> tưới 10 và 30, drain 2 và 12 cho tỷ lệ 35%, không phải trung bình hai tỷ lệ ngày 30%.
> Nếu một ngày thiếu drain, tổng tưới observed vẫn có thể giữ ngày đó, nhưng tỷ
> lệ phải bỏ ngày đó khỏi cả tử và mẫu, đồng thời giảm paired coverage.”

**Phát clip khoảng 28 giây:**
[BR-02 MP4](../../../project-submit/demo-videos/clickhouse/br-02/br-02.mp4),
từ **01:16 đến 01:44**. Giải thích hoặc dừng hình ở các điểm:

1. Automatoes, hai ngày 02–03/03, publication gốc.
2. Tưới 9,36; drain 3,89; tỷ lệ 41,56%; paired coverage 100% cho 2/2 ngày.
3. Rule demo có version, bảng tuần chỉ là phần cửa sổ đang chọn.

**Lời nói sau clip:**

> “Sau chọn rule demo 20–40%, ngày 2 cần rà soát; ngày 3 nằm trong dải. Đây không
> phải kết luận tưới sai hay lãng phí 41,56% nước. Basis diện tích là giả định có
> nhãn. Người dùng có thể mở lineage về dòng CSV và xuất đúng dữ liệu đang xem.”

**Chuyển ý:** “Sang thu hoạch, nguồn không còn là lịch ngày đều đặn.”

## Slide 4 — BR-05: grain và cơ cấu A/B · 02:50–03:55

**Chữ nên có trên slide:**

- Production: record thu hoạch, ProdA/ProdB tính bằng kg/m².
- Share B = ΣB/Σ(A+B) trên cùng paired records.
- Cumulative A từ đầu vụ; completeness của snapshot.

**Lời nói:**

> “Production là các lần thu hoạch thưa. Digilog có 23 record, không phải 23 ngày
> có sensor và cũng không phải nguồn bị thiếu vì vụ kéo dài 166 ngày. Hệ thống
> giữ tổng observed riêng của A/B, còn cơ cấu chỉ lấy record đủ cả hai measure.
> Ví dụ hai lần thu 1/0,2 và 2/0 cho share B 6,25% theo khối lượng, không phải 8,33%
> do trung bình các phần trăm. Ngoài tổng của filter, lũy kế A được giữ từ đầu
> vụ đến cuối cửa sổ, không reset khi zoom. Dữ liệu A và completeness này còn
> được BR-04 dùng chung cho mẫu số năng lượng.”

**Nếu bị hỏi lũy kế:** khi chỉ zoom record 2, A cửa sổ 2 nhưng cumulative A 3; đây là
fixture minh họa, không phải hai record AGC đang chiếu.

## Slide 5 — BR-05: demo và tính đầy đủ · 03:55–05:40

**Chữ nên có trên slide:**

```text
Digilog 19/02/2020: A=0,05; B=0,10; total=0,15 kg/m²
Share B = 0,10 / 0,15 ×100 = 66,67%
1record trong filter;23record của snapshot; rule10% là demo
```

**Lời nói trước clip:**

> “Ví dụ thật là Digilog ngày 19 tháng 2. Chúng em chọn một record có tỷ lệB cao để
> minh họa đường đi từ KPI tới dữ liệu gốc. Cần đọc cả khối lượng, thời gian và
> mức đầy đủ, không chỉ phần trăm màu nổi bật.”

**Phát clip khoảng 35 giây:**
[BR-05 MP4](../../../project-submit/demo-videos/clickhouse/br-05/br-05.mp4),
từ **01:14 đến 01:49**. Chỉ vào filter, A/B, paired total, share B, rule và trạng
thái snapshot. Không cần đọc hết nội dung kỹ thuật trên màn hình.

**Lời nói sau clip:**

> “A 0,05 vàB 0,10 cho share B 66,67% trên tổng 0,15 kg/m². Nó vượt ngưỡngdemo 10%, nhưng
> không chứng minh cả vụ chất lượng thấp: toàn vụ Digilog share B khoảng 4,95%.
> Về completeness, Reference có một record ghi năm 2019 ngoài vụ. Project không
> tự sửa thành 2020; record bị quarantine, phần observed hợp lệ vẫn xem được,
> nhưng nguồn giữ incomplete. Ngày không có event chỉ được hiện known zero khi
> snapshot đã được xác nhận đầy đủ; nếu chưa thì unknown.”

**Chuyển ý:** “Hai BR được kiểm bằng đáp án và truy nguồn, không chỉ bằng ảnh dashboard.”

## Slide 6 — Bằng chứng và giới hạn · 05:40–07:00

**Chữ nên có trên slide:**

- Raw/fixture oracle, paired ratios, zero/missing, quarantine và correction.
- Publication/rule/context đi cùng lineage và export.
- Native warm p95: BR-02=108,25 ms; BR-05=99,19 ms, đúng workload đã đo.
- Chưa có user study, causal conclusion hoặc thực nghiệm tiết kiệm/năng suất.

**Lời nói:**

> “Độ đúng được kiểm bằng fixture có đáp án độc lập và đối soát CSV raw với mart,
> service và exports. Các trường hợp khó gồm mẫu số 0, thiếu một measure, record
> ngoài vụ và nạp lại/correction. Bộ walkthrough ClickHouse đã thao tác UI thật;
> hai clip này là bằng chứng luồng, không phải nghiên cứu người dùng. Benchmark
> Automatoes toàn vụ, với 5 warm-upvà 30 mẫu, ghi warm p95 của haiBR khoảng 108 và 99 ms.
> PostgreSQL trong cùng thí nghiệm nhanh hơn, nên em không kết luận ClickHouse
> luôn nhanh hơn hoặc app cold startup dưới 2 giây. Kết quả chính là có thể khai
> thác hai loại dữ liệu khác grain mà vẫn giải thích được tập tính, chất lượng
> và nguồn. Project chưa chứng minh tiết kiệm nước hay nguyên nhân giảm năng suất.”

**Câu chốt:** “BR-02 giúp biết cần kiểm tra ngày tưới nào; BR-05 giúp biết cần
kiểm tra lần thu nào, với bằng chứng về dữ liệu để bảo vệ kết quả.”

## Điều chỉnh khi luyện

- Nếu dưới 6 phút: thêm ví dụ missing paired của BR-02 hoặc Reference audit.
- Nếu vượt 8 phút: bớt phần giải thích join và số benchmark; giữ grain, paired,
  demo, completeness/basis và giới hạn. Không tăng tốc đọc mọi câu để giữ tất cả.
- Dành Q&A riêng cho các câu trong [BR-02](br-02.md#8-câu-hỏi-phản-biện-và-cách-trả-lời)
  và [BR-05](br-05.md#10-câu-hỏi-phản-biện-và-cách-trả-lời).
