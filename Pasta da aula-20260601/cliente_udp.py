#!/usr/bin/env python3


import socket

SERVIDOR_IP  = "192.168.14.5"
PORTA        = 9090
BUF_SIZE     = 1024
TIMEOUT_SEG  = 3    # aguarda resposta por 3 segundos


def main() -> None:
   
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sock:
        print("[CLIENTE UDP] Socket criado.")

        
        sock.settimeout(TIMEOUT_SEG)

        print(f"[CLIENTE UDP] Configurado para {SERVIDOR_IP}:{PORTA}.")
        print('Digite mensagens (ou "sair" para encerrar).\n')

       
        while True:
            try:
                mensagem = input("Você > ")
            except EOFError:
                break

            if mensagem.lower() == "sair":
                print("[CLIENTE UDP] Encerrando.")
                break

            if not mensagem.strip():
                continue

            
            dados = mensagem.encode("utf-8")
            enviados = sock.sendto(dados, (SERVIDOR_IP, PORTA))
            print(f"[CLIENTE UDP] Enviado: {enviados} bytes.")

           
            try:
                resposta, _ = sock.recvfrom(BUF_SIZE)
                print(f'Servidor > "{resposta.decode("utf-8")}" ({len(resposta)} bytes)\n')
            except socket.timeout:
                print(f"[CLIENTE UDP] Sem resposta do servidor (timeout de {TIMEOUT_SEG}s).\n")

    print("[CLIENTE UDP] Socket fechado.")


if __name__ == "__main__":
    main()
