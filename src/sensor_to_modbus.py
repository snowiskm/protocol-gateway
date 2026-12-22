import asyncio
import random
from pymodbus.client import AsyncModbusTcpClient

async def main():
    client = AsyncModbusTcpClient("127.0.0.1", port=5020)

    await client.connect()

    if not client.connected:
        print("Could not connect to Modbus server")
        return

    print("Connected to Modbus Server")
    print("Sending sensor values...")

    try:
        while True:
            temperature = round(random.uniform(25, 40), 2)
            pressure = round(random.uniform(2, 6), 2)

            values = [
                int(temperature * 100),
                int(pressure * 100)
            ]

            result = await client.write_registers(
                address=0,
                values=values,
                device_id=1
            )

            if not result.isError():
                print(
                    f"Temperature: {temperature} °C | "
                    f"Pressure: {pressure} bar"
                )
            else:
                print("Error writing registers:", result)

            await asyncio.sleep(2)

    except KeyboardInterrupt:
        print("Stopping sensor transmission")

    finally:
        client.close()

if __name__ == "__main__":
    asyncio.run(main())
