#Dirty beta code. Only disorganised now for ease when adding "compiler" and "runtime"
from sys import exit
from interpreter import interpret
from compiler import compilebf
from runtime import runbinary

while True:
    action = input("Choose one of the following:\ninterpreter\ncompiler\nrunbinary\nexit\n").lower()

    match action:
        case "interpreter":
            interpret()
        case "compiler":
            compilebf()
        case "runbinary":
            runbinary()
        case "exit":
            exit()