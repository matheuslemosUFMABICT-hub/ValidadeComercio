#Cadatro Produtos
def cadastrarProduto(listaProdutos):
    print("-" * 30 + "CADASTRO DE PRODUTO" + "-" * 30)
    nomeProd = input("\nDIGITE O NOME DO PRODUTO: ").strip()
    while(nomeProd == ""):
        nomeProd = input("NOME INVÁLIDO! DIGITE O NOME DO PRODUTO: ").strip()

    categoriaProd = input("DIGITE A CATEGORIA (ex: Laticinios, Padaria, Bebidas): ").strip()
    while(categoriaProd == ""):
        categoriaProd = input("CATEGORIA INVÁLIDA! DIGITE A CATEGORIA (ex: Laticinios, Padaria, Bebidas): ").strip()

    while True:
        try:
            qtdProd = int(input("DIGITE A QUANTIDADE: "))
            if(qtdProd < 0):
                print("QUANTIDADE NÃO PODE SER NEGATIVA!")
            else:
                break
        except ValueError:
            print("ENTRADA INVÁLIDA! DIGITE UM NÚMERO INTEIRO.")

    while True:
        dataValidadeTexto = input("DIGITE A DATA DE VALIDADE (DD/MM/AAAA): ").strip()
        try:
            dataValidadeObj = datetime.strptime(dataValidadeTexto, "%d/%m/%Y").date()
            break
        except ValueError:
            print("DATA INVÁLIDA! USE O FORMATO DD/MM/AAAA.")

    novoProduto = {
        "nome": nomeProd,
        "categoria": categoriaProd,
        "quantidade": qtdProd,
        "validade": dataValidadeObj
    }
    listaProdutos.append(novoProduto)
    print("\nPRODUTO '" + nomeProd + "' ADICIONADO COM SUCESSO!")

    opcaoContinuar = input("\nDESEJA CADASTRAR OUTRO PRODUTO?\n1- SIM\n2- NÃO\n").strip()
    while(opcaoContinuar != "1" and opcaoContinuar != "2"):
        opcaoContinuar = input("OPÇÃO INVÁLIDA! DIGITE 1 PARA SIM OU 2 PARA NÃO: ").strip()

    while(opcaoContinuar == "1"):
        nomeProd = input("\nDIGITE O NOME DO PRODUTO: ").strip()
        while(nomeProd == ""):
            nomeProd = input("NOME INVÁLIDO! DIGITE O NOME DO PRODUTO: ").strip()

        categoriaProd = input("DIGITE A CATEGORIA: ").strip()
        while(categoriaProd == ""):
            categoriaProd = input("CATEGORIA INVÁLIDA! DIGITE A CATEGORIA: ").strip()

        while True:
            try:
                qtdProd = int(input("DIGITE A QUANTIDADE: "))
                if(qtdProd < 0):
                    print("QUANTIDADE NÃO PODE SER NEGATIVA!")
                else:
                    break
            except ValueError:
                print("ENTRADA INVÁLIDA! DIGITE UM NÚMERO INTEIRO.")

        # Ponto de revisão: conferir se data inválida ou quantidade negativa quebra aqui
        while True:
            dataValidadeTexto = input("DIGITE A DATA DE VALIDADE (DD/MM/AAAA): ").strip()
            try:
                dataValidadeObj = datetime.strptime(dataValidadeTexto, "%d/%m/%Y").date()
                break
            except ValueError:
                print("DATA INVÁLIDA! USE O FORMATO DD/MM/AAAA.")

        listaProdutos.append({
            "nome": nomeProd,
            "categoria": categoriaProd,
            "quantidade": qtdProd,
            "validade": dataValidadeObj
        })
        print("\nPRODUTO ADICIONADO!")
        opcaoContinuar = input("\nDESEJA CADASTRAR OUTRO PRODUTO?\n1- SIM\n2- NÃO\n").strip()
        while(opcaoContinuar != "1" and opcaoContinuar != "2"):
            opcaoContinuar = input("OPÇÃO INVÁLIDA! DIGITE 1 PARA SIM OU 2 PARA NÃO: ").strip()
