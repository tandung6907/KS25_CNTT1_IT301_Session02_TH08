# Phân tích và thiết kế: kiểm tra voucher Lazada

## 1. Input / Output

| Chức năng | Dữ liệu nhập | Kết quả / trường hợp thường | Trường hợp lỗi |
|---|---|---|---|
| 1. Xem lô | Chọn xem toàn bộ hoặc k voucher gần nhất; k là số nguyên dương | Toàn bộ: in từng voucher và tổng số lượng, giá trị. Xem gần nhất: in tối đa k voucher, mới nhất trước | Lô rỗng: `Lô voucher đang trống.`; k không hợp lệ: `Lỗi: Số voucher phải là số nguyên dương`; menu phụ sai: `Lựa chọn không hợp lệ.` |
| 2. Phát voucher | Mã và giá trị (nghìn đồng) | Chuẩn hóa mã thành chữ hoa, thêm vào cuối lô; mã trùng vẫn được thêm | Mã sai: `Lỗi: Mã voucher phải có 8 ký tự chữ hoặc số, bắt đầu bằng LZ`; giá trị sai: `Lỗi: Giá trị phải là 10, 20, 50 hoặc 100 (nghìn đồng)` |
| 3. Kiểm tra trùng | Chọn giải pháp 1 hoặc 2 | In mỗi mã trùng một lần, kèm số lần, theo thứ tự tăng dần | Không có mã trùng: `Không có mã trùng.`; menu phụ sai: `Lựa chọn không hợp lệ.` |
| 4. Đo hai giải pháp | Không có | In thời gian chạy (ms) tại n = 1.000, 2.000, 4.000 | — |
| 5. Thoát | Chọn 5 | In `Đã khóa lô voucher. Tạm biệt!` | Menu chính sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Tạo lô voucher mẫu, lặp menu chính đến khi người dùng chọn thoát.
2. Xem lô: kiểm tra lựa chọn; nếu xem gần nhất thì xác nhận k hợp lệ; in dữ liệu và tổng khi xem toàn bộ.
3. Phát voucher: kiểm tra mã và giá trị; chỉ thêm vào lô khi cả hai hợp lệ.
4. Kiểm tra trùng: gọi giải pháp được chọn, in các mã trùng hoặc thông báo không có.
5. Đo thời gian: tạo lô giả lập cho từng n, dùng `timeit` đo riêng hai giải pháp.
6. Lựa chọn không hợp lệ chỉ in thông báo và quay lại menu, không làm dừng chương trình.

## 3. Hai giải pháp tìm mã trùng

### Giải pháp 1

- Ý tưởng: với từng mã chưa xét, duyệt cả lô để đếm số lần; chỉ lưu mã có số lần lớn hơn 1.
- Minh họa lô mẫu: `LZ8K2Q1A` ở vị trí 1, 3, 7 → 3 lần; `LZ3M9P0B` ở vị trí 2, 5 → 2 lần; các mã còn lại chỉ 1 lần.
- Mã giả:

```text
kết quả = []
duyệt từng voucher tại vị trí i:
    nếu mã đã xuất hiện trước i: bỏ qua
    đếm số voucher có cùng mã trong cả lô
    nếu số lần > 1: thêm (mã, số lần) vào kết quả
sắp xếp kết quả theo mã và trả về
```

### Giải pháp 2

- Ý tưởng: dùng từ điển để đếm số lần xuất hiện của từng mã trong một lượt, sau đó lọc và sắp xếp mã trùng.
- Minh họa lô mẫu: từ điển có `LZ8K2Q1A: 3`, `LZ3M9P0B: 2`; các mã khác có số đếm 1.
- Mã giả:

```text
đếm = {}
duyệt từng voucher:
    tăng đếm[mã] lên 1
kết quả = các (mã, số lần) có số lần > 1
sắp xếp kết quả theo mã và trả về
```

## 4. So sánh

Gọi n là số voucher, u là số mã khác nhau, d là số mã trùng.

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Tốc độ (Big-O, số đo) | O(n²); 1.000 voucher đo được 58,5 ms | O(n + u log u); 1.000 voucher đo được 0,1 ms |
| Bộ nhớ phụ | O(d) cho kết quả | O(u) cho từ điển đếm và kết quả |
| Độ dễ đọc | Dễ hiểu cách dò và đếm trực tiếp | Dễ hiểu; cần biết cách dùng từ điển |
| Dễ bảo trì | Cách làm đơn giản nhưng chậm khi lô lớn | Dễ thay đổi, mở rộng; đếm và lọc rõ ràng |
| Phù hợp lô 200.000 mã | Không phù hợp vì số phép so sánh tăng theo bình phương | Phù hợp; xử lý tuyến tính gần đúng và đạt giới hạn 2 giây |

Phiên bản Python, máy đo: Python 3.14.6, Windows (máy hiện tại).

| n | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---|---:|---:|
| 1.000 | 58,5 | 0,1 |
| 2.000 | 243,8 | 0,3 |
| 4.000 | 951,8 | 0,6 |

Lựa chọn và lý do: chọn giải pháp 2 cho lô thực tế 200.000 voucher. Giải pháp 1 tăng thời gian gần bốn lần khi n tăng gấp đôi; giải pháp 2 nhanh hơn rõ rệt và đã được kiểm tra xử lý 200.000 voucher trong giới hạn 2 giây. Cả hai giải pháp đều trả kết quả cùng thứ tự và không làm thay đổi lô.
