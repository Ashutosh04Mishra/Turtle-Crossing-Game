import time
from turtle import Screen
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard

screen = Screen()
screen.setup(width=600, height=600)
screen.listen()
screen.tracer(0)

player = Player()
screen.onkey(player.move, "Up")

car = CarManager()

scoreboard = Scoreboard()

game_is_on = True
while game_is_on:
    time.sleep(0.1)
    screen.update()
    car.gen_cars()
    car.move()

    if player.ycor() == player.finish :
        player.next_level()
        car.next_level()
        scoreboard.next_level()

    for cars in car.all_cars :
        if cars.distance(player) < 20 :
            game_is_on = False
            scoreboard.gameover()

screen.exitonclick()