class Car:
    def start(self):
        pass
    def stop(self):
        pass

class BMW(Car):
    def start(self):
        print("BMW is starting smoothly.")
    def stop(self):
        print("BMW has stopped.")

class Ferrari(Car):
    def start(self):
        print("Ferrari is starting with a roar!")
    def stop(self):
        print("Ferrari has stopped gracefully.")

cars = [BMW(), Ferrari()]

for car in cars:
    car.start()
    car.stop()
    print("---")