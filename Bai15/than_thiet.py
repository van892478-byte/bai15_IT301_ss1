"""Báo cáo khách hàng thân thiết của gian hàng Shopee. Hàm loyal_customers do trợ lý AI viết."""


def loyal_customers(buyers, min_orders):
    """Trả về list mã khách có từ min_orders đơn trở lên, xếp tăng dần theo mã."""
    # Chuẩn hóa sang list mới để không sửa list đầu vào.
    # Độ phức tạp thật: O(n^2) do count() và kiểm tra "in result", bộ nhớ phụ O(n).
    cleaned = [b.strip().upper() for b in buyers]
    result = []
    for code in cleaned:
        if cleaned.count(code) >= min_orders and code not in result:
            result.append(code)
    result.sort()
    return result


def loyal_customers_fast(buyers, min_orders):
    """Giải pháp thứ hai do bạn đề xuất: cùng kết quả với loyal_customers nhưng nhanh hơn khi danh sách dài."""
    if not buyers:
        return []

    # Chuẩn hóa sang list mới rồi sắp xếp để các đơn cùng khách đứng cạnh nhau: O(n log n)
    cleaned = [b.strip().upper() for b in buyers]
    cleaned.sort()

    result = []
    current = cleaned[0]
    count = 1

    # Duyệt mảng đã sắp xếp đúng 1 lần để đếm: O(n)
    for i in range(1, len(cleaned)):
        if cleaned[i] == current:
            count += 1
        else:
            if count >= min_orders:
                result.append(current)
            current = cleaned[i]
            count = 1

    if count >= min_orders:
        result.append(current)

    return result


if __name__ == "__main__":
    test_cases = [
        (["KH01", "KH02", "KH01"], 2),
        (["KH01", "kh01 ", " kh01"], 2),
        (["kh02 ", "kh02 ", "kh02 "], 2),
        (["KH09", "KH09", "KH09", "KH02", "KH02", "KH02"], 2),
        (["KH03", "KH01", "kh03 ", "KH02", " kh01", "KH03"], 2),
        (["KH01", "KH02", "KH01"], 1),
    ]
    for idx, (buyers, min_orders) in enumerate(test_cases, 1):
        res_1 = loyal_customers(buyers, min_orders)
        res_2 = loyal_customers_fast(buyers, min_orders)
        print(f"Bộ {idx} (ngưỡng {min_orders}): hàm 1 = {res_1} | hàm 2 = {res_2}")
