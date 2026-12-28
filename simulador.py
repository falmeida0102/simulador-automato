estados = ["q0", "q1", "q2", "q3", "q4"]
alfabeto = ["f", "i", "l", "p", "e"]
inicio = "q0"
final = ["q4"]

transicoes = {
    ("q0", "f"): "q1",
    ("q1", "i"): "q2",
    ("q2", "l"): "q2",
    ("q2", "i"): "q2",
    ("q2", "p"): "q3",
    ("q3", "e"): "q4",
}


def simular(palavra):
    estado_at = inicio
    print("Estado inicial:", estado_at)
    for letra in palavra:
        if letra not in alfabeto:
            print("Símbolo fora do alfabeto:", letra)
            return False
        if (estado_at, letra) not in transicoes:
            print("Transição inexistente:", estado_at, "com", letra)
            return False
        estado_at = transicoes[(estado_at, letra)]
        print(letra, "->", estado_at)
    if estado_at not in final:
        print("Terminou em", estado_at, "que não é estado final")
    return estado_at in final


while True:
    palavra = input("Digite uma palavra para o teste "
    "(ou digite: 'sair' para encerrar o programa): ")
    if palavra == "sair":
        break
    resultado = simular(palavra)
    if resultado:
        print("Aceita")
    else:
        print("Não aceita")
