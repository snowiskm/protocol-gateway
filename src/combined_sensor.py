import random
import time

def generate_temperature():
    return round(random.uniform(25.0, 40.0), 2)

def generate_pressure():
    return round(random.uniform(2.0, 8.0), 2)

def main():
    print("Industrial Sensor System Started")

    while True:
        temperature = generate_temperature()
        pressure = generate_pressure()

        print(f"Temperature: {temperature} °C | Pressure: {pressure} bar")

        time.sleep(2)

if __name__ == "__main__":
    main()
