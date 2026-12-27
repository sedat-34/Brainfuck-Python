#Dirty beta code. Only disorganised now for ease when adding "compiler" and "runtime"
from sys import exit
from interpreter import interpret

while True:
    action = input("Choose one of the following:\ninterpreter\nexit\n\n").lower()

    match action:
        case "interpreter":
            interpret()
        case "exit":
            exit()