class SimpleTracker:

    def __init__(self,limit):
        self.limit = limit
        self.numbers = []

    def add(self,number):
        if number > 0 and number <= self.limit:
            self.numbers.append(number)
            return True
        else: 
            return False

    def reset(self):
        self.numbers = []

    def stats(self):
        if len(self.numbers) == 0: return 0,0
        else:
            return sum(self.numbers), max(self.numbers) - min(self.numbers)


class AdvancedTracker(SimpleTracker):
    
    def __init__(self, limit,max_delta):
        super().__init__(limit)
        self.max_delta = max_delta

    def add(self, number):
        if len(self.numbers) == 0:
            self.numbers.append(number)
            return True
        elif abs(self.numbers[-1] - number) > self.max_delta: return False
        elif number > 0 and number <= self.limit:
            self.numbers.append(number)
            return True
        else:
            return False