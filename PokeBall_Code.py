
import turtle as t

from Arc import Arc
from Circle import Circle


def drawBaseForTheSemiCircle(arcRadius):
    t.left(90)
    t.pendown()
    t.forward(arcRadius)


def drawHalfPartOfPokeBall(xCor=0, yCor=0, bigArcRadius=50, fillColor=''):
    t.left(90)
    bigArc = Arc(_xCor=xCor, _yCor=yCor, _radius=bigArcRadius, _extent=180, _fillColor=fillColor, _borderThickness=bigArcRadius / 10)
    bigArc.moveTurtle()

    if fillColor != '':
        t.fillcolor(fillColor)

    t.begin_fill()
    bigArc.draw()
    drawBaseForTheSemiCircle(bigArcRadius / 2)
    t.left(90)
    bigArc.setRadius(-bigArcRadius / 2)
    bigArc.draw()
    drawBaseForTheSemiCircle(bigArcRadius / 2)

    t.end_fill()

def drawPokemonBall(xCorBall, yCorBall, radiusOfBall):
    t.seth(0)
    if radiusOfBall >= 30:
        radiusOfBallAtCenter = radiusOfBall / 4
        drawHalfPartOfPokeBall(xCorBall, yCorBall, radiusOfBall, 'red')
        t.right(180)

        xCorBall -= 2 * radiusOfBall
        yCorBall -= radiusOfBall / 20
        drawHalfPartOfPokeBall(xCorBall, yCorBall, radiusOfBall, 'white')

        t.penup()
        t.backward(radiusOfBall + radiusOfBallAtCenter)
        t.right(90)
        myTinyCircle = Circle(_radius=radiusOfBallAtCenter, _fillColor='black')
        myTinyCircle.drawWithColor()


def startDrawing():
    t.speed('fastest')
    t.shape('turtle')
    myScreen = t.Screen()
    myScreen.setup(width=1.0, height=1.0)
    t.title('Isabel Dooley - Pokemon Balls')

    xCorBall = 500
    yCorBall = 225
    gapBetweenBalls = 10
    numBalls = 6

    radiusOfBall = 100
    drawPokemonBall(xCorBall, yCorBall, radiusOfBall)

    xCorBall = -300
    yCorBall = -125

    drawPokemonBall(xCorBall, yCorBall, radiusOfBall)

if __name__ == '__main__':
    startDrawing()
    t.hideturtle()
    t.mainloop()
