SUPPORTED = ["O(1)", "O(log n)", "O(n)", "O(n log n)", "O(n^2)"]

def halvings(n):
    count = 0
    while n > 1:
        n //= 2
        count += 1
    return count


def normalize(complexity):
    if not isinstance(complexity, str):
        return None

    normalized = "".join(complexity.split())
    if normalized.startswith("o"):
        normalized = "O" + normalized[1:]
    normalized = normalized.replace("N", "n")
    normalized = normalized.replace("²", "^2")

    for supported in SUPPORTED:
        if "".join(supported.split()) == normalized:
            return supported
    return None


def estimate_steps(complexity, n):
    if n <= 0:
        return None

    normalized = normalize(complexity)
    if normalized is None:
        return None

    if normalized == "O(1)":
        steps = 1
    elif normalized == "O(log n)":
        steps = halvings(n)
    elif normalized == "O(n)":
        steps = n
    elif normalized == "O(n log n)":
        steps = n * halvings(n)
    else:
        steps = n * n
    return max(1, steps)

def growth_ratio(complexity, n1, n2):
    steps1 = estimate_steps(complexity, n1)
    steps2 = estimate_steps(complexity, n2)
    if steps1 is None or steps2 is None:
        return None
    return round(steps2 / steps1, 1)

def fits_window(complexity, n, steps_per_second, seconds):
    normalized = normalize(complexity)
    if normalized is None:
        return f"Không hỗ trợ độ phức tạp {complexity.strip()}."
    if n <= 0:
        return "Số lượng dữ liệu phải lớn hơn 0."

    required_steps = estimate_steps(normalized, n)
    allowed_steps = steps_per_second * seconds
    if required_steps <= allowed_steps:
        return (
            f"Kịp: cần khoảng {required_steps} bước, "
            f"khung giờ cho phép {allowed_steps} bước."
        )
    return (
        f"Không kịp: cần khoảng {required_steps} bước, "
        f"vượt {required_steps - allowed_steps} bước."
    )

sample_n = 1_000_000
sample_n_label = f"{sample_n:,}".replace(",", ".")
for complexity in SUPPORTED:
    print(
        f"{complexity:<10} n = {sample_n_label}: "
        f"{estimate_steps(complexity, sample_n)}"
    )

print(
    "Tăng khi n từ 1.000 lên 10.000, O(n^2): "
    f"{growth_ratio('O(n^2)', 1_000, 10_000)}"
)
print(
    "Tăng khi n từ 1.000 lên 10.000, O(log n): "
    f"{growth_ratio('O(log n)', 1_000, 10_000)}"
)
print(f"O(n log n) với n = 1: {estimate_steps('O(n log n)', 1)}")
print(
    fits_window("O(n log n)", 2_000_000, 10_000_000, 7_200)
)
print(fits_window("O(n^2)", 2_000_000, 10_000_000, 7_200))
print(fits_window(" O(2^n) ", 1_000, 10_000_000, 7_200))
print(fits_window("O(n)", 0, 10_000_000, 7_200))
