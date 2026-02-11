class car:
    wheels =4
    def __init__(self , make, model,year,mileage,engine_type):
        self.make = make
        self.model = model
        self.year =year
        self.engine_type = engine_type
        self.mileage = 20

    def drive(self,miles):
        self.mileage += miles
        return f"Drove {miles} Miles . Total: {self.mileage}"
    def info(self):
        return f"{self.make}{self.model}{self.year}{self.engine_type}"

car_1 =car("ford","Mustang", "2008", "petrol")
car_2 =car("Toyata","Camry","2023","disel")

print(car_1.info())
print(car_2.info())
print(car_1.drive(10))
print(car_1.wheels)