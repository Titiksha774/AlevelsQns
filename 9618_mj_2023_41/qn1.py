DataArray = []
try:
    file = open("Data.txt")
    for line in file:
        DataArray.append(int(line))
    file.close()
except IOError:
    print("Error")


def PrintArray(array):
    new = ""
    for i in range(0,len(array)):
        new += str(array[i]) +" "
    print(new)


def LinearSearch(array,key):
    count = 0
    for i in range(0,len(array)):
        if array[i] == key:
            count = count + 1
    return count

PrintArray(DataArray)
a = int(input("enter a number between 0 and 100"))
if a >= 0 and a <= 100:
    ans = LinearSearch(DataArray,a)
    print(ans)
else:
    print("enter a valid number")
        
