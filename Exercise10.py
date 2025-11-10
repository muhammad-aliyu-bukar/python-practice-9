import random

class Player:
    def __init__(self, name):
        self.name = name
        self.score = 0

class HumanPlayer(Player):
    def __init__(self, name):
        super().__init__(name)
        self.score = 0

class ComputerPlayer(Player):
    def __init__(self, name):
        super().__init__(name)
        self.score = random.randint(1, 5)

class Tournament:
    def __init__(self, players):
        self.players = players

    def play(self, rounds):
        for r in range(1, rounds+1):
            print(f"Round {r}: ", end="")
            for p in self.players:
                p.score += random.randint(1,10)
                print(f"{p.name}={p.score}", end=", ")
            print()
        winner = max(self.players, key=lambda p: p.score)
        print(f"Winner: {winner.name}")

players = [HumanPlayer("Ali"), ComputerPlayer("Bot")]
t = Tournament(players)
t.play(3)