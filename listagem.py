#Listagem
def atualizarOuRemoverProduto(listaProdutos):
    print("-" * 30 + "ATUALIZAR OU REMOVER PRODUTO" + "-" * 30)
    if(len(listaProdutos) == 0):
        print("\nEstoque vazio! Nada para atualizar ou remover.")
    else:
        for indice in range(len(listaProdutos)):
            prod = listaProdutos[indice]
            print(str(indice + 1) + "- " + prod["nome"] + " (Qtd: " + str(prod["quantidade"]) + ", Val: " + prod["validade"].strftime("%d/%m/%Y") + ")")

        subOpcao = input("\n1- ATUALIZAR QUANTIDADE\n2- REMOVER PRODUTO\n3- VOLTAR\n").strip()
        while(subOpcao != "1" and subOpcao != "2" and subOpcao != "3"):
            subOpcao = input("OPÇÃO INVÁLIDA! DIGITE 1, 2 OU 3: ").strip()

        if(subOpcao == "1"):
            # Ponto de revisão: o que acontece se digitar um número fora da lista?
            while True:
                try:
                    idx = int(input("DIGITE O NÚMERO DO PRODUTO: ")) - 1
                    if(idx < 0 or idx >= len(listaProdutos)):
                        print("NÚMERO DE PRODUTO INVÁLIDO!")
                    else:
                        break
                except ValueError:
                    print("ENTRADA INVÁLIDA! DIGITE UM NÚMERO INTEIRO.")
            while True:
                try:
                    novaQtd = int(input("DIGITE A NOVA QUANTIDADE: "))
                    if(novaQtd < 0):
                        print("QUANTIDADE NÃO PODE SER NEGATIVA!")
                    else:
                        break
                except ValueError:
                    print("ENTRADA INVÁLIDA! DIGITE UM NÚMERO INTEIRO.")
            listaProdutos[idx]["quantidade"] = novaQtd
            print("\nQUANTIDADE ATUALIZADA COM SUCESSO!")
        elif(subOpcao == "2"):
            while True:
                try:
                    idx = int(input("DIGITE O NÚMERO DO PRODUTO PARA REMOVER: ")) - 1
                    if(idx < 0 or idx >= len(listaProdutos)):
                        print("NÚMERO DE PRODUTO INVÁLIDO!")
                    else:
                        break
                except ValueError:
                    print("ENTRADA INVÁLIDA! DIGITE UM NÚMERO INTEIRO.")
            removido = listaProdutos.pop(idx)
            print("\nPRODUTO '" + removido["nome"] + "' REMOVIDO DO ESTOQUE!")
