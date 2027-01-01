import can

def main():
    bus = can.interface.Bus(
        channel="vcan0",
        interface="socketcan"
    )

    message = can.Message(
        arbitration_id=0x123,
        data=[0x11, 0x22, 0x33, 0x44],
        is_extended_id=False
    )

    bus.send(message)

    print("CAN message sent successfully!")
    print(f"CAN ID: {hex(message.arbitration_id)}")
    print(f"Data: {list(message.data)}")

    bus.shutdown()


if __name__ == "__main__":
    main()
