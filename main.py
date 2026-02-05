from turtle import Screen
import time
from player import Player
from scorenoard import ScoreBoard
from car_manager import CarManager






screen = Screen()
screen.setup(600,600)
screen.tracer(0)
player = Player()
car = CarManager()
scoreboard = ScoreBoard()




screen.listen()
screen.onkeypress(player.move,"w")



game_is_on = True
while game_is_on:
    time.sleep(0.1)
    screen.update()
    car.create_car()
    car.move_cars()

    for cars in car.all_cars:
        if cars.distance(player)< 20:
            game_is_on = False
            scoreboard.gameOver()
    
    if player.is_at_finish_line():
        player.go_to_start()
        car.level_up()
        scoreboard.increaseLevel()


screen.exitonclick()