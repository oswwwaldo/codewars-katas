class Hero(object):
    def __init__(self, name: str = 'Hero'):
        self.name = name
        self.position: str = '00'
        self.health: int = 100
        self.damage: int = 5
        self.experience: int = 0