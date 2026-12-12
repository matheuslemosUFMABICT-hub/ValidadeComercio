def atualizarOuRemoverProduto(listaProdutos):
    print("-" * 30 + "ATUALIZAR OU REMOVER PRODUTO" + "-" * 30)
    if(len(listaProdutos) == 0):
        print("\nEstoque vazio! Nada para atualizar ou remover.")
    else:
        for indice in range(len(listaProdutos)):
            prod = listaProdutos[indice]
            print(str(indice + 1) + "- " + prod["nome"] + " (Qtd: " + str(prod["quantidade"]) + ", Val: " + prod["validade"].strftime("%d/%m/%Y") + ")")

        subOpcao = input("\n1- ATUALIZAR QUANTIDADE\n2- REMOVER PRODUTO\n3- VOLTAR\n").strip()

        if(subOpcao == "1"):
            idx = int(input("DIGITE O NÚMERO DO PRODUTO: ")) - 1
            novaQtd = int(input("DIGITE A NOVA QUANTIDADE: "))
            # Ponto de revisão: o que acontece se digitar um número fora da lista?
            listaProdutos[idx]["quantidade"] = novaQtd
            print("\nQUANTIDADE ATUALIZADA COM SUCESSO!")
        elif(subOpcao == "2"):
            idx = int(input("DIGITE O NÚMERO DO PRODUTO PARA REMOVER: ")) - 1
            removido = listaProdutos.pop(idx)
            print("\nPRODUTO '" + removido["nome"] + "' REMOVIDO DO ESTOQUE!")
