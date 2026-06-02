import socket
import re

HOST = '127.0.0.1'
PORT = 7000

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen()

print(f"Servidor ouvindo em {HOST}:{PORT}")

conn, addr = server.accept()

print(f"Cliente conectado: {addr[0]}")

while True:
    dados = conn.recv(1024).decode()

    if not dados:
        break

    print(f"Recebido: {dados}")

    try:
        resultado = str(eval(dados))
        print(f"Enviando resultado: {resultado}")
    except ZeroDivisionError:
        resultado = "Erro: Divisão por zero"
        print(resultado)
    except:
        resultado = "Erro: Operação inválida"
        print(resultado)

    conn.send(resultado.encode())

conn.close()
server.close()
print("Cliente desconectado.")