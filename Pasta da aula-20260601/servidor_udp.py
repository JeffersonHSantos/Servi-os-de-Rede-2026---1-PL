#!/usr/bin/env python3
"""
servidor_udp.py — Servidor de Eco UDP
Aula: Programação com Sockets

Funcionamento:
  - Escuta na porta 9090 (UDP)
  - Recebe datagramas de qualquer cliente
  - Ecoa o conteúdo de volta ao remetente

Diferenças em relação ao TCP:
  - Não há listen() nem accept() — sem conexão
  - recvfrom() retorna também o endereço do remetente
  - sendto() inclui o endereço de destino a cada chamada
  - Cada datagrama é independente dos demais

Execução: python3 servidor_udp.py
"""

import socket

PORTA    = 9090
BUF_SIZE = 1024


def main() -> None:
    # -------------------------------------------------------
    # PASSO 1: Criar socket UDP
    #   SOCK_DGRAM → protocolo UDP (sem conexão)
    # -------------------------------------------------------
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sock:
        print("[SERVIDOR UDP] Socket criado.")

        sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

        # -------------------------------------------------------
        # PASSO 2: Bind — UDP também precisa de bind no servidor
        # -------------------------------------------------------
        sock.bind(("", PORTA))
        print(f"[SERVIDOR UDP] Aguardando datagramas na porta {PORTA}...\n")

        # -------------------------------------------------------
        # PASSO 3: Loop de recepção
        # recvfrom() retorna (dados, (ip_cliente, porta_cliente))
        # O endereço do remetente é essencial pois não há conexão.
        # -------------------------------------------------------
        while True:
            dados, endereco_cliente = sock.recvfrom(BUF_SIZE)
            ip, porta_cliente = endereco_cliente

            mensagem = dados.decode("utf-8")
            print(f'[SERVIDOR UDP] Recebido de {ip}:{porta_cliente} → "{mensagem}" ({len(dados)} bytes)')

            # -----------------------------------------------
            # Eco: devolve o datagrama ao remetente usando sendto()
            # -----------------------------------------------
            enviados = sock.sendto(dados, endereco_cliente)
            print(f"[SERVIDOR UDP] Ecoado {enviados} bytes para {ip}:{porta_cliente}.\n")


if __name__ == "__main__":
    main()
