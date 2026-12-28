"""
Samsung Solve for Tomorrow — Week 1 Practice Exercises
Handbook ref: Challenge 82, p. 83 (Domain 2 – Software Development & Cloud Technologies)
Covers: variables, data types, input/output, and 5 conditional/loop exercises.
"""

# --- Part A: Variables, Data Types & Basic I/O ---
def part_a_unit_converter():
    celsius = float(input("Enter temperature in Celsius: "))
    fahrenheit = (celsius * 9 / 5) + 32
    is_hot = celsius >= 35.0
    print(f"{celsius:.1f} C = {fahrenheit:.1f} F | High-temp alert: {is_hot}")


# --- Exercise 1: Factorial using a for loop ---
def exercise_1_factorial(n):
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


# --- Exercise 2: Count vowels in a string ---
def exercise_2_count_vowels(text):
    vowels = "aeiouAEIOU"
    count = 0
    for ch in text:
        if ch in vowels:
            count += 1
    return count


# --- Exercise 3: Sum of digits using a while loop ---
def exercise_3_sum_of_digits(n):
    total = 0
    temp = abs(n)
    while temp > 0:
        total += temp % 10
        temp //= 10
    return total


# --- Exercise 4: Simple grade calculator from marks list ---
def exercise_4_grade_from_marks(marks):
    if not marks:
        return "No marks"
    avg = sum(marks) / len(marks)
    if avg >= 90:
        grade = "A+"
    elif avg >= 75:
        grade = "A"
    elif avg >= 60:
        grade = "B"
    elif avg >= 40:
        grade = "C"
    else:
        grade = "F"
    return f"avg={avg:.1f}, grade={grade}"


# --- Exercise 5: Right-triangle star pattern ---
def exercise_5_pattern(rows):
    return ["*" * i for i in range(1, rows + 1)]


def run_demo():
    print("Exercise 1 (5!):", exercise_1_factorial(5))
    print("Exercise 2 (vowels in 'Solve for Tomorrow'):", exercise_2_count_vowels("Solve for Tomorrow"))
    print("Exercise 3 (sum of digits 90421):", exercise_3_sum_of_digits(90421))
    print("Exercise 4 ([78, 84, 69, 91]):", exercise_4_grade_from_marks([78, 84, 69, 91]))
    print("Exercise 5 (4 rows):")
    for line in exercise_5_pattern(4):
        print(" ", line)


if __name__ == "__main__":
    run_demo()
    # Uncomment the line below to test interactive I/O:
    # part_a_unit_converter()
