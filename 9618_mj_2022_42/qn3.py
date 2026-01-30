class Card:
    def __init__(self,Number,Colour):
        self.__Number = Number
        self.__Colour = Colour

    def GetNumber(self):
        return self.__Number
    def GetColour(self):
        return self.__Colour

cards = [0 for i in range(30)]
try:
    file = open("CardValues.txt")
    for i in range(0,30):
        num = int(file.readline().strip())
        col = file.readline().strip()
        cards[i] = Card(num,col)
    file.close()
    
except:
    print("error")

print(cards)

numbers = []


def ChooseCard():
    global numbers
    global cards
    for i in range(0,4):
        valid = False
        while not valid:
            a = int(input("enter a number"))
            if a > 0 and a < 31 and a not in numbers:
                numbers.append(a)
                cards = cards[a - 1]
                return True
            else:
                print("invalid choice try again")

ChooseCard()
            
                
    

