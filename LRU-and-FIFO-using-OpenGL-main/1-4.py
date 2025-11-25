# class charger:
#     def __init__(self,name):
#         self.cname=name
#         print("charger is ready")
#     def getCharger(self):
#         print("charger is not ready")
# class mobile:
#     def __init__(self,name):
#         self.mname=name
#         self.c1=" "
#         print("mobile is ready")
#     def hasmobile(self,c):
#         self.c1=c
#         print("Both mobile and charger connected")
# m=mobile("iphone")
# Charger=charger("iph charger")
# m.hasmobile(charger)
# print(m.mname)
# print(m.c1.cname)
# m.c1.getCharger()
# del m
# print(charger.cname)
# Charger.getCharger()

class Heart:
    def _init_(self, name):
        self.cname = name
        print("Heart (engine) is ready")

    def getStatus(self):
        print("Heart is not functioning")

class Car:
    def _init_(self, name):
        self.mname = name
        self.c1 = None
        print("Car is ready")

    def setHeart(self, c):
        self.c1 = c
        print("Both Car and Heart are connected")

my_car = Car("BMW")
engine = Heart("V8 Engine")
my_car.setHeart(engine)
print(my_car.mname)
print(my_car.c1.cname)
my_car.c1.getStatus()
del my_car
print(engine.cname)
engine.getStatus()
