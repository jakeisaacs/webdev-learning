import socket

class TCPServer:
    def __init__(self, HOST, PORT):
        self.HOST = HOST
        self.PORT = PORT

    def start(self):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.bind((self.HOST, self.PORT))
            s.listen()
            conn, addr = s.accept()
            with conn:
                print('TCP Connection established with', addr)
                while True:
                    data = conn.recv(1024)
                    if not data:
                        break
                    conn.sendall(data)

class UDPServer:
    def __init__(self, HOST, PORT):
        self.HOST = HOST
        self.PORT = PORT

    def start(self):
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
            s.bind((self.HOST, self.PORT))
            while True:
                data, addr = s.recvfrom(1024)
                print('UDP Request received from', addr)
                if data.decode() == 'SHUTDOWN':
                        break
                s.sendto(data, addr)
                

if __name__ == "__main__":
    tcp_server = TCPServer('127.0.0.1', 65432)
    udp_server = UDPServer('127.0.0.1', 65433)
    tcp_server.start()
    udp_server.start()