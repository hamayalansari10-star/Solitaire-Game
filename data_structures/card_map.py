
class CardMap:

    def __init__(self):
        self.locations = {}

    
    def add(self, card, location):
        self.locations[id(card)] = location

    
    def get(self, card):
        return self.locations.get(id(card))
    def update(self, card, location):
        self.locations[id(card)] = location

    
    def remove(self, card):
        self.locations.pop(id(card), None)


    def size(self):
        return len(self.locations)

    def clear(self):
        self.locations.clear()
