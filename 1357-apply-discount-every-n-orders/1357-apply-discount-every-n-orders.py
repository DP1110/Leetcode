class Cashier:

    def __init__(self, n, discount, products, prices):
        self.n = n
        self.d = discount
        self.cnt = 0
        self.price = {}
        for i in range(len(products)):
            self.price[products[i]] = prices[i]

    def getBill(self, product, amount):
        self.cnt += 1
        bill = 0
        for i in range(len(product)):
            bill += amount[i] * self.price[product[i]]
        if self.cnt % self.n == 0:
            return bill * (100 - self.d) / 100.0
        return float(bill)