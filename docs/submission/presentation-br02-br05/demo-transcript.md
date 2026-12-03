# Transcript thuyết minh video demo — BR-02 và BR-05

[Quay lại bộ review](README.md) · [Bài nói kết hợp sáu slide](talk-track.md).

**Bản này dùng khi phát trọn hai video demo**, khác với bài nói sáu slide chỉ
chèn hai đoạn video ngắn. Bạn đọc phần trong dấu trích dẫn; các dòng chỉ dẫn
không cần đọc. Xưng hô “em/nhóm em” có thể đổi theo người trình bày.

## Cách dùng và thời lượng

- [Video BR-02: Tưới và drain](../../../project-submit/demo-videos/clickhouse/br-02/br-02.mp4): **02:45,20**, 14 bước.
- [Video BR-05: Thu hoạch A/B](../../../project-submit/demo-videos/clickhouse/br-05/br-05.mp4): **03:25,24**, 15 bước.
- Mốc dưới mỗi BR tính **từ đầu video tương ứng**, làm tròn gần nhất đến giây.
  Nút chọn bước trong [trang phát video](../../../project-submit/demo-videos/clickhouse/index.html)
  dùng mốc chính xác từ metadata. Khi chuyển video, đồng hồ bắt đầu lại từ 00:00.
- Hai video không có audio. Phát ở tốc độ **1×**, nói trên hình; nói xong sớm thì
  chờ thao tác tiếp theo. Có thể tạm dừng 5–8 giây tại mỗi màn hình KPI nếu cần.
- Dự kiến: mở đầu 20 giây + hai video 6 phút 10 giây + chuyển phần 10 giây +
  kết luận 20 giây = **khoảng 7 phút**. Hai lần tạm dừng vẫn nằm trong khung 6–8
  phút. Đây là kế hoạch, **chưa có lượt đọc thật để đo tốc độ/đồng bộ lời nói**.

**Bối cảnh phải giữ:** hai video dùng ClickHouse và publication gốc
`4b08bd51c092465783304f887d766d47`. Chỉ nói “phiên bản dữ liệu được ghim”, không
cần đọc mã dài. Không dùng số tưới 10,36 của bản correction sau này thay cho
**9,36** đang hiện trong video. Bản này không thêm audio hoặc sửa file MP4.

## Mở đầu — trước khi phát BR-02, khoảng 20 giây

> “Em xin trình bày hai chức năng của Smart Greenhouse. BR-02 theo dõi lượng
> nước tưới và nước drain, tức nước thoát ra được ghi nhận. BR-05 theo dõi sản
> lượng thu hoạch loại A và B. Hai video minh họa thao tác trên dữ liệu AGC lịch
> sử, với kho dữ liệu ClickHouse chạy local.”

## Video 1 — BR-02: Tưới và drain

### 00:00–00:06 — Giới thiệu video

*Bắt đầu phát BR-02; đây là phần mở đầu trước thao tác thứ nhất.*

> “Trước hết, em minh họa cách tìm giai đoạn tưới và drain cần rà soát.”

### 00:06–00:14 — Bước 1: Mở màn hình

> “Em chọn màn hình Tưới và drain. Dữ liệu chính đến từ Resources, được ghi
> theo ngày cho từng khoang.”

### 00:14–00:24 — Bước 2: Xác nhận phiên bản dữ liệu

> “Hệ thống ghim một phiên bản dữ liệu đã hoàn tất kiểm tra. Các chỉ số, biểu
> đồ và file xuất đều dùng cùng phiên bản này.”

### 00:24–00:35 — Bước 3: Chọn khoang và vụ

> “Tiếp theo, em chọn khoang Automatoes và vụ tương ứng. Bộ lọc này xác định
> phạm vi phân tích; số liệu không bị cộng lẫn với các khoang khác.”

### 00:35–00:43 — Bước 4: Đọc tổng quan toàn vụ

> “Màn hình hiện tổng tưới, drain và độ phủ. Nhãn diện tích giả định được giữ
> để người xem biết giới hạn dữ liệu.”

### 00:43–00:54 — Bước 5: Khám phá biểu đồ ngày

> “Trên biểu đồ ngày, em có thể di chuột để đọc giá trị và bấm chú giải để
> ẩn hoặc hiện từng chuỗi, giúp quan sát diễn biến rõ hơn.”

### 00:54–01:16 — Bước 6: Lọc hai ngày cụ thể

> “Em thu hẹp từ ngày hai đến ngày ba tháng ba năm hai nghìn không trăm hai
> mươi. Cả hai ngày đều được tính. Tỷ lệ drain chỉ dùng những ngày có đủ tưới
> và drain hợp lệ, gọi là các ngày paired. Vì vậy, dữ liệu thiếu không bị tự
> điền thành số không.”

### 01:16–01:23 — Bước 7: Đối chiếu KPI

*Có thể tạm dừng 5–8 giây tại đây để chỉ lần lượt vào bốn ô KPI.*

> “Tổng tưới là 9,36; drain là 3,89 lít trên mét vuông. Tỷ lệ là 41,56%,
> với độ phủ hai trên hai ngày.”

*Đọc số: “chín phẩy ba sáu”, “ba phẩy tám chín”, “bốn mươi mốt phẩy năm sáu
phần trăm”. Không đọc dấu gạch chéo của đơn vị; đọc “lít trên mét vuông”.*

### 01:23–01:36 — Bước 8: Chọn rule demo

> “Em chọn ngưỡng demo có phiên bản, với tỷ lệ drain từ 20 đến 40 phần trăm.
> Ngưỡng này giúp tìm ngày cần rà soát, chưa phải khuyến cáo tưới đã xác minh.”

### 01:36–01:44 — Bước 9: Xem tổng hợp tuần

> “Tỷ lệ tuần lấy tổng drain chia tổng tưới trên cùng tập ngày. Bảng chỉ gồm
> hai ngày đang lọc.”

### 01:44–01:58 — Bước 10: Chọn ngày xem chi tiết

> “Em chọn ngày ba tháng ba để xem giá trị và chất lượng từng chỉ tiêu.
> Trong hai ngày, ngày hai nằm ngoài ngưỡng demo; ngày ba nằm trong ngưỡng.”

### 01:58–02:06 — Bước 11: Mở lineage

> “Phần truy nguồn cho biết tên CSV, dòng dữ liệu và trạng thái xác minh mã
> kiểm tra của file gốc.”

### 02:06–02:19 — Bước 12: Xuất CSV ngày

> “Em xuất bảng ngày thành CSV. File giữ đúng phạm vi đang xem và phiên bản
> dữ liệu, để có thể đối chiếu lại các con số trên màn hình.”

### 02:19–02:37 — Bước 13: Xuất tuần và JSON

> “Tiếp theo là CSV tổng hợp tuần và JSON có thông tin ngữ cảnh. Nhờ vậy,
> khi chia sẻ kết quả, người nhận biết chỉ số thuộc khoang nào, khoảng ngày
> nào và dùng ngưỡng phiên bản nào.”

### 02:37–02:45 — Bước 14: Kết thúc BR-02

> “BR-02 giúp chọn ngày cần kiểm tra, kèm dữ liệu nguồn; chưa kết luận lượng
> nước cây hấp thu hay mức tiết kiệm.”

## Chuyển sang BR-05 — trước khi phát video thứ hai, khoảng 10 giây

> “Tiếp theo là BR-05. Nếu nước được ghi theo ngày, dữ liệu thu hoạch được
> ghi theo từng lần thu, nên cách tổng hợp cũng khác.”

## Video 2 — BR-05: Thu hoạch A/B

### 00:00–00:08 — Giới thiệu video

*Bắt đầu phát BR-05 và đặt lại mốc thời gian về 00:00.*

> “BR-05 giúp quản lý xem sản lượng từng loại và tìm lần thu có tỷ lệ B cần
> rà soát.”

### 00:08–00:20 — Bước 1: Mở màn hình

> “Em chọn Thu hoạch A/B. Nguồn là Production, với sản lượng hai hạng A và B.
> Loại B không được mặc định là phế phẩm hoặc không bán được.”

### 00:20–00:29 — Bước 2: Xác nhận phiên bản dữ liệu

> “Tương tự BR-02, biểu đồ, bảng chi tiết và file xuất dùng cùng phiên bản
> dữ liệu đã ghim, giúp đối chiếu nhất quán.”

### 00:29–00:41 — Bước 3: Chọn khoang Digilog

> “Em chọn Digilog. Ở phạm vi toàn vụ, sản lượng A là 13,51; B khoảng 0,70
> ki-lô-gam trên mét vuông. Tỷ lệ B khoảng 4,95 phần trăm.”

### 00:41–00:49 — Bước 4: Đọc tổng quan và lũy kế

> “Tổng trong bộ lọc khác với lũy kế từ đầu vụ. Nhãn đầy đủ mô tả snapshot
> dữ liệu đã nhận.”

### 00:49–01:00 — Bước 5: Khám phá biểu đồ

> “Em xem các điểm thu hoạch và đường lũy kế. Ngày không có bản ghi không
> tự động có nghĩa là dữ liệu bị thiếu hoặc sản lượng bằng không.”

### 01:00–01:14 — Bước 6: Chọn ngưỡng demo

> “Em chọn ngưỡng demo 10 phần trăm cho tỷ lệ B. Kết quả vượt ngưỡng là
> gợi ý rà soát theo cấu hình này, chưa phải đánh giá nông học hoặc kết luận
> chất lượng cả vụ.”

### 01:14–01:41 — Bước 7: Lọc ngày có lần thu cụ thể

> “Em lọc riêng ngày mười chín tháng hai năm hai nghìn không trăm hai mươi.
> Cửa sổ này có một bản ghi, còn snapshot Digilog có hai mươi ba bản ghi.
> Hai số đếm nói về hai phạm vi khác nhau. Tỷ lệ B được tính bằng tổng B
> chia tổng A cộng B, chỉ trên các bản ghi có đủ hai giá trị hợp lệ.”

### 01:41–01:49 — Bước 8: Đọc A, B và tỷ lệ

*Có thể tạm dừng 5–8 giây tại đây; chỉ vào A/B, tổng paired, tỷ lệ B và nhãn demo.*

> “A là 0,05; B là 0,10, tổng 0,15 ki-lô-gam trên mét vuông. Tỷ lệ B là
> 66,67 phần trăm, vượt ngưỡng demo.”

*Đọc số: “không phẩy không năm”, “không phẩy một không”, “không phẩy một năm”,
“sáu mươi sáu phẩy sáu bảy phần trăm”. Đây là kết quả của cửa sổ một ngày,
không thay cho tỷ lệ toàn vụ 4,95%.*

### 01:49–02:02 — Bước 9: Đổi mức tổng hợp sang ngày

> “Em chuyển từ từng bản ghi sang ngày. Hệ thống tính lại cơ cấu theo
> khối lượng của ngày và đánh giá ngưỡng ở đúng mức tổng hợp đang chọn.”

### 02:02–02:15 — Bước 10: Xem tổng hợp tuần

> “Ở mức tuần, hệ thống cộng khối lượng trước khi tính tỷ lệ, không lấy
> trung bình các phần trăm. Tuần đang xem cũng chỉ chứa phần giao với cửa
> sổ ngày đã lọc.”

### 02:15–02:30 — Bước 11: Trở lại bản ghi thu hoạch

> “Em quay lại từng bản ghi và chọn lần thu để xem chi tiết. Trạng thái
> chất lượng của A và B được giữ riêng. Nếu một giá trị thiếu, hệ thống
> không tự thay bằng số không.”

### 02:30–02:38 — Bước 12: Truy nguồn

> “Phần truy nguồn chỉ ra CSV và dòng gốc, cùng mã kiểm tra, giúp giải thích
> số liệu đang dùng trong KPI.”

### 02:38–03:05 — Bước 13: Xuất CSV bản ghi và tuần

> “Em xuất CSV chi tiết và bảng tuần để kiểm tra ngoài ứng dụng. Hai file
> giữ cùng phạm vi và phiên bản dữ liệu. Ví dụ này có tỷ lệ B cao nhưng
> tổng khối lượng chỉ 0,15 ki-lô-gam trên mét vuông. Vì vậy cần đọc phần
> trăm cùng sản lượng và phạm vi, không suy thành tỷ lệ của toàn vụ.”

### 03:05–03:17 — Bước 14: Xuất JSON

> “JSON lưu thêm ngữ cảnh, ngưỡng và trạng thái đầy đủ. Nhờ đó, người nhận
> có thể kiểm tra kết quả mà không chỉ dựa vào ảnh chụp một con số.”

### 03:17–03:25 — Bước 15: Kết thúc BR-05

> “BR-05 giúp rà soát sản lượng và cơ cấu A/B, giữ khả năng truy nguồn;
> chưa giải thích nguyên nhân của tỷ lệ cao.”

## Kết luận — sau hai video, khoảng 20 giây

> “Qua hai demo, nhóm em minh họa cách biến dữ liệu khác mức chi tiết thành
> chỉ số có thể kiểm tra: nước theo ngày, thu hoạch theo bản ghi. Kết quả
> đi cùng chất lượng, phiên bản và nguồn. Video là walkthrough tự động bằng
> Playwright trên giao diện thật; chưa phải nghiên cứu người dùng hoặc hệ
> thống điều khiển nhà kính.”

## Nhắc nhanh trước khi tập

| Chữ trên màn hình | Có thể nói bằng tiếng Việt |
|---|---|
| Irrigation / Irr | Lượng nước tưới |
| Drain | Lượng nước thoát ra được ghi nhận |
| Observed | Tổng các giá trị hợp lệ ghi nhận được của từng chỉ tiêu |
| Paired, BR-02 | Các ngày có đủ cặp tưới và drain dùng được để tính tỷ lệ |
| Paired, BR-05 | Các bản ghi có đủ A và B được chấp nhận để tính cơ cấu |
| Coverage | Độ phủ ngày có cặp hợp lệ trong cửa sổ của BR-02 |
| Completeness | Trạng thái đầy đủ của snapshot theo hợp đồng dữ liệu |
| Publication | Phiên bản dữ liệu đã kiểm và công bố cho truy vấn |
| Lineage | Truy nguồn về file và dòng dữ liệu |
| Rule / profile | Bộ ngưỡng có phiên bản; trong hai video là ngưỡng demo |

Đừng giải thích “paired” giống hệt “đầy đủ toàn bộ nguồn”. Coverage 100% của
BR-02 là **2/2 ngày đang chọn**, không phải cả tuần. Snapshot complete của
BR-05 không chứng minh mọi lần thu ngoài thực tế đều được ghi nhận.

Không chèn ví dụ Reference/quarantine, fixture 35% hoặc benchmark vào lúc video
đang thao tác Digilog/Automatoes: các nội dung đó có trong tài liệu chi tiết
nhưng không được trình diễn ở các đoạn này. Nếu cần, trình bày riêng sau khi
dừng video hoặc khi trả lời câu hỏi.

## Nguồn và phạm vi đối chiếu

Soạn ngày **03/12/2026**, dựa trên bộ video đã nghiệm thu và
[các ví dụ đã kiểm](verified-examples.json). Đã đối chiếu lại SHA-256 hai MP4
với metadata; không ghi hình lại, không chạy lại DB/UI và không thêm giọng đọc.

- [Metadata BR-02: thời điểm 14 bước, KPI và checksum](../../../project-submit/demo-videos/clickhouse/br-02/result.json).
- [Metadata BR-05: thời điểm 15 bước, KPI và checksum](../../../project-submit/demo-videos/clickhouse/br-05/result.json).
- [Giải thích công thức/giới hạn BR-02](br-02.md).
- [Giải thích công thức/giới hạn BR-05](br-05.md).

Bản transcript là tài liệu luyện nói bổ sung; chưa thay deck/report PDF hoặc
kịch bản 24 phút của toàn nhóm. Muốn khớp lời ở từng giây cần tự đọc thử một lượt,
đặc biệt tại các đoạn đọc số, rồi chỉnh nhịp hoặc tạm dừng video.
