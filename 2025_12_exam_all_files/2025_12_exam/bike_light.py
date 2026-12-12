class BikeLight:
    def __init__(self):
        self.state = 'off'
    def long_press(self):
        if self.state == 'off': 
            self.state = 'weak'
            return self.state
        else: 
            self.state = 'off'
            return self.state
    def short_press(self):
        if self.state == 'weak': 
            self.state = 'strong'
            return self.state
        elif self.state == 'strong': 
            self.state = 'flash'
            return self.state
        elif self.state == 'flash': 
            self.state = 'weak'
            return self.stats
