import math


def find_numbers(numbers):
    last = numbers[-1]
    result = set()

    for num in numbers:
        if math.gcd(num, last) == 1:
            result.add(num)

    return result


def main():
    s = input()
    numbers = list(map(int, s.split()))
    result = find_numbers(numbers)
    print(*result)


if __name__ == "__main__":
    main()