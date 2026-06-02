
import socket

SERVIDOR_IP = "192.168.14.5"   # mude para IP remoto se necessário
PORTA       = 65111
BUF_SIZE    = 1024


def main() -> None:
   
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        print("[CLIENTE] Socket criado.")

        print(f"[CLIENTE] Conectando a {SERVIDOR_IP}:{PORTA}...")
        sock.connect((SERVIDOR_IP, PORTA))
        print('[CLIENTE] Conectado! Digite mensagens (ou "sair" para encerrar).\n')

        while True:
            try:
                mensagem = input("Você > ")
            except EOFError:
                break   # Ctrl+D

            if mensagem.lower() == "sair":
                print("[CLIENTE] Encerrando conexão.")
                break

            if not mensagem.strip():
                continue    # ignora linha vazia

            dados = mensagem.encode("utf-8")
            sock.sendall(dados)
            print(f"[CLIENTE] Enviado: {len(dados)} bytes.")

            resposta = sock.recv(BUF_SIZE)
            if not resposta:
                print("[CLIENTE] Servidor encerrou a conexão.")
                break

            print(f'Servidor > "{resposta.decode("utf-8")}" ({len(resposta)} bytes)\n')

    print("[CLIENTE] Socket fechado. Até logo!")


if __name__ == "__main__":
    main()
