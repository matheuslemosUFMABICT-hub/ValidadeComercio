#Buscar Produto
def buscarProduto(listaProdutos, dataHoje):
    print("-" * 30 + "BUSCAR PRODUTO" + "-" * 30)
    if(len(listaProdutos) == 0):
        print("\nNenhum produto cadastrado para buscar.")
    else:
        termoBusca = input("\nDIGITE O NOME DO PRODUTO PARA BUSCAR: ").strip().lower()
        while(termoBusca == ""):
            termoBusca = input("TERMO INVÁLIDO! DIGITE O NOME DO PRODUTO PARA BUSCAR: ").strip().lower()
        encontrados = []

        for produto in listaProdutos:
            if(termoBusca in produto["nome"].lower()):
                encontrados.append(produto)

        if(len(encontrados) == 0):
            print("\nNENHUM PRODUTO ENCONTRADO COM ESSE NOME.")
        else:
            print("\nPRODUTOS ENCONTRADOS (" + str(len(encontrados)) + "):")
            for item in encontrados:
                diasRestantes = (item["validade"] - dataHoje).days
                # Ponto de revisão: conferir se exibe categoria também ou se já está no padrão
                print("- " + item["nome"] + " | Qtd: " + str(item["quantidade"]) + " | Validade: " + item["validade"].strftime("%d/%m/%Y") + " | Dias: " + str(diasRestantes))
