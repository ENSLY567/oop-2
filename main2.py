import turtle
class Face:
    def __int__(self):
        self.pen=turtle.turtle()
        self.pen.speed(5)
    def draw_circle(self,x,y,radius,colour):
        self.pen.penup()
        self.pen.goto(x,y)
        self.pen.fillcolour(colour)
        self.begin_fill()
        self.pen.circle(radius)
        self.pen.end_fill()
    def draw_face(self):
     
        self.draw_circle(0, -100, 100, "yellow")

        # Left eye
        self.draw_circle(-40, 20, 15, "white")
        self.draw_circle(-40, 25, 7, "black")

        # Right eye
        self.draw_circle(40, 20, 15, "white")
        self.draw_circle(40, 25, 7, "black")

        # Smile
        self.pen.penup()
        self.pen.goto(-50, -20)
        self.pen.pendown()
        self.pen.setheading(-60)
        self.pen.circle(60, 120)

# Create and draw face
screen = turtle.Screen()
screen.bgcolor("light blue")

my_face = Face()
my_face.draw_face()

turtle.done()
        