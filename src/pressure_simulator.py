import random
import time

def generate_pressure():
    return round(random.uniform(2.0, 8.0), 2)

def main():
    print("Industrial Pressure Sensor Started")

    while True:
        pressure = generate_pressure()

        print(f"Pressure: {pressure} bar")

        time.sleep(2)

if __name__ == "__main__":
    main()
