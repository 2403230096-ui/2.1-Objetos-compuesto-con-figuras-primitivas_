from p5 import *  # type: ignore
from classes.clases import *
from models.models import Ventana

MAX_WIDTH = 800
MAX_HEIGHT = 700
ventana1 = None

def setup():
    global ventana1
    size(MAX_WIDTH, MAX_HEIGHT)

    # Escala 
    ventana1 = Ventana(escala=10.0)

def draw():
    background(220)
    ventana1.dibujar()  # type: ignore

run()
