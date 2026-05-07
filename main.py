class FlyingCar:
    def __init__(self, model, year, max_height, max_speed):
        self.model = model
        self.year = year
        self.max_height = max_height
        self.max_speed = max_speed
        self.current_height = 0
        self.current_speed = 0

    def take_off(self):
        self.current_height = self.max_height
        print(f"{self.model} uchdi")

    def land(self):
        self.current_height = 0
        print(f"{self.model} qo'ndi")

    def accelerate(self, speed):
        if speed <= self.max_speed:
            self.current_speed = speed
            print(f"{self.model} tezligi {speed} km/h ga yetdi")
        else:
            print(f"{self.model} maksimal tezligi {self.max_speed} km/h")

    def decelerate(self, speed):
        if speed >= 0:
            self.current_speed = speed
            print(f"{self.model} tezligi {speed} km/h ga yetdi")
        else:
            print(f"{self.model} tezligi 0 km/h dan past bo'la olmaydi")

class Simulator:
    def __init__(self):
        self.cars = []

    def add_car(self, car):
        self.cars.append(car)

    def simulate(self):
        for car in self.cars:
            car.take_off()
            car.accelerate(100)
            car.decelerate(50)
            car.land()

car1 = FlyingCar("Car1", 2020, 1000, 200)
car2 = FlyingCar("Car2", 2021, 1200, 250)
simulator = Simulator()
simulator.add_car(car1)
simulator.add_car(car2)
simulator.simulate()

class Weather:
    def __init__(self, temperature, humidity, wind_speed):
        self.temperature = temperature
        self.humidity = humidity
        self.wind_speed = wind_speed

    def get_weather(self):
        return f"Temperatura: {self.temperature}°C, Namlik: {self.humidity}%, Shamol tezligi: {self.wind_speed} m/s"

class AirTrafficControl:
    def __init__(self):
        self.weather = Weather(20, 60, 5)

    def get_weather_report(self):
        return self.weather.get_weather()

air_traffic_control = AirTrafficControl()
print(air_traffic_control.get_weather_report())

class FlightPlan:
    def __init__(self, departure, arrival, route):
        self.departure = departure
        self.arrival = arrival
        self.route = route

    def get_flight_plan(self):
        return f"Jo'nalish: {self.departure} - {self.arrival}, Marshrut: {self.route}"

flight_plan = FlightPlan("Toshkent", "Moskva", "Toshkent - Qozon - Moskva")
print(flight_plan.get_flight_plan())

class EmergencySystem:
    def __init__(self):
        self.emergency_mode = False

    def activate_emergency_mode(self):
        self.emergency_mode = True
        print("Trezim rejimi faollashtirildi")

    def deactivate_emergency_mode(self):
        self.emergency_mode = False
        print("Trezim rejimi o'chirildi")

emergency_system = EmergencySystem()
emergency_system.activate_emergency_mode()
emergency_system.deactivate_emergency_mode()