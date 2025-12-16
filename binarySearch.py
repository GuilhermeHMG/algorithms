# Algoritmo muito mais rápido conforme os dados crescem.

def pesquisa_binaria(lista, item):
    baixo = 0                                               # Baixo acompanha a parte da lista que estamos procurando
    alto = len(lista) - 1                                   # Alto acompanha a parte da lista que estamos procurando
    passos = 0

    while baixo <= alto:                                    # Enquanto ainda não conseguiu chegar a um único elemento...
        passos += 1
        meio = (baixo + alto) // 2                          # ...verifica o elemento central
        chute = lista[meio]
        if chute == item:                                   # Acha o item
            print(f"Encontrado em {passos} passos")
            return meio
        if chute > item:                                    # O chute foi muito alto
            alto = meio - 1
        else:                                               # O chute foi muito baixo
            baixo = meio + 1

    print(f"Não encontrado após {passos} passos")
    return None                                             # O item não existe

minha_lista = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20]           # Vamos testá-lo!

print(pesquisa_binaria(minha_lista, 18)) # => 1              Lembre-se, as listas começam no 0. O próximo endereço tem índice 1.
print(pesquisa_binaria(minha_lista, -1)) # => None           Aqui percorre a mesma quantidade de passos. "None" significa nulo em Python. Ele indica que o item não foi encontrado.