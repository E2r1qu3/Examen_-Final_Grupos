import socket

HOST_PC2 = "10.69.195.52"  # CAMBIAR por la IPv4 de la PC2
PUERTO_PC2 = 5001
ARCHIVO_ENTRADA = "vgsales.csv"

with open(ARCHIVO_ENTRADA, "r", encoding="utf-8-sig") as f:
  datos = f.read()

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as cliente:
  cliente.connect((HOST_PC2, PUERTO_PC2))
  cliente.sendall(datos.encode("utf-8"))
  print(f"[PC 1] Datos de {ARCHIVO_ENTRADA} enviados a {HOST_PC2}")