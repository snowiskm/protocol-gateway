import can

def main():
    bus = can.interface.Bus(
        channel="vcan0",
        interface="socketcan"
    )

    print("CAN Receiver Started")
    print("Waiting for CAN messages...")

    try:
        message = bus.recv(timeout=30)

        if message:
            print("CAN Message Received!")
            print(f"CAN ID: {hex(message.arbitration_id)}")
            print(f"Data: {list(message.data)}")
        else:
            print("No message received.")

    finally:
        bus.shutdown()


if __name__ == "__main__":
    main()

