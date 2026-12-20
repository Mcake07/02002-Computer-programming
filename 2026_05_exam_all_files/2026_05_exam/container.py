class Container:

    def __init__(self,capacity):
        self.capacity = capacity
        self.filled = 0

    def fill(self,amount):
        if self.filled + amount < self.capacity:
            self.filled += amount
            return amount
        else:
            temp = self.filled
            self.filled = self.capacity
            return self.capacity - temp

    def remove(self,amount):
        if amount <= self.filled:
            self.filled -= amount
            return amount
        else:
            temp = self.filled
            self.filled = 0
            return temp

    def __str__(self):
        return f'Container: {self.filled}/{self.capacity}'