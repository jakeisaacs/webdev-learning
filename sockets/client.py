import socket

class Client:
    def __init__(self, HOST, PORT):
        self.HOST = HOST
        self.PORT = PORT

    def start(self, mode='TCP'):
        if mode == 'TCP':
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                s.connect((self.HOST, self.PORT))
                s.sendall(b'Hello, server TCP')
                data = s.recv(1024)
        elif mode == 'UDP':
            with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
                s.sendto(b'Hello, server UDP', (self.HOST, self.PORT))
                data, addr = s.recvfrom(1024)
                s.sendto(b'SHUTDOWN', (self.HOST, self.PORT))

        print(f'Received ({mode}):', repr(data))

if __name__ == "__main__":
    client_tcp = Client('127.0.0.1', 65432)
    client_udp = Client('127.0.0.1', 65433)
    client_tcp.start('TCP')
    client_udp.start('UDP')