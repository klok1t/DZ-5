def find_letters(first, second):
    return first ^ second


def main():
    n = int(input())
    first = set()
    second = set()

    for _ in range(n):
        first.update(input().split())
        second.update(input().split())

    result = find_letters(first, second)
    print(*result)


if __name__ == "__main__":
    main()