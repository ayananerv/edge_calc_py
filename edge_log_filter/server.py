import socket

s = socket.socket()
s.bind(("", 9999))
s.listen(1)
while True:
    conn, _ = s.accept()
    print(conn.recv(100).decode(), end="")