import turtle as ttl
import random as rd
import main

screen = ttl.Screen()


def randint():
    return rd.randint(0, 30)

rd.seed(2.8)
def random_movement():
    movements = [ttl.fd(randint()), ttl.rt(randint()), ttl.lt(randint()), ttl.bk(randint())]
    return rd.choice(movements)

for _ in range(0, 1000):
    random_movement()
screen.exitonclick()
