class Expressions:
    """
    Fill in one-line expressions (no own functions) to initialize attributes
    self.b .. self.k with specified values.

    Use Python built-in functions, list expressions and list comprehensions,
    but NOT own functions.

    Complete tasks one after another. Once you are done with one task,
    uncomment test cases in test_expressions.py. Remove comments for
      # Test_case_b = Test_case
      # Test_case_c = Test_case
      # Test_case_d = Test_case
      # ...
    Run tests in IDE and in a terminal:
      python tests/expressions/test_expressions.py
      python -m unittest
    """

    default_numbers = [4, 12, 3, 8, 17, 12, 1, 8, 7]

    def __init__(self, _numbers=default_numbers):
        """
        Constructor to initialize member variables.
        """
        self.numbers = _numbers

        # a) initialize with number of numbers: 9
        self.a = len(self.numbers)

        # b) initialize with first three numbers: [4, 12, 3]
        self.b = self.numbers[:3]

        # c) initialize with last three numbers: [1, 8, 7]
        self.c = self.numbers[-3:]

        # d) initialize with last three numbers reverse: [7, 8, 1]
        self.d = self.numbers[-3:][::-1]

        # e) initialize with odd numbers: [3, 17, 1, 7]
        self.e = [n for n in self.numbers if n % 2 != 0]

        # f) initialize with number of odd numbers: 4
        self.f = len(self.e)

        # g) initialize with sum of odd numbers: 28
        self.g = sum(self.e)

        # h) duplicate numbers removed (ascending): [1, 3, 4, 7, 8, 12, 17]
        self.h = sorted(set(self.numbers))

        # i) number of duplicate numbers: 2
        self.i = len(self.numbers) - len(set(self.numbers))

        # j) ascending list of squared numbers with no duplicates:
        # [1, 9, 16, 49, 64, 144, 289]
        self.j = sorted([n ** 2 for n in set(self.numbers)])

        # k) initialize with "ODD_LIST", "EVEN_LIST" or "EMPTY_LIST" depending on length
        self.k = (
            "ODD_LIST"
            if len(self.numbers) % 2 != 0
            else "EVEN_LIST"
            if len(self.numbers) > 0
            else "EMPTY_LIST"
        )

    def print_results(self):
        print(f"\nnumbers: {self.numbers}\n#")
        fmt = {
            "a": (self.a, "number of numbers"),
            "b": (self.b, "first three numbers"),
            "c": (self.c, "last three numbers"),
            "d": (self.d, "last three numbers reverse"),
            "e": (self.e, "odd numbers"),
            "f": (self.f, "number of odd numbers"),
            "g": (self.g, "sum of odd numbers"),
            "h": (self.h, "duplicate numbers removed"),
            "i": (self.i, "number of duplicate numbers"),
            "j": (self.j, "ascending, de-dup (n^2) numbers"),
            "k": (self.k, "length"),
        }
        for k in sorted(fmt.keys()):
            print(f"{k}) {fmt[k][1]}: {fmt[k][0]}")
