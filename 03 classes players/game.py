class Player:
    
    def __init__(self, name):
        self.name = name
        self.hp = 100
        
    def punch(self, player):
        f = 5
        player.hp -= f
    
    def is_alive(self):
        return self.hp > 0

class HealerPlayer(Player):

    def __init__(self, name):
        super().__init__(name)
        self.heal_points = 20

    def heal(self):
        hp_used = 5
        self.hp += hp_used
        self.heal_points -= hp_used
        
    # overriding 
    def is_alive(self):
        if self.hp <= 0:
            self.hp += self.heal_points
            self.heal_points = 0
        return self.hp > 0
        
class Game:
    
    def __init__(self):
        self.player1 = Player("MZ")
        self.player2 = HealerPlayer("MA")
        print(dir(self.player2))
        
    def gameplay(self):
        while self.player1.is_alive() and self.player2.is_alive():
            self.player1.punch(self.player2)
            if self.player2.is_alive():
                self.player2.punch(self.player1)
            
if __name__ == "__main__":
    game = Game()
    game.gameplay()
    