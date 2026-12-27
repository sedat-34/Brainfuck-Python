import array
OPCODES = {
    "+": 0,
    "-": 1,
    "<": 2,
    ">": 3,
    "[": 4,
    "]": 5,
    ".": 6,
    ",": 7
}
def compilebf():
    programname = input("Please input the full filename of your Brainfuck script.\n")
    program = ""

    with open(programname, "r") as f:
        program = f.read()

    if program == "":
        print(f"File {programname} not found. Is it in the current directory?")
        return
    
    #Validate parantheses, prepare jumpDict, refuse compilation on error.

    openBracketStack = []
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
    if openBracketStack:
        print("Error! There is an unclosed bracket, check your source.")
        return
    
    openBracketStack = []
    programBinariesList = []
    programCounter = 0
    compiledCounter = 0
    programLength = len(program) - 1

    while programCounter <= programLength:
        print(f"Program counter at {programCounter}")
        symbol = program[programCounter]
        if symbol in "+-<>[].,":
            if symbol in "[]":
                binaryCode = (OPCODES[symbol] << 29) & 0xFFFFFFFF
                if symbol == "[":
                    openBracketStack.append(compiledCounter)
                    bracketIndex = compiledCounter
                else:
                    bracketIndex = openBracketStack.pop()
                binaryCode = (OPCODES[symbol] << 29 | bracketIndex) & 0xFFFFFFFF
                
                programBinariesList.append(binaryCode)
                programBinariesList[bracketIndex] = ((OPCODES["["] << 29) | len(programBinariesList)) & 0xFFFFFFFF
                programCounter += 1
            elif symbol in "+-<>.,":
                symbolCounter = 1
                while symbolCounter + programCounter <= programLength and symbol == program[programCounter + symbolCounter]:
                    symbolCounter += 1
                programCounter += symbolCounter
                binaryCode = ((OPCODES[symbol] << 29) | symbolCounter) & 0xFFFFFFFF
                programBinariesList.append(binaryCode)
        else:
            programCounter += 1
        compiledCounter = len(programBinariesList)
    
    finalArray = array.array("I", programBinariesList)
    
    with open (f"{programname}.bfb", "wb") as f:
        finalArray.tofile(f)