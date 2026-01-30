Animal = ["" for i in range(20)]
Colour = ["" for i in range(10)]
AnimalTopPointer = 0
ColourTopPointer = 0

def PushAnimal(DataToPush):
    global AnimalTopPointer
    global Animal
    if AnimalTopPointer == 20:
        return False
    else:
        Animal[AnimalTopPointer] = DataToPush
        AnimalTopPointer += 1
        return True

def popAnimal():
    global AnimalTopPointer
    global Animal
    if AnimalTopPointer == 0:
        return ""
    else:
        returnData = Animal[AnimalTopPointer -1]
        AnimalTopPointer -= 1
        return returnData


def PushColour(DataToPush):
    global Colour
    global ColourTopPointer
    if ColourTopPointer == 10:
        return False
    else:
        Colour[ColourTopPointer] = DataToPush
        ColourTopPointer += 1
        return True

def popColour():
    global Colour
    global ColourTopPointer
    if ColourTopPointer == 0:
        return ""
    else:
        returnData = Colour[ColourTopPointer - 1]
        ColourTopPointer -= 1
        return returnData


def ReadData():
    global AnimalTopPointer
    global Animal
    global Colour
    global ColourTopPointer
    try:
        file = open("AnimalData.txt")
        file1 = open("ColourData.txt")
        for line in file:
            PushAnimal(line.strip('\n'))
        for line1 in file1:
            PushColour(line1.strip('\n'))
        file.close()
        file1.close()
    except FileNotFoundError:
        print("File was not found")

def OutputItem():
    global Colour
    global ColourTopPointer
    global AnimalTopPointer
    global Animal
    ani = popAnimal()
    col = popColour()
    print(col,ani)



print("outputs")
OutputItem()
OutputItem()
OutputItem()
OutputItem()
