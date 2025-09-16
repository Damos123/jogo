def computador_escolhe_jogada(n, m):
    """Retorna o número de peças que o computador deve retirar.

    Estratégia: deixar sempre múltiplos de (m+1) ao usuário. Se não for possível,
    retira o máximo (m) ou o que restar se n < m.
    """
    # se restam menos ou igual a m peças, tira todas e ganha
    if n <= m:
        return n

    # tenta deixar múltiplo de (m+1)
    alvo = (m + 1)
    # busca r entre 1 e m tal que (n - r) % (m+1) == 0
    for r in range(1, m + 1):
        if (n - r) % alvo == 0:
            return r

    # não encontrou, remove o máximo permitido
    return m


def usuario_escolhe_jogada(n, m):
    """Solicita ao usuário uma jogada válida e a retorna."""
    while True:
        try:
            jogada = int(input())
        except Exception:
            print("Jogada inválida! Tente de novo.")
            continue

        if 1 <= jogada <= m and jogada <= n:
            return jogada
        else:
            print("Jogada inválida! Tente de novo.")


def partida():
    """Executa uma única partida do NIM.

    Lê n e m do usuário (usando input()), escolhe quem começa e alterna jogadas
    até o fim, imprimindo mensagens pedidas.
    """
    # ler valores de n e m
    n = None
    m = None
    while n is None:
        try:
            n = int(input())
        except Exception:
            print("Entrada inválida. Informe um número inteiro para n.")

    while m is None:
        try:
            m = int(input())
        except Exception:
            print("Entrada inválida. Informe um número inteiro para m.")

    # determinar quem começa
    if n % (m + 1) == 0:
        print("Você começa!")
        vez_computador = False
    else:
        print("Computador começa!")
        vez_computador = True

    pecas = n
    # jogo
    while pecas > 0:
        if vez_computador:
            jog = computador_escolhe_jogada(pecas, m)
            pecas -= jog
            if jog == 1:
                print(f"O computador tirou 1 peça.")
            else:
                print(f"O computador tirou {jog} peças.")

            if pecas == 0:
                print("O computador ganhou!")
                return "computador"
            else:
                if pecas == 1:
                    print("Agora resta apenas 1 peça no tabuleiro.")
                else:
                    print(f"Agora restam {pecas} peças no tabuleiro.")

            vez_computador = False
        else:
            jog = usuario_escolhe_jogada(pecas, m)
            pecas -= jog
            if jog == 1:
                print("Você tirou 1 peça.")
            else:
                print(f"Você tirou {jog} peças.")

            if pecas == 0:
                print("Você ganhou!")
                return "usuario"
            else:
                if pecas == 1:
                    print("Agora resta apenas 1 peça no tabuleiro.")
                else:
                    print(f"Agora restam {pecas} peças no tabuleiro.")

            vez_computador = True


def campeonato():
    """Realiza três partidas e imprime o placar."""
    pontos_usuario = 0
    pontos_computador = 0

    for i in range(3):
        vencedor = partida()
        if vencedor == "usuario":
            pontos_usuario += 1
        else:
            pontos_computador += 1

    print(f"Placar: Você {pontos_usuario} X {pontos_computador} Computador")


def main():
    # menu inicial: pedir 1 ou 2
    escolha = None
    while escolha not in (1, 2):
        try:
            escolha = int(input())
        except Exception:
            print("Entrada inválida. Digite 1 ou 2.")

    if escolha == 1:
        partida()
    else:
        campeonato()


if __name__ == "__main__":
    main()
