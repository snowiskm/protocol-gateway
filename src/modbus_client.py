import asyncio
from pymodbus.client import AsyncModbusTcpClient

async def main():
    client = AsyncModbusTcpClient("127.0.0.1", port=5020)

    await client.connect()

    if not client.connected:
        print("Could not connect to Modbus server")
        return

    print("Connected to Modbus server!")

    result = await client.read_holding_registers(
        address=0,
        count=10
    )

    if not result.isError():
        print("Holding Register Values:", result.registers)
    else:
        print("Error reading registers:", result)

    client.close()

if __name__ == "__main__":
    asyncio.run(main())
