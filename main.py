from random import choice

tabuleiro = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
vitorias = [
    [(0, 0), (0, 1), (0, 2)],
    [(1, 0), (1, 1), (1, 2)],
    [(2, 0), (2, 1), (2, 2)],
    [(0, 0), (1, 0), (2, 0)],
    [(0, 1), (1, 1), (2, 1)],
    [(0, 2), (1, 2), (2, 2)],
    [(0, 0), (1, 1), (2, 2)],
    [(0, 2), (1, 1), (2, 0)],
]


def exibir(tabuleiro):
    borda = "+-------" * 3 + "+"
    vazio = "|       " * 3 + "|"
    print(borda)
    for linha in tabuleiro:
        print(vazio)
        print("".join(f"|   {c}   " for c in linha) + "|")
        print(vazio, borda, sep="\n")


def jogada_humano(tabuleiro):
    while True:
        entrada = input("Digite seu movimento (1-9): ").strip()
        if len(entrada) != 1 or entrada not in "123456789":
            print("Movimento inválido - Repita sua jogada.")
            continue
        r, c = divmod(int(entrada) - 1, 3)
        if tabuleiro[r][c] in ("X", "O"):
            print("Campo ocupado - Repita sua jogada.")
            continue
        tabuleiro[r][c] = "O"
        return


def livres(tabuleiro):
    return [
        (r, c) for r in range(3) for c in range(3) if tabuleiro[r][c] not in ("X", "O")
    ]


def venceu(tabuleiro, simbolo):
    return any(all(tabuleiro[r][c] == simbolo for r, c in linha) for linha in vitorias)


tabuleiro[1][1] = "X"
vencedor = None

while livres(tabuleiro):
    exibir(tabuleiro)
    jogada_humano(tabuleiro)
    if venceu(tabuleiro, "O"):
        vencedor = "jogador"
        break
    if not livres(tabuleiro):
        break
    r, c = choice(livres(tabuleiro))
    tabuleiro[r][c] = "X"
    if venceu(tabuleiro, "X"):
        vencedor = "maquina"
        break

exibir(tabuleiro)
mensagens = {
    "jogador": "Você venceu! Bora revanche?",
    "maquina": "Eu venci! Quer perder de novo?",
    None: "Empate! Bora jogar de novo?",
}
print(mensagens[vencedor])
