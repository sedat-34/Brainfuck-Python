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
    
    programBinariesList = []
    programCounter = 0
    programLength = len(program) - 1

    while programCounter <= programLength:
        print(f"Program counter at {programCounter}")
        symbol = program[programCounter]
        if symbol in "+-<>[].,":
            if symbol in "[]":
                binaryCode = 0x00000000
                binaryCode = ((OPCODES[symbol] << 29) | jumpDict[programCounter]) & 0xFFFFFFFF
                programBinariesList.append(binaryCode)
                programCounter += 1
            elif symbol in "+-<>.,":
                binaryCode = 0x00000000
                symbolCounter = 1
                while symbolCounter + programCounter <= programLength and symbol == program[programCounter + symbolCounter]:
                    symbolCounter += 1
                programCounter += symbolCounter
                binaryCode = ((OPCODES[symbol] << 29) | symbolCounter) & 0xFFFFFFFF
                programBinariesList.append(binaryCode)
        else:
            programCounter += 1
    
    finalArray = array.array("I", programBinariesList)
    
    with open (f"{programname}.bfb", "wb") as f:
        finalArray.tofile(f)