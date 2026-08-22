import socket
sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)


sock.bind(('localhost',8000))

print("Очікуємо клієнта")
sock.listen(1)

conn, addr = sock.accept()

print(conn)
print(addr)

data = conn.recv(64).decode()
print(f'Кліент: {data}')
conn.send("Привіт кліент".encode())
conn.close()