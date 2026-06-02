#!/usr/bin/env python3
import socket

PORTA        = 8080
TAMANHO_FILA = 5      # máx. conexões pendentes em listen()
BUF_SIZE     = 1024


def trata_cliente(conn: socket.socket, endereco: tuple) -> None:
    """Recebe mensagens de um cliente conectado e as ecoa de volta."""
    ip, porta_cliente = endereco
    print(f"[SERVIDOR] Cliente conectado: {ip}:{porta_cliente}")

    # Usamos `with` para garantir que o socket seja fechado ao sair
    with conn:
        while True:
    
            dados = conn.recv(BUF_SIZE)

            if not dados:
                print(f"[SERVIDOR] Cliente {ip} desconectou.")
                break

            mensagem = dados.decode("utf-8")
            print(f'[SERVIDOR] Recebido de {ip}: "{mensagem}" ({len(dados)} bytes)')

           
            conn.sendall(dados)
            print(f"[SERVIDOR] Ecoado {len(dados)} bytes para {ip}.")


def main() -> None:
  
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock_servidor:
        print(f"[SERVIDOR] Socket criado.")

        sock_servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

        sock_servidor.bind(("", PORTA))
        print(f"[SERVIDOR] Bind realizado na porta {PORTA}.")

        sock_servidor.listen(TAMANHO_FILA)
        print(f"[SERVIDOR] Aguardando conexões na porta {PORTA}...\n")

        while True:
            conn, endereco = sock_servidor.accept()
            trata_cliente(conn, endereco)


if __name__ == "__main__":
    main()
