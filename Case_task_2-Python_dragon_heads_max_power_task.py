def max_dragon_power(n: int) -> int:
    """Возвращает максимальную силу стаи драконов при сумме голов n.

    Ограничение: один дракон может иметь от 1 до 7 голов.
    """
    # dp[i] — максимальная сила для i голов
    dp = [0] * (n + 1)

    for heads in range(1, n + 1):
        # Базовый вариант: один дракон со всеми головами (если их <= 7)
        if heads <= 7:
            best = heads
        else:
            best = 0

        # Пробуем отделить одного дракона (от 1 до 7 голов) 
        # и умножить на уже вычисленный максимум для остатка
        for dragon_heads in range(1, min(7, heads) + 1):
            current = dragon_heads * dp[heads - dragon_heads]
            if current > best:
                best = current

        dp[heads] = best

    return dp[n]


def main() -> None:
    try:
        raw_input = input().strip()
        if not raw_input:
            return
        n = int(raw_input)
    except ValueError:
        print("Ошибка: нужно ввести целое число.")
        return

    if not (0 < n < 100):
        print("Ошибка: число N должно удовлетворять условию 0 < N < 100.")
        return

    print(max_dragon_power(n))


if __name__ == "__main__":
    main()
