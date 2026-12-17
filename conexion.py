import csv
import io
import socket
from datetime import date

HOST = "0.0.0.0"
PUERTO_ESCUCHA = 5001
HOST_PC3 = "10.69.195.125"
PUERTO_PC3 = 5002

def transformar(texto):
  encabezado = texto.split("\n", 1)[0]
  separador = ";" if encabezado.count(";") > encabezado.count(",") else ","
  lector = csv.reader(io.StringIO(texto, newline=""), delimiter=separador)

  salida = io.StringIO()
  escritor = csv.writer(salida, lineterminator="\n")
  columnas = [c.strip() for c in next(lector)]
  escritor.writerow(columnas + ["fecha_proceso"])

  hoy = date.today().isoformat()
  validas = descartadas = 0
  for fila in lector:
    fila = [valor.strip() for valor in fila]
    if len(fila) != len(columnas) or "" in fila:  # incompletas fuera
      descartadas += 1
      continue
    escritor.writerow(fila + [hoy])
    validas += 1

  print(f"[PC 2] Válidas: {validas} | Descartadas: {descartadas}")
  return salida.getvalue()

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as servidor:
  servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
  servidor.bind((HOST, PUERTO_ESCUCHA))
  servidor.listen(5)
  print(f"[PC 2] Escuchando en puerto {PUERTO_ESCUCHA}...")

  while True:
    conexion, direccion = servidor.accept()
    with conexion:
      partes = []
      while parte := conexion.recv(4096):
        partes.append(parte)
      if not partes:
        continue

      recibido = b"".join(partes).decode("utf-8")
      print(f"[PC 2] Recibido de {direccion[0]}")
      transformado = transformar(recibido)

      try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as cliente:
          cliente.connect((HOST_PC3, PUERTO_PC3))
          cliente.sendall(transformado.encode("utf-8"))
        print(f"[PC 2] Enviado a {HOST_PC3}")
      except OSError as error:
        print(f"[PC 2] No se pudo enviar a la PC 3: {error}")