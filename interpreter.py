def interpret():
    #Live interpreter. Noticably slower than running a compiled program.
    #Or maybe not, considering that the binaries will be run through python too.

    programname = input("Please input the full filename of your Brainfuck script.\n")
    program = ""

    with open(programname, "r") as f:
        program = f.read()

    if program == "":
        print(f"File {programname} not found. Is it in the current directory?")
        return

    openBracketStack = []
    jumpDict = {}

    #Generate the table for jump-if-zero instructions.
    for index, value in enumerate(program):
        if value == "[":
            openBracketStack.append(index)
        elif value == "]":
            if len(openBracketStack) == 0:
                print(f"Unmatched ']' at character {index+1}")
                return
            else:
                matchingIndex = openBracketStack.pop()
                jumpDict[matchingIndex] = index
                jumpDict[index] = matchingIndex
        
    if len(openBracketStack) > 0:
        print(f"Unclosed [ at character {openBracketStack[0]}")
        return
    
    #Initialise tracking variables and tape
    tape = [0] * 30000
    programCounter = 0
    programLength = len(program)
    pointer = 0

    while programCounter < programLength:
        match program[programCounter]:
            case "+":
                tape[pointer] = (tape[pointer] + 1) % 256
            case "-":
                tape[pointer] = (tape[pointer] - 1) % 256
            case ">":
                if pointer == 29999:
                    print(f"Error: Tried to increment pointer above 29999 in character {programCounter+1}.\nThis interpreter is indexed at 0 for the tape.")
                    return
                else:
                    pointer += 1
            case "<":
                if pointer == 0:
                    print(f"Error: Tried to decrement pointer below 0 in character {programCounter+1}.")
                    return
                else:
                    pointer -= 1
            case "[":
                if tape[pointer] == 0:
                    programCounter = jumpDict[programCounter]
            case "]":
                if tape[pointer] != 0:
                    programCounter = jumpDict[programCounter]
            case ".":
                print(chr(tape[pointer]), end="")
            case ",":
                inputValue = input()
                if type(inputValue) == str:
                    tape[pointer] = ord(inputValue)
                elif type(inputValue) == int:
                    tape[pointer] = inputValue % 256
                else:
                    print("Input an unexpected value! Aborting.")
                    exit()
                    
        programCounter += 1