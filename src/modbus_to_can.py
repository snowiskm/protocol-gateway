
import asyncio
import can
from pymodbus.client import AsyncModbusTcpClient

async def main():

    # Connect to Modbus server
    client = AsyncModbusTcpClient(
        "127.0.0.1",
        port=5020
    )

    await client.connect()

    if not client.connected:
        print("Could not connect to Modbus server")
        return

    print("Connected to Modbus server")

    # Connect to virtual CAN bus
    bus = can.interface.Bus(
        channel="vcan0",
        interface="socketcan"
    )

    print("Connected to virtual CAN bus")
    print("Modbus-to-CAN Gateway Started")

    try:
        while True:

            # Read temperature and pressure
            result = await client.read_holding_registers(
                address=0,
                count=2,
                device_id=1
            )

            if result.isError():
                print("Modbus reading error:", result)
                await asyncio.sleep(2)
                continue

            temperature = result.registers[0] / 100
            pressure = result.registers[1] / 100

            # Convert values to integer format
            temp_value = int(round(temperature * 100))
            pressure_value = int(round(pressure * 100))

            # Prepare CAN message
            message = can.Message(
                arbitration_id=0x100,
                data=[
                    (temp_value >> 8) & 0xFF,
                    temp_value & 0xFF,
                    (pressure_value >> 8) & 0xFF,
                    pressure_value & 0xFF
                ],
                is_extended_id=False
            )

            bus.send(message)

            print(
                f"Temperature: {temperature:.2f} °C | "
                f"Pressure: {pressure:.2f} bar | "
                f"CAN ID: {hex(message.arbitration_id)}"
            )

            await asyncio.sleep(2)

    except KeyboardInterrupt:
        print("\nGateway stopped")

    finally:
        bus.shutdown()
        client.close()


if __name__ == "__main__":
    asyncio.run(main())
