class vehicle:
    def __init__(self,name,max_speed,mileage):
        self.name = name
        self.max_speed = max_speed
        self.mileage = mileage
class bus(vehicle):
    pass

school_bus = bus("school volvo", 180,12)
print("vehicle:", school_bus.name)
print("vehicle mileage:", school_bus.mileage)
print("vehicle max_speed:", school_bus.max_speed)