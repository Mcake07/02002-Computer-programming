class BingoCard:
    
    def __init__(self, numbers):
        self.numbers = numbers
        self.boolList = []
        for _ in range(len(numbers)):
            self.boolList.append(False)

    def match(self, number):
        if number in self.numbers:
            self.boolList[self.numbers.index(number)] = True
            return True
        else: return False

    def unmatched(self):
        if False in self.boolList: return True
        else: return False

    def reset(self):
        for i in range(len(self.numbers)):
            self.boolList[i] = False

class InformativeBingoCard(BingoCard):

    def unmatched(self):
        counter = 0
        for i in range(len(self.boolList)):
            if not self.boolList[i]: counter += 1
        return counter