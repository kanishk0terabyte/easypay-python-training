
def calculate_percentage(part: float, total: float) -> float:
    if total == 0:
        raise ValueError("Total cannot be zero.")
    return round((part / total) * 100, 2)


def calculate_increment(salary: float, percent: float) -> float:
    if salary < 0 or percent < 0:
        raise ValueError("Salary and percentage must be non-negative.")
    return round(salary + (salary * percent / 100), 2)


def calculate_average(numbers: list[float]) -> float:
    if not numbers:
        raise ValueError("List cannot be empty.")
    return round(sum(numbers) / len(numbers), 2)


if __name__ == "__main__":
    print("direct test of math_ops ")
    print("increment:", calculate_increment(50000, 10))
