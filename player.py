from turtle import Turtle

STARTING_POSITION = (0, -280)
MOVE_DISTANCE = 10
FINISH_LINE = 280

class Player(Turtle):

    def __init__(self):
        super().__init__()
        self.color("Black")
        self.shape("turtle")
        self.left(90)
        self.penup()
        self.go_to_start()
        
    
    def move(self):
        self.fd(MOVE_DISTANCE)
    

    def is_at_finish_line(self):
        if self.ycor()> FINISH_LINE:
            return True
        else:
            return False
         
    
    def go_to_start(self):
        self.goto(STARTING_POSITION)

            
