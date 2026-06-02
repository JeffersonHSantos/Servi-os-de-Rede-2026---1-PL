import socket

HOST = '127.0.0.1'
PORT = 7000

cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
cliente.connect((HOST, PORT))

while True:
    operacao = input("Digite a operação (ou 'sair'): ")

    if operacao.lower() == "sair":
        break

    cliente.send(operacao.encode())

    resposta = cliente.recv(1024).decode()

    print("Resultado:", resposta)

cliente.close()

print("Conexão encerrada.")