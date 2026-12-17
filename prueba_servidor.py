import os
import socket

HOST = "0.0.0.0"
PUERTO_ESCUCHA = 5002
ARCHIVO_SALIDA = "datos_pc3.csv"

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as servidor:
  servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
  servidor.bind((HOST, PUERTO_ESCUCHA))
  servidor.listen(5)
  print(f"[PC 3] Escuchando en puerto {PUERTO_ESCUCHA}...")

  while True:
    conexion, direccion = servidor.accept()
    with conexion:
      partes = []
      while parte := conexion.recv(4096):
        partes.append(parte)
      if not partes:
        continue

      recibido = b"".join(partes).decode("utf-8", errors="replace")
      print(f"[PC 3] Recibido de {direccion[0]}")

      with open("temporal.csv", "w", encoding="utf-8", newline="") as f:
        f.write(recibido)
      os.replace("temporal.csv", ARCHIVO_SALIDA)  # reemplaza de un solo golpe
      print(f"[PC 3] Guardado en {ARCHIVO_SALIDA}")