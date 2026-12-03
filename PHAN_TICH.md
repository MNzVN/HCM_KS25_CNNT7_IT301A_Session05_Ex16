# Phân tích và thiết kế: xoay vòng lượt ưu tiên

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `rotate_v1(drivers, k)` | `drivers` (`list` các mã/tên tài xế), `k` (`int` số lượt xoay). | `list` **mới** đã xoay sang trái `k` bước; `drivers` gốc giữ nguyên. | - **Bẫy 1 (`k == 0` hoặc `k == n`):** trả về bản sao giống hệt `drivers`.<br>- **Bẫy 2 (`k > n`):** xoay `k % n` bước (ví dụ `n = 5, k = 7` giống `k = 2`).<br>- **Bẫy 3 (`k < 0`):** xoay sang phải `|k|` bước nhờ quy tắc `k % n` của Python (ví dụ `-1 % 5 == 4`).<br>- **Bẫy 4 (`drivers == []` hoặc `len == 1`):** trả về `[]` hoặc bản sao 1 phần tử; không sửa `drivers` gốc. |
| `rotate_v2(drivers, k)` | `drivers` (`list`), `k` (`int`). | `list` **mới** giống hệt kết quả `rotate_v1(drivers, k)`. | Xử lý đồng nhất toàn bộ 5 bẫy như `rotate_v1`, đồng thời đáp ứng **Bẫy 5** (`n = 100.000, k = 99.999`) trong dưới `0,01s`. |
| `next_round_message(drivers, k)` | `drivers` (`list`), `k` (`int`). | Chuỗi `"Sau <k> lượt, tài xế ưu tiên: <người_1>, tiếp theo: <người_2>, <người_3>"`. | - **Hàng rỗng (`[]`):** `"Chưa có tài xế nào trong hàng."`<br>- **Hàng 1 người (`["An"]`):** `"Sau <k> lượt, tài xế ưu tiên: An, tiếp theo: "` (phần tiếp theo để trống).<br>- **Hàng 2 người:** phần tiếp theo chỉ liệt kê 1 người kế tiếp. |

## 2. Giải pháp 1

**Ý tưởng:**
Tạo một bản sao độc lập của `drivers` để bảo vệ danh sách gốc, sau đó rút gọn số bước xoay thực tế bằng `steps = k % n` (giúp xử lý cả trường hợp `k >= n` và `k < 0`). Lặp `steps` lần thao tác lấy người đứng đầu ra bằng `pop(0)` và đưa xuống cuối bằng `append()`.

**Minh họa trên ví dụ ở mục 1:**
Với `drivers = ["An", "Bình", "Chi", "Dũng", "Em"]` ($n = 5$) và `k = 2` (`steps = 2 % 5 = 2`):
* Ban đầu: `["An", "Bình", "Chi", "Dũng", "Em"]`
* Bước 1 (`pop(0)` lấy `"An"`, `append("An")`): `["Bình", "Chi", "Dũng", "Em", "An"]`
* Bước 2 (`pop(0)` lấy `"Bình"`, `append("Bình")`): `["Chi", "Dũng", "Em", "An", "Bình"]`

**Mã giả:**
```text
HÀM rotate_v1(drivers, k):
    n <- độ dài(drivers)
    NẾU n == 0: TRẢ VỀ []
    steps <- k mod n
    result <- sao_chép(drivers)
    LẶP steps LẦN:
        first <- result.pop(0)      // dịch n - 1 tham chiếu sang trái
        result.append(first)
    TRẢ VỀ result