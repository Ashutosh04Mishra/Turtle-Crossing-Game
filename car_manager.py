from turtle import Turtle
import random

COLORS = ["red", "orange", "yellow", "green", "blue", "purple"]
STARTING_MOVE_DISTANCE = 5
MOVE_INCREMENT = 10
x_axis = random.randint(-150, 150)

class CarManager() :
    def __init__(self):
        self.all_cars = []
        self.carSpeed = STARTING_MOVE_DISTANCE

    def gen_cars(self):
        roll = random.randint(1, 6)
        if roll == 1 :
            new_car = Turtle("square")
            new_car.shapesize(stretch_wid=1, stretch_len=2)
            new_car.color(random.choice(COLORS))
            new_car.penup()
            y_axis = random.randint(-250, 250)
            new_car.goto(280, y_axis)
            self.all_cars.append(new_car)


    def move(self):
        for cars in self.all_cars :
            cars.backward(self.carSpeed)

    def next_level(self):
        self.carSpeed += MOVE_INCREMENT