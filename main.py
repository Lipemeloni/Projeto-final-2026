print("QUIZ DE MATEMÁTICA!\n")

perguntas = {
    "fácil": [
        ("Qual é o resultado de 2 + 2?: ", "4"),
        ("Qual é o resultado de 5 - 3?: ", "2"),
        ("Qual é o resultado de 3 * 3?: ", "9"),
    ],
    "médio": [
        ("Qual é o resultado de 12 / 4?: ", "3"),
        ("Qual é o resultado de 7 * 6?: ", "42"),
        ("Qual é o resultado de 15 - 9?: ", "6"),
    ],
    "difícil": [
        ("Qual é o resultado de 25 * 4?: ", "100"),
        ("Qual é o resultado de 144 / 12?: ", "12"),
        ("Qual é o resultado de 81 - 27?: ", "54"),
    ],
}

nivel = input("Escolha uma dificuldade (Fácil - Médio - Difícil): ").strip().casefold()

if nivel in perguntas:
    acertos = 0
    for pergunta, resposta_correta in perguntas[nivel]:
        resposta = input(pergunta).strip()
        if resposta == resposta_correta:
            print("Parabéns! Resposta correta.")
            acertos += 1
        else:
            print(f"Resposta incorreta ou inválida. A resposta correta é {resposta_correta}.")

    print(f"Nível {nivel}: Você acertou {acertos}/3 das perguntas, ou seja, acertou {acertos} das 3 perguntas!")
else:
    print("Nível inválido. Escolha Fácil, Médio ou Difícil.")
