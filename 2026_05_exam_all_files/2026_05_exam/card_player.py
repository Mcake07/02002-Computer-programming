class CardPlayer:

    def __init__(self,hand):
        self.hand = hand
        self.points = 0

    def play(self,opponent_card):
        temp = []
        for card in self.hand:
            if card > opponent_card: temp.append(card)
        if len(temp) > 0: 
            used = min(temp)
            self.points += used + opponent_card
            self.hand.remove(used)
        else: self.hand.remove(min(self.hand))
        return self.points