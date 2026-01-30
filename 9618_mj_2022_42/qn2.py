import random
Array = [[0 for i in range(10)] for j in range(10)]


for i in range(0,10):
    for j in range(0,10):
        Array[i][j] = random.randint(1,100)

        
def OutputArray():
    for i in range(0,10):
        print(Array[i])


def BinarySearch(SearchArray,lower,upper,searchValue):
    if upper > lower:
        mid = (lower + (upper -1)) // 2
        if SearchArray[0][mid] == searchValue:
            return mid
        else:
            if SearchArray[0][mid] > searchValue:
                return BinarySearch(SearchArray,lower,mid - 1,searchValue)
            else:
                return BinarySearch(SearchArray,mid - 1,upper,searchValue)
    return -1






OutputArray()

ArrayLength = 10
for x in range(ArrayLength):
    for y in range(ArrayLength - 2):
        for z in range(ArrayLength - y - 1):
            if Array[x][z] > Array[x][z + 1]:
                TempValue = Array[x][z]
                Array[x][z] = Array[x][z+1]
                Array[x][z+1] = TempValue


print("After")
print(" ")

OutputArray()


print(BinarySearch(Array,0,10,6))
print(BinarySearch(Array,0,10,1))
                
