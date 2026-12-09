class Guesser:
    def __init__(self, number, lives):
        self.number = number
        self.lives = lives
        
    def guess(self, num):
        if self.lives <= 0:
            raise TooManyGuesses("Omae wa mo shindeiru")
            
        if num != self.number:
            self.lives -= 1
            return False
​
        if num == self.number:
            return True
            
        self.lives -= 1
            
class TooManyGuesses(Exception):
    """Raised when too many guesses have been used."""
    pass
    
    
    # if guesses > limit then throw an Error
    # right -> return True
    # lose -> return False and lose a life