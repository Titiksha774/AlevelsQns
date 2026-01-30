class Vehicle:
    def __init__(self,vID,MaxSpeed,IncreaseAmount):
        self.__vID =vID
        self.__MaxSpeed = MaxSpeed
        self.__IncreaseAmount = IncreaseAmount
        self.__CurrentSpeed = 0
        self.__HorizontalPosition = 0

    def GetCurrentSpeed(self):
        return self.__CurrentSpeed
    def GetIncreaseAmount(self):
        return self.__IncreaseAmount
    def GetHorizontalPosition(self):
        return self.__HorizontalPosition
    def GetMaxSpeed(self):
        return self.__MaxSpeed
    def SetCurrentSpeed(self,NewSpeed):
        self.__CurrentSpeed = NewSpeed
    def SetHorizontalPosition(self,NewHposition):
        self.__HorizontalPosition = NewHposition

    def IncreaseSpeed(self):
        self.__CurrentSpeed = self.__CurrentSpeed + self.__IncreaseAmount
        if self.__CurrentSpeed > self.__MaxSpeed:
             self.__CurrentSpeed = self.__MaxSpeed
        self.__HorizontalPosition = self.__HorizontalPosition + self.__CurrentSpeed
    def outputAll(self):
        print(self.__HorizontalPosition ,"is the horizontal position")
        print(self.__CurrentSpeed , "is the speed")

class Helicopter(Vehicle):
    def __init__(self, vID ,MaxSpeed,IncreaseAmount,VerticalChange,MaxHeight):
        Vehicle.__init__(self,vID,MaxSpeed,IncreaseAmount)
        self.__VerticalPosition = 0
        self.__VerticalChange = VerticalChange
        self.__MaxHeight = MaxHeight

    def IncreaseSpeed(self):
        self.__VerticalPosition = self.__VerticalPosition + self.__VerticalChange
        if self.__VerticalPosition > self.__MaxHeight:
            self.__VerticalPosition = self.__MaxHeight

        newSpeed = self.GetCurrentSpeed() + self.GetIncreaseAmount()
        if newSpeed > self.GetMaxSpeed():
            self.SetCurrentSpeed(self.GetMaxSpeed()) 
        self.SetCurrentSpeed(newSpeed)

        newHposition = self.GetHorizontalPosition() + self.GetCurrentSpeed()
        self.SetHorizontalPosition(newHposition)


        
    def outputAll(self):
        print(self.GetHorizontalPosition() ,"is the horizontal position")
        print(self.GetCurrentSpeed() , "is the speed")
        print(self.__VerticalPosition, "is the Vertical position")


car = Vehicle("Tiger",100,20)
helicopter = Helicopter("Lion",350,40,3,100)
car.IncreaseSpeed()
car.IncreaseSpeed()
car.outputAll()
helicopter.IncreaseSpeed()
helicopter.IncreaseSpeed()
helicopter.outputAll()
        
        
    
