# Phản biện mã do AI viết: báo cáo khách hàng thân thiết

## 1. Các bộ dữ liệu thử

| Bộ | Dữ liệu (buyers, min_orders) | Kết quả đúng | Kết quả của mã AI | Đúng / Sai | Sau khi sửa (hàm 1 / hàm 2) |
|---|---|---|---|---|---|
| 1 | (["KH01", "KH02", "KH01"], 2) | ['KH01'] | [] | Sai | ['KH01'] / ['KH01'] |
| 2 | (["KH01", "kh01 ", " kh01"], 2) | ['KH01'] | [] | Sai | ['KH01'] / ['KH01'] |
| 3 | (["kh02 ", "kh02 ", "kh02 "], 2) | ['KH02'] | ['kh02 '] | Sai | ['KH02'] / ['KH02'] |
| 4 | (["KH09", "KH09", "KH09", "KH02", "KH02", "KH02"], 2) | ['KH02', 'KH09'] | ['KH09', 'KH02'] | Sai | ['KH02', 'KH09'] / ['KH02', 'KH09'] |
| 5 | (["KH03", "KH01", "kh03 ", "KH02", " kh01", "KH03"], 2) | ['KH01', 'KH03'] | [] | Sai | ['KH01', 'KH03'] / ['KH01', 'KH03'] |
| 6 | (["KH01", "KH02", "KH01"], 1) | ['KH01', 'KH02'] | ['KH01'] | Sai | ['KH01', 'KH02'] / ['KH01', 'KH02'] |

## 2. Các lỗi tìm được

| Lỗi | Bộ dữ liệu làm lộ lỗi | Dòng lệnh gây lỗi | Nguyên nhân |
|---|---|---|---|
| 1 | Bộ 1: (["KH01", "KH02", "KH01"], 2) | `if buyers.count(b) > min_orders and b not in result:` (dòng 10) | Dùng dấu > thay vì >= nên khách có đúng min_orders đơn bị bỏ sót |
| 2 | Bộ 2: (["KH01", "kh01 ", " kh01"], 2) và Bộ 3: (["kh02 ", "kh02 ", "kh02 "], 2) | `for b in buyers:` và `buyers.count(b)` (dòng 9-11) | Không chuẩn hóa (bỏ khoảng trắng, viết hoa) nên các kiểu viết khác nhau của cùng 1 khách bị đếm tách rời, và kết quả trả về chưa được chuẩn hóa |
| 3 | Bộ 4: (["KH09", "KH09", "KH09", "KH02", "KH02", "KH02"], 2) | `return result` (dòng 12) | Trả về result theo thứ tự xuất hiện ban đầu mà không sắp xếp tăng dần theo mã |

### Chạy tay lỗi 1

Bộ dữ liệu nhỏ nhất: buyers = ["KH01", "KH01"], min_orders = 2 (hoặc bộ 1 thêm "KH02").

| Lượt | b | buyers.count(b) | Điều kiện > 2 | result sau lượt |
|---|---|---|---|---|
| 1 | "KH01" | 2 | 2 > 2 (sai) | [] |
| 2 | "KH01" | 2 | 2 > 2 (sai) | [] |

Kết thúc hàm trả về [] trong khi KH01 có đủ 2 đơn, đúng ra phải là ['KH01'].

### Chạy tay lỗi 2

Bộ dữ liệu nhỏ nhất: buyers = ["KH01", "kh01 ", " kh01"], min_orders = 2.

| Lượt | b | buyers.count(b) | Điều kiện > 2 | result sau lượt |
|---|---|---|---|---|
| 1 | "KH01" | 1 | 1 > 2 (sai) | [] |
| 2 | "kh01 " | 1 | 1 > 2 (sai) | [] |
| 3 | " kh01" | 1 | 1 > 2 (sai) | [] |

Kết thúc hàm trả về [] vì không chuẩn hóa nên mỗi chuỗi chỉ đếm được 1 lần, đúng ra cả 3 đều là KH01 nên phải trả về ['KH01']. (Ngoài ra với bộ 3 là ["kh02 ", "kh02 ", "kh02 "], min_orders = 2 thì hàm trả về ['kh02 '] chưa viết hoa và còn dấu cách).

### Chạy tay lỗi 3

Bộ dữ liệu: buyers = ["KH09", "KH09", "KH09", "KH02", "KH02", "KH02"], min_orders = 2.

| Lượt | b | buyers.count(b) | b not in result | result sau lượt |
|---|---|---|---|---|
| 1 | "KH09" | 3 (> 2) | đúng | ['KH09'] |
| 2 | "KH09" | 3 (> 2) | sai | ['KH09'] |
| 3 | "KH09" | 3 (> 2) | sai | ['KH09'] |
| 4 | "KH02" | 3 (> 2) | đúng | ['KH09', 'KH02'] |
| 5 | "KH02" | 3 (> 2) | sai | ['KH09', 'KH02'] |
| 6 | "KH02" | 3 (> 2) | sai | ['KH09', 'KH02'] |

Kết thúc hàm trả về ['KH09', 'KH02'], bị ngược thứ tự mã (đúng phải là ['KH02', 'KH09']).

## 3. Độ phức tạp thật của mã AI

Số lần so sánh của count() với n đơn của n khách khác nhau:
Vòng for chạy n lượt, mỗi lượt gọi buyers.count(b) lại phải duyệt qua toàn bộ n phần tử của buyers để đếm. Tổng cộng count() thực hiện n * n = n^2 lần so sánh.

Số lần so sánh của `in result`:
Với n khách khác nhau thì mỗi khách chỉ có 1 đơn. Nếu min_orders >= 1 và dùng dấu > thì count(b) > min_orders luôn sai nên `b not in result` không chạy (0 lần so sánh). Còn nếu điều kiện count thỏa mãn (ví dụ min_orders = 0 hoặc sau khi sửa thành >= với min_orders = 1), mỗi lượt phải dò qua result đang dài dần từ 0 đến n - 1 phần tử, nên tổng số lần so sánh là 0 + 1 + 2 + ... + (n - 1) = n*(n - 1)/2 lần (cũng là O(n^2)).

Big-O thời gian: O(n^2) ; bộ nhớ phụ: O(n) (vì result có thể chứa tới n phần tử nếu cả n khách đều đủ ngưỡng, chưa kể bản sửa tạo thêm list cleaned dài n). Lời giải thích "O(n), bộ nhớ phụ O(1)" của AI là sai.

Thời gian đo với 50.000 đơn (25.000 khách, mỗi khách 2 đơn): 51.74 giây với mã AI gốc, và 62.69 giây với mã AI sau khi sửa (Python 3.13.9, máy Windows 10).

## 4. Nhật ký giữ – sửa – loại bỏ

| Phần trong mã của AI | Quyết định (giữ / sửa / loại bỏ) | Lý do |
|---|---|---|
| Vòng lặp `for b in buyers` | Sửa | Tạo list mới cleaned đã chuẩn hóa b.strip().upper() rồi duyệt trên cleaned để vừa không sửa list đầu vào, vừa gom đúng các mã viết thường/thừa khoảng trắng |
| `buyers.count(b) > min_orders` | Sửa | Đổi thành cleaned.count(code) >= min_orders vì đề yêu cầu "từ min_orders đơn trở lên" và phải đếm trên mã đã chuẩn hóa |
| `b not in result` và `append` | Giữ | Ở hàm loyal_customers vẫn cần kiểm tra `code not in result` để không thêm trùng mã khách khi lặp lại nhiều đơn (sang giải pháp thứ hai mới bỏ được) |
| Giá trị trả về `result` | Sửa | Phải gọi result.sort() trước khi return để kết quả xếp tăng dần theo mã |
| Lời giải thích "O(n), bộ nhớ phụ O(1)" | Loại bỏ | Sai thực tế: hàm dùng count() trong vòng for nên thời gian là O(n^2), còn list result/cleaned tốn bộ nhớ phụ O(n) |

## 5. Giải pháp thứ hai

Ý tưởng:
Chuẩn hóa toàn bộ mã khách sang một list mới cleaned (không đụng vào list đầu vào buyers), sau đó sắp xếp cleaned tăng dần bằng cleaned.sort(). Khi đã sắp xếp, các đơn của cùng một khách sẽ đứng cạnh nhau và sẵn theo thứ tự mã tăng dần. Ta chỉ cần duyệt cleaned đúng 1 lần, đếm số lượng từng nhóm mã giống nhau liên tiếp; nhóm nào có count >= min_orders thì thêm vào result. Cách này không dùng set, dict hay collections.

Mã giả:
```text
Hàm loyal_customers_fast(buyers, min_orders):
    Nếu buyers rỗng:
        Trả về []

    cleaned = list các phần tử b.strip().upper() từ buyers
    Sắp xếp cleaned tăng dần

    result = []
    current = cleaned[0]
    count = 1

    Với i từ 1 đến len(cleaned) - 1:
        Nếu cleaned[i] == current:
            count = count + 1
        Ngược lại:
            Nếu count >= min_orders:
                Thêm current vào result
            current = cleaned[i]
            count = 1

    Nếu count >= min_orders:
        Thêm current vào result

    Trả về result
```

| Tiêu chí | Mã AI đã sửa | Giải pháp thứ hai |
|---|---|---|
| Thời gian (Big-O) | O(n^2) | O(n log n) |
| Bộ nhớ phụ (Big-O) | O(n) | O(n) |
| Thời gian đo với 50.000 đơn | 62.69 giây | 0.0094 giây (~0.01 giây) |
| Dễ đọc | Ngắn gọn, dễ hiểu ngay | Dài hơn một chút nhưng logic gom nhóm sau khi sắp xếp vẫn rõ ràng |
| Phù hợp với 100 đơn / 50.000 đơn | 100 đơn chạy nhanh; 50.000 đơn quá chậm (hơn 1 phút), không phù hợp | Phù hợp cho cả 100 đơn lẫn 50.000 đơn |

Giải pháp chọn cho báo cáo quý và lý do:
Chọn giải pháp thứ hai (loyal_customers_fast) cho báo cáo quý. Lý do là gian hàng lớn có tới 50.000 đơn mỗi quý và hệ thống chạy cho nhiều gian hàng cùng lúc; giải pháp thứ hai cho kết quả giống hệt, bộ nhớ phụ tương đương O(n), nhưng tốc độ trên 50.000 đơn nhanh hơn hàng nghìn lần (0.0094 giây so với 62.69 giây), tránh làm chậm hay treo hệ thống.
