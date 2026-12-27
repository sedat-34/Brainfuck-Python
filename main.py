#Dirty beta code. Only disorganised now for ease when adding "compiler" and "runtime"

from interpreter import interpret

action = "interpreter"

match action:
    case "interpreter":
        interpret()