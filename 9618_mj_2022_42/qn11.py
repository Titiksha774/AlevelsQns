StackData = []
StackPointer = 0


def printStack():
    global StackData
    global StackPointer
    out = ""
    for i in range(0,StackPointer - 1):
        out = out + str(StackData[i]) + " "
    print("stack Pointer = ",StackPointer)
    print(out)

def push(value):
    global StackData
    global StackPointer
    if StackPointer >= 10:
        return False
    else:
        StackData.append(int(value))
        StackPointer += 1
        return True
def pop():
    global StackData
    global StackPointer
    if StackPointer == 0:
        return -1
    else:
        out = StackData[StackPointer - 1]
        StackPointer -= 1
    return out



for i in range(0,11):
    a = int(input("enter 10 numbers"))
    if push(a) == True:
        print("Sucess fully added value")
    else:
        print("stack is full")
        

printStack()
pop()
pop()
printStack()
