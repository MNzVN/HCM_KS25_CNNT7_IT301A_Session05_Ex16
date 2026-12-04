"""Các cách xoay vòng hàng tài xế ưu tiên."""


def rotate_v1(drivers, k):
    """Xoay bằng mô phỏng lấy đầu hàng rồi đưa xuống cuối.

    Tạo bản sao nên ``drivers`` không bị thay đổi. Sau khi rút gọn số
    bước theo chu kỳ, độ phức tạp là O(n * (k mod n)) do ``pop(0)``.
    """
    if not drivers:
        return []

    result = list(drivers)
    steps = k % len(result)
    for _ in range(steps):
        result.append(result.pop(0))
    return result


def rotate_v2(drivers, k):
    """Xoay bằng hai lát cắt, không mô phỏng từng lượt.

    Phép modulo xử lý đồng thời k lớn, k bằng 0 và k âm; độ phức tạp
    thời gian và bộ nhớ đều là O(n), đồng thời luôn trả về list mới.
    """
    if not drivers:
        return []

    split = k % len(drivers)
    return list(drivers[split:]) + list(drivers[:split])


def next_round_message(drivers, k):
    """Tạo thông báo lượt kế tiếp bằng lời giải O(n) đã chọn."""
    rotated = rotate_v2(drivers, k)
    if not rotated:
        return "Chưa có tài xế nào trong hàng."

    return (
        f"Sau {k} lượt, tài xế ưu tiên: {rotated[0]}, "
        f"tiếp theo: {', '.join(map(str, rotated[1:3]))}"
    )


if __name__ == "__main__":
    drivers = ["An", "Bình", "Chi", "Dũng", "Em"]
    print(rotate_v2(drivers, 2))
    print(next_round_message(drivers, 2))
    print(next_round_message(drivers, 7))
    print(next_round_message(drivers, -1))
    print(next_round_message([], 3))
    fleet = [f"TX{k}" for k in range(100000)]
    print(next_round_message(fleet, 99999), "| danh sách gốc:", fleet[0])
