# Nhật ký dùng AI cho VoltGo Station

## 1. Cuộc trò chuyện

| Công cụ | Link chia sẻ | Phạm vi hỗ trợ |
|---|---|---|
| Codex | Thêm link chia sẻ cuộc trò chuyện này trước khi nộp | FR-05 đến FR-11, các ca kiểm thử Nhóm B và ghi kết quả chạy |

## 2. Giữ, sửa, loại bỏ

| Hàm | Quyết định | Dữ liệu thử và kết quả | Lý do |
|---|---|---|---|
| `ai_tong_kwh` | Giữ | 10, 20, 30, 40 kWh cho tổng 100. List rỗng cho 0. | Một lượt duyệt, O(n). |
| `ai_bo_phien_xong` | Sửa trong `bo_phien_xong` | Với trạng thái xong, xong, đang sạc, chờ, bản gốc giữ sót phiên xong thứ hai và sửa đầu vào. Bản sửa lấy đúng hai phiên cuối và giữ đầu vào đủ bốn phiên. | Duyệt và xóa trên cùng một list làm vị trí phần tử dịch sang trái. |
| `ai_dem_luot` | Giữ | A, B, A, C, B cho `[("A", 2), ("B", 2), ("C", 1)]`. | Khớp thứ tự và số đếm. O(n²) trong trường hợp xấu nhất. |

## 3. Trường hợp phát hiện lỗi và cách sửa

Khi xóa phiên đầu tiên khỏi list nguồn, phiên xong kế tiếp dịch về vị trí vừa xóa. Vòng lặp chuyển sang vị trí sau nên bỏ sót phiên đó. Hàm mới duyệt danh sách nguồn một lần và tạo danh sách kết quả riêng. Hai phiên 30 và 40 kWh còn lại giữ đúng thứ tự, còn list nguồn vẫn có đủ bốn phiên. Với list rỗng và list toàn phiên xong, hàm trả list rỗng.
