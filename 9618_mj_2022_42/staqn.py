stack1 = []
stack2 = []

def ReadData(filename,stack):
    try:
        file = open(filename,'r')
        for item in file:
            stack.append(item.strip())
        file.close()
    except:
        print("error")
    return stack

num = []
opp = []
def Differenciate(stack):
    global num
    global opp
    for item in stack:
        if item in ['+','-','/','*']:
            opp.append(item)
        else:
            num.append(int(item))




def calculateValue(stack):
    total = num[0]
    for i in range(0,len(opp)):
        if opp[i] == '+':
            total = total + num[i + 1]
        elif opp[i] == '-':
            total = total - num[i + 1]
        elif opp[i] == '*':
            total = total * num[i + 1]
        else:
            total = total / num[i + 1]
    return total






            
ReadData("Stack1.txt",stack1)
Differenciate(stack1)
print(calculateValue(stack1))

print(num)
print(opp)
    
