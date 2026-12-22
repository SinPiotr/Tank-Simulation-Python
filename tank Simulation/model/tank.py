class Tank:
    def __init__(self):
        self.level = 0.0 # from 0.0 to 1.0
        self.current_ammount = 0.0 # from 0.0 to 100.0
        self.capacity = 100.0
        
    # function to addding more fluid to tank
    def AddFluid(self, ammount):
        free_space = self.capacity - self.current_ammount  # caltulating free space in the tank
        added = min(free_space, ammount) # chekcing with are smaller free space or adding value and selecting that value to add
        self.current_ammount += added
        self.UpdateLevel()
        return added


    # funtcion to removing fluid from tank
    def RemoveFluid(self, ammount):
        removed = min(self.current_ammount, ammount)
        self.current_ammount -= removed
        self.UpdateLevel()
        return removed


    # updating level of the fluid in the tank
    def UpdateLevel(self):
        self.level = self.current_ammount / self.capacity


    # checking if the tank is empty
    def IfEmpty(self):
        return self.current_ammount <= 0.1

    # checking if the tank is full
    def IfFull(self):
        return self.current_ammount >= self.capacity - 0.1

    def CurrentLevel(self):
        return self.level

