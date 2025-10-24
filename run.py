import frida
import sys


def on_message(msg, data):
    if msg["type"] == "send":
        print("[+]", msg["payload"])
    elif msg["type"] == "error":
        print(msg, data)

def main(p, s):
    device = frida.get_usb_device()
    assert device is not None

    # session = device.attach(p)
    process = device.spawn([f"{p}"])
    session = device.attach(process)

    script = session.create_script(s)
    script.on("message", on_message)
    script.load()

    device.resume(process)
    print("[+] done....")
    input()

if __name__ == "__main__":
    assert len(sys.argv) > 1

    with open(sys.argv[2] if len(sys.argv) == 3 else './_agent.js') as f:
        s = f.read()

    main(sys.argv[1], s)
