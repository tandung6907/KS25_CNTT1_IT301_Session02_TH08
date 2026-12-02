"""Nghiệp vụ kiểm tra mã voucher phát trùng trong một đợt khuyến mãi của Lazada.

Mỗi voucher là một list: [mã voucher, giá trị (nghìn đồng)]. Voucher được phát từ nhiều máy chủ nên một mã có thể bị phát nhiều lần.
"""
import timeit

SAMPLE_VOUCHERS = [
    ["LZ8K2Q1A", 50], ["LZ3M9P0B", 20], ["LZ8K2Q1A", 50], ["LZ7T4R2C", 100],
    ["LZ3M9P0B", 20], ["LZ1X5W6D", 10], ["LZ8K2Q1A", 50],
]
VALUES = (10, 20, 50, 100)


def make_vouchers():
    """Có sẵn. Trả về bản sao lô voucher mẫu."""
    return [v[:] for v in SAMPLE_VOUCHERS]


def make_big_vouchers(n):
    """Có sẵn. Lô giả lập n voucher, khoảng 1% số mã bị phát trùng."""
    return [[f"LZ{(k * 7919) % (n - n // 100):06d}", 10] for k in range(n)]


def issue(vouchers, code_text, value_text):
    """Phát thêm một voucher vào cuối lô (mã trùng vẫn được phát), trả về voucher. Lỗi (lô giữ nguyên):
    "Mã voucher phải có 8 ký tự chữ hoặc số, bắt đầu bằng LZ", "Giá trị phải là 10, 20, 50 hoặc 100 (nghìn đồng)"."""
    # ĐÃ SỬA: chuẩn hóa đầu vào và chỉ thêm voucher khi cả hai trường hợp lệ.
    code = code_text.strip().upper()
    if len(code) != 8 or not code.startswith("LZ") or not code.isascii() or not code.isalnum():
        raise ValueError("Mã voucher phải có 8 ký tự chữ hoặc số, bắt đầu bằng LZ")

    try:
        value = int(value_text.strip())
    except (AttributeError, ValueError):
        raise ValueError("Giá trị phải là 10, 20, 50 hoặc 100 (nghìn đồng)")
    if value not in VALUES:
        raise ValueError("Giá trị phải là 10, 20, 50 hoặc 100 (nghìn đồng)")

    voucher = [code, value]
    vouchers.append(voucher)
    return voucher


def total_value(vouchers):
    """Tổng giá trị lô (nghìn đồng)."""
    # ĐÃ SỬA: cộng giá trị của tất cả voucher trong lô.
    return sum(voucher[1] for voucher in vouchers)


def find_duplicates_v1(vouchers):
    """Giải pháp 1. List bộ (mã, số lần xuất hiện) của các mã xuất hiện từ 2 lần, xếp tăng dần theo mã;
    không làm đổi vouchers."""
    # ĐÃ SỬA: dò từng mã trong toàn bộ lô; tránh đếm lại mã đã xét.
    duplicates = []
    for index, voucher in enumerate(vouchers):
        code = voucher[0]
        already_checked = any(vouchers[previous][0] == code for previous in range(index))
        if already_checked:
            continue

        count = sum(1 for candidate in vouchers if candidate[0] == code)
        if count > 1:
            duplicates.append((code, count))

    return sorted(duplicates)


def find_duplicates_v2(vouchers):
    """Giải pháp 2: cùng đầu ra với giải pháp 1, cách làm khác và nhanh hơn rõ rệt khi lô lớn."""
    # ĐÃ SỬA: đếm một lượt bằng từ điển, sau đó sắp xếp các mã bị trùng.
    counts = {}
    for voucher in vouchers:
        code = voucher[0]
        counts[code] = counts.get(code, 0) + 1

    return sorted((code, count) for code, count in counts.items() if count > 1)


def benchmark(sizes, number=1):
    """Với từng n trong sizes, trên make_big_vouchers(n): đo bằng timeit một lần mỗi giải pháp (ms).
    Trả về list bộ (n, ms giải pháp 1, ms giải pháp 2)."""
    # ĐÃ SỬA: đo riêng mỗi giải pháp trên cùng một lô giả lập.
    rows = []
    for size in sizes:
        vouchers = make_big_vouchers(size)
        v1_seconds = timeit.timeit(lambda: find_duplicates_v1(vouchers), number=number)
        v2_seconds = timeit.timeit(lambda: find_duplicates_v2(vouchers), number=number)
        rows.append((size, v1_seconds * 1000, v2_seconds * 1000))
    return rows
