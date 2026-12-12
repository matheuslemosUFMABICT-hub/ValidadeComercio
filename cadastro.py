from datetime import datetime

def cadastrarProduto(listaProdutos):
    print("-" * 30 + "CADASTRO DE PRODUTO" + "-" * 30)
    nomeProd = input("\nDIGITE O NOME DO PRODUTO: ").strip()
    categoriaProd = input("DIGITE A CATEGORIA (ex: Laticinios, Padaria, Bebidas): ").strip()
    qtdProd = int(input("DIGITE A QUANTIDADE: "))
    dataValidadeTexto = input("DIGITE A DATA DE VALIDADE (DD/MM/AAAA): ").strip()

    dataValidadeObj = datetime.strptime(dataValidadeTexto, "%d/%m/%Y").date()

    novoProduto = {
        "nome": nomeProd,
        "categoria": categoriaProd,
        "quantidade": qtdProd,
        "validade": dataValidadeObj
    }
    listaProdutos.append(novoProduto)
    print("\nPRODUTO '" + nomeProd + "' ADICIONADO COM SUCESSO!")

    opcaoContinuar = input("\nDESEJA CADASTRAR OUTRO PRODUTO?\n1- SIM\n2- NÃO\n").strip()
    while(opcaoContinuar == "1"):
        nomeProd = input("\nDIGITE O NOME DO PRODUTO: ").strip()
        categoriaProd = input("DIGITE A CATEGORIA: ").strip()
        qtdProd = int(input("DIGITE A QUANTIDADE: "))
        dataValidadeTexto = input("DIGITE A DATA DE VALIDADE (DD/MM/AAAA): ").strip()
        # Ponto de revisão: conferir se data inválida ou quantidade negativa quebra aqui
        dataValidadeObj = datetime.strptime(dataValidadeTexto, "%d/%m/%Y").date()

        listaProdutos.append({
            "nome": nomeProd,
            "categoria": categoriaProd,
            "quantidade": qtdProd,
            "validade": dataValidadeObj
        })
        print("\nPRODUTO ADICIONADO!")
        opcaoContinuar = input("\nDESEJA CADASTRAR OUTRO PRODUTO?\n1- SIM\n2- NÃO\n").strip()
