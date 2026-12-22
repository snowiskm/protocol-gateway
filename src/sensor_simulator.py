import random
import time

def generate_temperature():
    return round(random.uniform(25.0, 40.0), 2)

def main():
    print("Industrial Sensor Simulator Started")

    while True:
        temperature = generate_temperature()

        print(f"Temperature: {temperature} °C")

        time.sleep(2)

if __name__ == "__main__":
    main()
