import socket
import logging
import platform
import time

PORT = 5314


def print_current_time():
    print("System Time:", time.ctime())


def command_handler(client, addr):
    try:
        req = client.recv(512)

        if not req:
            return

        request = req.decode("utf-8", errors="replace")

        print("Connection Received From:", addr)
        print_current_time()
        print("Received Command:", request)

        logging.info("Connection Received From: %s", addr)
        logging.info("Received Command: %s", request)

        response = f"TreeFam TCP server received: {request}\n"

        client.sendall(response.encode("utf-8"))

    except ConnectionResetError:
        logging.info("Connection lost with client.")

    finally:
        client.close()


def main():

    logging.basicConfig(
        level=logging.INFO,
        filename="logfile.log",
        filemode="a+",
        format="%(asctime)-15s %(levelname)-8s %(message)s"
    )

    hostname = socket.gethostname()

    print("=== TreeFam TCP Server ===")
    print("Host:", hostname)
    print("OS:", platform.system())
    print("Port:", PORT)

    sock = socket.socket(
        socket.AF_INET,
        socket.SOCK_STREAM
    )

    sock.bind(("0.0.0.0", PORT))
    sock.listen(20)

    print(f"=== Listening on TCP port {PORT} ===")

    while True:
        client, addr = sock.accept()
        command_handler(client, addr)


if __name__ == "__main__":
    main()
