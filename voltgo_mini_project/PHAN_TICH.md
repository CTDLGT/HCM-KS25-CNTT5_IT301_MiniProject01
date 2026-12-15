# Phân tích và thiết kế VoltGo Station

- **Họ tên** Nguyễn Ngô Quốc Thịnh
- **Lớp** HCM-KS25-CNTT5
- **Tên kho GitHub theo đề** `HCM-KS25-CNTT5_IT301_MiniProject01`
- **Máy đo** Intel Core i7-1355U, Windows (build 26100), Python 3.12.9

## 1. Lựa chọn cấu trúc dữ liệu

| Chức năng | Cấu trúc | Thao tác chính và Big-O | Lý do chọn | Cách khác và chi phí |
|---|---|---|---|---|
| Hàng xe chờ | Hai LinkedQueue có `head`, `tail` | Xếp hoặc lấy đầu O(1), dò biển số O(n) | Mỗi nhóm giữ thứ tự xe đến | `list.pop(0)` dịch các phần tử còn lại |
| Luân phiên ưu tiên/thường | Hai hàng và bộ đếm từ 0 đến 3 | Gọi xe O(1) | Sau ba lượt ưu tiên, gọi một lượt thường nếu có xe đang chờ | Một hàng chung có thể phải quét để chọn nhóm xe |
| Xe rời hàng | Hai danh sách liên kết | Tìm O(n), nối lại liên kết O(1) khi biết node trước | Giữ thứ tự các xe còn lại | Dời phần tử trong mảng có thể tốn O(n) sau khi tìm |
| Lịch và thao tác hoàn tác/làm lại | List lịch và hai stack | Thao tác trên lịch O(n) xấu nhất, thao tác stack O(1) | Stack lấy thao tác gần nhất. Vị trí cũ giúp đặt lại xe đúng lượt | Chép toàn bộ lịch sau mỗi lần chỉnh tốn O(n) bộ nhớ mỗi lần |
| Năm xe vừa gọi | `deque(maxlen=5)` | Thêm và tự bỏ xe cũ nhất O(1) | Giới hạn tự động, hiển thị cũ trước | List cần tự theo dõi và cắt khi đủ năm xe |
| Tính tiền | Danh sách cặp giới hạn và đơn giá | O(b) thời gian, O(b) ngăn xếp với b bậc đã xét | Cùng một hàm tính được bảng giá thay thế | Ghi cứng ba bậc chỉ dùng được cho bảng mặc định |

## 2. Độ phức tạp của các thao tác chính

Với phần Nhóm A, bảng dưới đây mô tả thiết kế theo đề để đối chiếu khi tự cài đặt.

| Phương thức | Big-O xấu nhất | Lý do |
|---|---|---|
| `LinkedQueue.enqueue`, `dequeue`, `peek`, `size` | O(1) | Dùng đầu, cuối và bộ đếm phần tử |
| `LinkedQueue.roi_hang` | O(n) | Có thể phải dò đến cuối hàng |
| `LinkedStack.push`, `pop`, `peek`, `size`, `clear` | O(1) theo mô hình thao tác trên tham chiếu | Chỉ đọc hoặc cập nhật đỉnh và bộ đếm |
| `LichSac.dat_lich`, `LichSac.huy_lich` | O(n) | Dò biển số và có thể dịch phần tử khi hủy |
| `LichSac.hoan_tac` thao tác hủy | O(n) | Chèn vào đúng vị trí cũ có thể dịch phần tử |
| `LichSac.lam_lai` | O(n) | Làm lại thao tác hủy có thể dịch phần tử |
| `TramSac.xe_den`, `roi_hang` | O(n) thời gian, O(1) bộ nhớ phụ | Duyệt hai hàng có tổng cộng n xe |
| `TramSac.goi_xe`, `so_xe_cho` | O(1) | Chọn hàng rồi đọc đầu hàng hoặc bộ đếm |

## 3. Đo hiệu năng

Đã đo riêng hai cột của thư viện chuẩn bằng `timeit(number=1)`. Mỗi cấu trúc được tạo trước khi bấm giờ. Đơn vị là mili giây.

| n | list.pop(0) | LinkedQueue | deque.popleft() |
|---:|---:|:---|---:|
| 20.000 | 863,1 | Chờ cài đặt Nhóm A | 2,0 |
| 40.000 | 3.200,7 | Chờ cài đặt Nhóm A | 3,2 |
| 80.000 | 5.071,7 | Chờ cài đặt Nhóm A | 8,9 |

Mỗi lần n gấp đôi, thời gian của list trong lượt đo này tăng khoảng 3,7 lần rồi 1,6 lần, còn deque tăng khoảng 1,6 lần rồi 2,8 lần. Một lượt đo có thể dao động. Về lý thuyết, lấy cạn list từ đầu tốn O(n²) do dịch dữ liệu mỗi lượt. Deque và hàng liên kết theo thiết kế lấy đầu O(1), nên lấy cạn hàng tốn O(n). VoltGo dùng LinkedQueue cho hai hàng chờ theo yêu cầu tự cài cấu trúc dữ liệu.

Sau khi hoàn thiện Nhóm A, chạy `python -X utf8 main.py` trong `voltgo_station`, chọn **10** rồi **0**. Dùng ba dòng đo thật của menu để cập nhật bảng và nhận xét.

## 4. Phân tích mã do AI sinh

| Hàm | Quyết định | Big-O | Kết quả kiểm chứng |
|---|---|---|---|
| `ai_tong_kwh` | Giữ | O(n) thời gian, O(1) bộ nhớ phụ | kWh 10, 20, 30, 40 cho tổng 100. Danh sách rỗng cho 0. |
| `ai_bo_phien_xong` | Sửa bằng `bo_phien_xong` | Bản gốc O(n²) xấu nhất, bản sửa O(n) | Bản gốc sửa list đầu vào và bỏ sót phiên thứ hai khi có hai phiên xong liền nhau. Bản sửa trả list mới và giữ thứ tự. |
| `ai_dem_luot` | Giữ | O(n²) thời gian xấu nhất, O(n) bộ nhớ | A, B, A, C, B cho A: 2, B: 2, C: 1 theo thứ tự xuất hiện. Mã phù hợp dữ liệu nhỏ và giới hạn tra cứu của đề. |

## 5. Kiểm thử đã chạy

Chạy từ `voltgo_station`. Các kiểm tra riêng được thực hiện bằng đoạn Python truyền vào `python -B -X utf8 -`.

| Lệnh hoặc ca thử | Mong đợi | Thực tế |
|---|---|---|
| `python -B -m pytest -q -p no:cacheprovider test_cong_khai.py` | 9 test đạt khi cả hai nhóm hoàn thiện | 2 đạt, 7 chưa đạt. Năm test vào trực tiếp queue, stack, lịch sạc và hai test tích hợp phụ thuộc các hàm Nhóm A còn là `pass`. |
| Điều phối với hàng giả lập, 5 xe ưu tiên và 2 xe thường | U1, U2, U3, T1, U4, U5, T2. Lịch sử giữ đúng 5 xe cuối | Đạt. Xác nhận thêm pin 19/20, 0/100, từ chối biển số sai, xe trùng, pin -1, 101, 19.5 và thao tác rời hàng. |
| Gọi `tien_sac` với 0, 10, 11, 30, 31, 35, 200 kWh | 0, 35.000, 39.000, 115.000, 119.500, 137.500, 880.000 đồng | Đạt cả 7 ca. Bảng `[(2, 100), (1, 200), (None, 300)]` với 5 kWh cho 1.000 đồng. |
| Gọi `do_goi_het([0, 20, 50])` với hàng giả lập | Ba dòng theo đúng n, mỗi dòng có ba số đo không âm làm tròn 1 chữ số | Đạt kiểm tra định dạng. Bảng mục 3 dùng số đo thư viện chuẩn và chờ cột LinkedQueue thật. |
| Mở `main.py` qua subprocess, thử gọi xe khi rỗng, biển số sai, pin chữ, kWh trống hoặc 201, kWh 35, menu chữ rồi 0 | Báo lỗi đúng, tiếp tục nhận lệnh, in 137.500đ và thoát bình thường | Đạt, mã thoát 0 và stderr rỗng. Cần chạy lại luồng đặt, hủy, hoàn tác và làm lại khi có LichSac hoàn chỉnh. |
| Lọc bốn phiên với trạng thái xong, xong, đang sạc, chờ | Lấy hai phiên cuối theo thứ tự, list đầu vào giữ bốn phiên | Đạt. Danh sách rỗng và danh sách toàn phiên xong đều trả list rỗng. |

## 6. Phần tự làm trước khi nộp

1. Hoàn thiện `ctdl.py`. Chạy tay các trạng thái hàng rỗng, thêm một xe, lấy hết rồi thêm lại. Với thao tác rời hàng, thử xe ở đầu, giữa và cuối.
2. Hoàn thiện `lich_sac.py`. Tự kiểm với lịch A, B, C. Hủy B rồi hoàn tác phải trở lại A, B, C. Làm lại phải cho A, C. Sau khi hoàn tác và đặt D thành công, thao tác làm lại phải hết hiệu lực.
3. Tự viết ít nhất sáu test trong `test_cua_toi.py`. Dùng `assert` và dùng `try/except` khi kiểm ngoại lệ theo đề.
4. Chạy `python -m pytest -q`, chạy chức năng 10 để lấy số đo LinkedQueue và cập nhật nhật ký sau khi tự kiểm chứng.
