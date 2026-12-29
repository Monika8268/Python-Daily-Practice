class Multiplication:
    def __init__(self, number):
        self.number = number
        self.results = []

    def generate_table(self):
        print("\nMultiplication Table")

        for i in range(1, 11):
            result = self.number * i
            self.results.append(result)

            print(self.number, "x", i, "=", result)

    def calculate_total(self):
        total = 0

        for value in self.results:
            total += value

        print("\nTotal of multiplication results:", total)

    def check_even_odd(self):
        for value in self.results:
            if value % 2 == 0:
                print(value, "is Even")
            else:
                print(value, "is Odd")


num = int(input("Enter a number: "))

obj = Multiplication(num)

obj.generate_table()
obj.calculate_total()
obj.check_even_odd()