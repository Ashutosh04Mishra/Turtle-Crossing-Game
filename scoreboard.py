from turtle import Turtle

FONT = ("Courier", 24, "normal")
allignment = "center"

class Scoreboard(Turtle) :
    def __init__(self):
        super().__init__()
        self.level = 1
        self.hideturtle()
        self.score()

    def gameover(self):
        self.goto(0,0)
        self.write("Gameover!", align=allignment, font=FONT)

    def score(self):
        self.clear()
        self.penup()
        self.goto(-220, 250)
        self.write(f"Level : {self.level}", align=allignment, font=("Courier", 18, "normal"))

    def next_level(self):
        self.level += 1
        self.score()