// LeetCode Solution: Apply Discount Every N Orders
// Submitted: 2026-11-30T15:18:21.452Z
// Language: Python3

class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.discount = discount
        self.products = products
        self.prices = prices
        self.customers = 0

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.customers += 1
        bill = 0

        for i in range(len(product)):
            j = self.products.index(product[i])
            bill += self.prices[j]*amount[i]
        if self.customers % self.n == 0:
            return bill *(100 - self.discount) / 100
        return float(bill)

# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)