import socket

HOST = '192.168.14.5'  
PORT = 65432        

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.connect((HOST, PORT))
    while True:
        msg = input("Digite uma mensagem (ou 'sair' para encerrar): ")
        if msg.lower() == 'sair':
            break
        s.sendall(msg.encode())
        data = s.recv(1024)
        print(f"Eco do servidor: {data.decode()}")