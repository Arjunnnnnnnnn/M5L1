class vehicle:
    def __init__(self, max_speed, mileage):
        self.max_speed=max_speed
        self.mileage=mileage
bmw=vehicle('200kmph','2000000km')
print('Max speed of BMW :', bmw.max_speed)
print('Mileage of BMW :', bmw.mileage)