#Dirty beta code. Only disorganised now for ease when adding "compiler" and "runtime"
from sys import exit
from interpreter import interpret
from compiler import compilebf

while True:
    action = input("Choose one of the following:\ninterpreter\nexit\ncompiler\n").lower()

    match action:
        case "interpreter":
            interpret()
        case "compiler":
            compilebf()
        case "exit":
            exit()