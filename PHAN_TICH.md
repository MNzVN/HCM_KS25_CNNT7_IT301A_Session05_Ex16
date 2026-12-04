# Phân tích và thiết kế: xoay vòng lượt ưu tiên

## 1. Input / Output

Ba hàm nhận `drivers` là một danh sách tài xế và `k` là số lượt xoay nguyên.
Xoay trái `k` lượt nghĩa là phần tử đầu được đưa xuống cuối sau mỗi lượt; `k`
âm tương đương xoay phải. Mọi hàm đều giữ nguyên danh sách đầu vào và các hàm
xoay trả về một `list` mới.

| Hàm | Kết quả | Các trường hợp đặc biệt |
|---|---|---|
| `rotate_v1(drivers, k)` | Danh sách sau khi xoay | Rỗng trả `[]`; `k=0` hoặc `k` là bội của `n` giữ nguyên thứ tự; `k<0` xoay phải |
| `rotate_v2(drivers, k)` | Cùng kết quả với v1 | Dùng modulo nên `k>n` và `k<0` đều được xử lý theo chu kỳ |
| `next_round_message(drivers, k)` | Chuỗi gồm tài xế đầu và tối đa hai tài xế tiếp theo | Hàng rỗng trả thông báo riêng; hàng một người để trống phần “tiếp theo” |

Ví dụ với `[An, Bình, Chi, Dũng, Em]`, `k=2` cho
`[Chi, Dũng, Em, An, Bình]`; `k=-1` cho `[Em, An, Bình, Chi, Dũng]`.

## 2. Giải pháp 1: mô phỏng hàng đợi

Sao chép danh sách rồi lặp `k mod n` lần. Mỗi vòng thực hiện
`pop(0)` và `append`, đúng với nghiệp vụ “tài xế đầu nhận chuyến rồi quay về
cuối hàng”. Cách này dễ quan sát từng bước, nhưng `pop(0)` phải dịch các phần
tử còn lại nên chậm khi hàng lớn.

Mã giả:

```text
result = copy(drivers)
steps = k mod n
lặp steps lần:
    result.append(result.pop(0))
trả result
```

Với ví dụ trên và `k=2`: `[An, Bình, Chi, Dũng, Em]` →
`[Bình, Chi, Dũng, Em, An]` → `[Chi, Dũng, Em, An, Bình]`.

## 3. Giải pháp 2: cắt và ghép lát danh sách

Vị trí bắt đầu của danh sách sau khi xoay là `split = k mod n`. Tách danh sách
tại vị trí đó rồi ghép phần sau với phần trước: `drivers[split:] +
drivers[:split]`. Không cần mô phỏng từng lượt nên thời gian tuyến tính theo
số tài xế; đây là giải pháp được chọn cho `next_round_message`.

Mã giả:

```text
split = k mod n
trả copy(drivers[split:]) + copy(drivers[:split])
```

Với `k=2`, hai phần là `[Chi, Dũng, Em]` và `[An, Bình]`, ghép lại đúng kết
quả yêu cầu.

## 4. Đo thời gian và số thao tác

Đo bằng `timeit`, mỗi lần tạo danh sách số nguyên mới; v1 chạy một lần vì là
giải pháp chậm hơn, v2 lấy trung bình 5 lần. Kết quả phụ thuộc máy và phiên
bản Python, nhưng cho thấy xu hướng rõ ràng.

| Kích thước n | v1 (giây) | v2 (giây) | Tham chiếu v1 | Tham chiếu v2 |
|---:|---:|---:|---:|---:|
| 10.000 | 0,01293 | 0,000220 | khoảng 10.000 lượt dịch | 2 lát cắt, O(n) phần tử |
| 20.000 | 0,09316 | 0,000399 | khoảng 20.000 lượt dịch | 2 lát cắt, O(n) phần tử |
| 40.000 | 0,27125 | 0,000987 | khoảng 40.000 lượt dịch | 2 lát cắt, O(n) phần tử |

Môi trường đo: Python 3.15.2, Windows 11 (10.0.26300-SP0). Với v1, mỗi
`pop(0)` có thể phải dời trung bình O(n) tham chiếu; với v2, mỗi phần tử được
sao chép vào kết quả số lần hằng số.

## 5. So sánh

| Tiêu chí | Giải pháp 1: mô phỏng | Giải pháp 2: lát cắt |
|---|---|---|
| Thời gian | O(n × (k mod n)), xấu nhất O(n²) | O(n) |
| Bộ nhớ phụ | O(n) cho bản sao | O(n) cho các lát cắt và kết quả |
| Kết quả đo | Tăng nhanh khi n tăng | Tăng gần tuyến tính, nhỏ hơn rõ rệt |
| Dễ đọc/bảo trì | Rất trực quan, sát nghiệp vụ | Ngắn gọn, cần hiểu quy tắc lát cắt |
| Phù hợp bài toán | Tốt để minh họa và kiểm chứng | Phù hợp dữ liệu 100.000 tài xế |

Chọn giải pháp 2 cho `next_round_message` vì đáp ứng truy vấn lớn trong thời
gian O(n), vẫn không sửa dữ liệu gốc và xử lý được mọi dấu của `k`. Giải pháp
1 vẫn được giữ lại để đối chiếu hai cách làm và minh họa thao tác hàng đợi.

## 6. Chạy tay với 5 tài xế và k = 7

Vì `7 mod 5 = 2`, cả hai giải pháp đều cho cùng trạng thái cuối.

| Bước | Giải pháp 1: mô phỏng | Giải pháp 2: vị trí cắt |
|---:|---|---|
| 0 | `[An, Bình, Chi, Dũng, Em]` | `split = 0` |
| 1 | `[Bình, Chi, Dũng, Em, An]` | `split = 2` |
| 2 | `[Chi, Dũng, Em, An, Bình]` | Ghép `[Chi, Dũng, Em]` + `[An, Bình]` |
| 3–7 | Lặp thêm 5 lượt, quay lại trạng thái bước 2 | Không cần lặp; dùng modulo |

Số tham chiếu phải dịch: giải pháp 1 thực hiện 7 lần `pop(0)` và 7 lần
`append` nếu mô phỏng trực tiếp; mã cài đặt rút còn 2 lượt nhờ modulo. Giải
pháp 2 đọc/copy các phần tử qua hai lát cắt rồi ghép một lần.
