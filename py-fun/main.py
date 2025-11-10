from src.calculator.calculator import Calculator

def main():
    c1 = Calculator()
    c2 = Calculator()

    print(f' 1: c1.add(1, 2)\t-> {c1.add(1, 2)}')
    print(f' 2: c2.add(8, 3)\t-> {c2.add(8, 3)}')

    examples = [
        ('one', 'four'),
        ('III', 'VIII'),
        ('три', 5),
        ('三', '四'),
        ('ocho', 'nueve'),
    ]
    for a, b in examples:
        print(f' add({a}, {b}) -> {c1.add(a, b)}')

    nums = ['три', 'X', 'ocho', 27, 1092, 32768]
    for n in nums:
        print(f' factorize({n}) -> {c2.factorize(n)}')

if __name__ == "__main__":
    main()
