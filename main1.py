from datetime import datetime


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

#Validades
def verificarValidades(listaProdutos, historicoAlertas, dataHoje):
    print("-" * 30 + "VERIFICAÇÃO DE VALIDADES" + "-" * 30)
    historicoAlertas.clear()

    if(len(listaProdutos) == 0):
        print("\nNenhum produto cadastrado")
    else:
        for produto in listaProdutos:
            # Ponto de revisão: testar quando produto["validade"] é anterior, igual ou posterior a dataHoje
            diasRestantes = (produto["validade"] - dataHoje).days

            if(diasRestantes < 0):
                statusAtual = "VENCIDO"
                acaoRecomendada = "Alerta Crítico: Descartar!"
            elif(diasRestantes <= 7):
                statusAtual = "CRÍTICO"
                acaoRecomendada = "Criar Promoção!"
            elif(diasRestantes <= 30):
                statusAtual = "ATENÇÃO"
                acaoRecomendada = "Priorizar reposição"
            else:
                statusAtual = "OK"
                acaoRecomendada = "Dentro do prazo"

            registroAlerta = {
                "nome": produto["nome"],
                "quantidade": produto["quantidade"],
                "dias": diasRestantes,
                "status": statusAtual,
                "acao": acaoRecomendada
            }
            historicoAlertas.append(registroAlerta)

            dataFormatada = produto["validade"].strftime("%d/%m/%Y")
            print("\nProduto: " + produto["nome"] + " | Cat: " + produto["categoria"] + " | Qtd: " + str(produto["quantidade"]))
            print("Validade: " + dataFormatada + " | Dias restantes: " + str(diasRestantes) + " | Status: " + statusAtual)
            print("Ação: " + acaoRecomendada)


#Resumo
def resumoEstoque(listaProdutos, dataHoje):
    print("-" * 30 + "RESUMO DO ESTOQUE" + "-" * 30)
    if(len(listaProdutos) == 0):
        print("\nNenhum produto cadastrado.")
    else:
        totalUnidades = 0
        qtdVencidos = 0
        qtdCriticos = 0
        qtdAtencao = 0
        qtdOk = 0

        for produto in listaProdutos:
            totalUnidades = totalUnidades + produto["quantidade"]
            diasRestantes = (produto["validade"] - dataHoje).days

            if(diasRestantes < 0):
                qtdVencidos = qtdVencidos + 1
            elif(diasRestantes <= 7):
                qtdCriticos = qtdCriticos + 1
            elif(diasRestantes <= 30):
                qtdAtencao = qtdAtencao + 1
            else:
                qtdOk = qtdOk + 1

        print("\nTotal de produtos cadastrados: " + str(len(listaProdutos)))
        print("Total de unidades em estoque: " + str(totalUnidades))
        
        print("VENCIDOS: " + str(qtdVencidos) + " | CRÍTICOS: " + str(qtdCriticos) + " | ATENÇÃO: " + str(qtdAtencao) + " | OK: " + str(qtdOk))


#Principal

print("-" * 30 + "CONTROLE DE VALIDADE DE PRODUTOS" + "-" * 30)

listaProdutos = []
historicoAlertas = []
dataHoje = datetime.today().date()

menuPrincipal = "\nSELECIONE UMA OPÇÃO:\n1- CADASTRAR PRODUTO\n2- VERIFICAR VALIDADES\n3- BUSCAR PRODUTO\n4- ATUALIZAR OU REMOVER PRODUTO\n5- RESUMO DO ESTOQUE\n6- SAIR\n"
opcaoMenu = input("\nOLÁ! SEJA BEM-VINDO AO SISTEMA!\n" + menuPrincipal).strip()

while(opcaoMenu != "1" and opcaoMenu != "2" and opcaoMenu != "3" and opcaoMenu != "4" and opcaoMenu != "5" and opcaoMenu != "6"):
    opcaoMenu = input("\nOPÇÃO INVÁLIDA! TENTE NOVAMENTE.\n" + menuPrincipal).strip()

while(opcaoMenu in ("1", "2", "3", "4", "5", "6")):

    match opcaoMenu:
        case "1":
            cadastrarProduto(listaProdutos)
            opcaoMenu = input(menuPrincipal).strip()

        case "2":
            verificarValidades(listaProdutos, historicoAlertas, dataHoje)
            opcaoMenu = input(menuPrincipal).strip()

        case "3":
            buscarProduto(listaProdutos, dataHoje)
            opcaoMenu = input(menuPrincipal).strip()

        case "4":
            atualizarOuRemoverProduto(listaProdutos)
            opcaoMenu = input(menuPrincipal).strip()

        case "5":
            resumoEstoque(listaProdutos, dataHoje)
            opcaoMenu = input(menuPrincipal).strip()

        case "6":
            print("\nATÉ MAIS! OBRIGADO POR USAR O SISTEMA.")
            break

    while(opcaoMenu != "1" and opcaoMenu != "2" and opcaoMenu != "3" and opcaoMenu != "4" and opcaoMenu != "5" and opcaoMenu != "6"):
        opcaoMenu = input("\nOPÇÃO INVÁLIDA! TENTE NOVAMENTE.\n" + menuPrincipal).strip()

