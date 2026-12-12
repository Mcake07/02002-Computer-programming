class Suitcase:
    def __init__(self, weight_limit):
        self.weight_limit = weight_limit
        self.items = []
        self.weight = 0
    def pack_item(self, item, weight):
        if self.weight + weight <= self.weight_limit: 
            self.weight += weight
            self.items.append(item)
            return True
        else: return False
    def __add__(self,other):
        combined = Suitcase(self.weight_limit + other.weight_limit)
        combined.weight = self.weight + other.weight
        combined.items = self.items + other.items
        return combined
    def currently_packed(self):
        return self.items