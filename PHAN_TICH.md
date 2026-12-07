# Phân tích và thiết kế: ước lượng thời gian chạy báo cáo đêm

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `normalize(complexity)` | `complexity: str` | Một trong các chuỗi chuẩn trong `SUPPORTED`. | `None` nếu không hỗ trợ, ví dụ `O(n^3)` hoặc `O(2^n)`. |
| `estimate_steps(complexity, n)` | `complexity: str`, `n: int` | Số bước kiểu `int`, luôn ít nhất là `1`. | `None` nếu độ phức tạp không hỗ trợ hoặc `n <= 0`. Khi `n = 1`, các lớp log vẫn trả về ít nhất `1`. |
| `growth_ratio(complexity, n1, n2)` | `complexity: str`, `n1: int`, `n2: int` | Tỉ lệ số bước tại `n2` so với `n1`, làm tròn một chữ số thập phân. | `None` nếu một trong hai lần ước lượng không hợp lệ. |
| `fits_window(complexity, n, steps_per_second, seconds)` | `complexity: str`, `n: int`, `steps_per_second: int`, `seconds: int` | Chuỗi `Kịp: ...` nếu số bước cần không vượt mức cho phép; ngược lại là `Không kịp: ...`. | Báo `Không hỗ trợ độ phức tạp ...` nếu không nhận dạng được chuỗi; báo `Số lượng dữ liệu phải lớn hơn 0.` nếu `n <= 0`. Với chuỗi không hỗ trợ, thông báo giữ nguyên cách viết nhưng bỏ khoảng trắng ở hai đầu. |

## 2. Các bước chuẩn hóa

Hàm thực hiện lần lượt: bỏ mọi khoảng trắng; đổi chữ `o` đầu chuỗi thành `O`; đổi `N` thành `n`; đổi `²` thành `^2`; sau đó đối chiếu với `SUPPORTED` và trả về cách viết chuẩn.

| Cách viết | Sau bước 1: bỏ khoảng trắng | Sau bước 2: `o` đầu thành `O` | Sau bước 3: `N` thành `n` | Sau bước 4: `²` thành `^2` | Kết quả |
|---|---|---|---|---|---|
| `" o(log N) "` | `o(logN)` | `O(logN)` | `O(logn)` | `O(logn)` | `O(log n)` |
| `"O( n log n )"` | `O(nlogn)` | `O(nlogn)` | `O(nlogn)` | `O(nlogn)` | `O(n log n)` |
| `"O(n²)"` | `O(n²)` | `O(n²)` | `O(n²)` | `O(n^2)` | `O(n^2)` |

Khi đối chiếu, hàm bỏ khoảng trắng của các dạng trong `SUPPORTED` để nhận ra dạng viết liền như `O(nlogn)`, nhưng vẫn trả về dạng chuẩn có khoảng trắng là `O(n log n)`.

## 3. Mã giả của `estimate_steps`; vì sao dùng `halvings`

```text
Hàm estimate_steps(complexity, n):
    Nếu n <= 0:
        trả về None

    dạng_chuẩn = normalize(complexity)
    Nếu dạng_chuẩn là None:
        trả về None

    Nếu dạng_chuẩn là O(1):       steps = 1
    Nếu dạng_chuẩn là O(log n):   steps = halvings(n)
    Nếu dạng_chuẩn là O(n):       steps = n
    Nếu dạng_chuẩn là O(n log n): steps = n * halvings(n)
    Nếu dạng_chuẩn là O(n^2):     steps = n * n

    trả về giá trị lớn hơn giữa steps và 1
```

Dùng lại `halvings` giúp đếm đúng số lần chia đôi theo định nghĩa của bài, chỉ dùng số nguyên và tránh sai số có thể có khi tính bằng `math.log`. Quy tắc đếm cũng được đặt ở một chỗ để cả `O(log n)` và `O(n log n)` dùng thống nhất.

## 4. `growth_ratio` của `O(n)` và `O(log n)`

- Với `O(n)`, số bước chính là `n`, nên tỉ lệ tăng bằng `n2 / n1`. Ví dụ tăng dữ liệu từ `1.000` lên `10.000` thì số bước tăng gấp `10` lần.
- Với `O(log n)`, số bước tăng theo số lần chia đôi, xấp xỉ `log2(n)`. Vì logarit tăng chậm, khi `n` tăng từ `1.000` lên `10.000`, số bước chỉ tăng từ `9` lên `13`; tỉ lệ `13 / 9` làm tròn một chữ số là `1.4`.

## 5. Độ phức tạp

| Hàm | Thời gian | Lý do |
|---|---|---|
| `halvings` | `O(log n)` | Mỗi vòng lặp chia `n` cho `2`, nên số vòng tăng theo số lần chia đôi. |
| `estimate_steps` | `O(log n)` | Trường hợp xấu nhất gọi `halvings`; các trường hợp còn lại chỉ cần số phép toán hằng số. |

Ước lượng `O(n^2)` với `n = 2.000.000` vẫn chạy tức thì vì chương trình không thực hiện bốn nghìn tỷ thao tác. Nó chỉ tính `n * n` một lần, cho kết quả chính xác `4.000.000.000.000` bằng số nguyên Python.
