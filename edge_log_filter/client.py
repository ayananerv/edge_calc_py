import socket, time, random

CLOUD_IP = "::"
CLOUD_PORT = 19999

while True:
  temp = round(random.uniform(20.0, 40.0), 2)
  if temp > 35.0:
    try:
      with socket.socket() as s:
        s.settimeout(2)
        s.connect((CLOUD_IP, CLOUD_PORT))
        msg = f"[EDGE] <?> High temperature alert: {temp}°C\n"
        s.send(msg.encode())
        print(f"Send alert: {temp}\n")
    except Exception as e:
      print(f"Failed to send: {e}\n")
  time.sleep(3)