from datetime import datetime, date

print("-"*30+"CONTROLE DE VALIDADE DE PRODUTOS"+"-"*30)

listaProdutos = []
historicoAlertas = []
dataHoje = date.today()

menuPrincipal = "\nSELECIONE UMA OPÇÃO:\n1- CADASTRAR PRODUTO\n2- VERIFICAR VALIDADES\n3- BUSCAR PRODUTO\n4- ATUALIZAR OU REMOVER PRODUTO\n5- RESUMO DO ESTOQUE\n6- SAIR\n"
opcaoMenu = input("\nOLÁ! SEJA BEM-VINDO AO SISTEMA!\n"+menuPrincipal)

while(opcaoMenu!="1" and opcaoMenu!="2" and opcaoMenu!="3" and opcaoMenu!="4" and opcaoMenu!="5" and opcaoMenu!="6"):
    opcaoMenu = input("\nOPÇÃO INVÁLIDA! TENTE NOVAMENTE.\n"+menuPrincipal)

while(opcaoMenu>="1" and opcaoMenu<="6"):

    match opcaoMenu:
        case "1":
            print("-"*30+"CADASTRO DE PRODUTO"+"-"*30)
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
            print("\nPRODUTO '"+nomeProd+"' ADICIONADO COM SUCESSO!")

            opcaoContinuar = input("\nDESEJA CADASTRAR OUTRO PRODUTO?\n1- SIM\n2- NÃO\n").strip()
            while(opcaoContinuar=="1"):
                nomeProd = input("\nDIGITE O NOME DO PRODUTO: ").strip()
                categoriaProd = input("DIGITE A CATEGORIA: ").strip()
                qtdProd = int(input("DIGITE A QUANTIDADE: "))
                dataValidadeTexto = input("DIGITE A DATA DE VALIDADE (DD/MM/AAAA): ").strip()
                dataValidadeObj = datetime.strptime(dataValidadeTexto, "%d/%m/%Y").date()

                listaProdutos.append({
                    "nome": nomeProd,
                    "categoria": categoriaProd,
                    "quantidade": qtdProd,
                    "validade": dataValidadeObj
                })
                print("\nPRODUTO ADICIONADO!")
                opcaoContinuar = input("\nDESEJA CADASTRAR OUTRO PRODUTO?\n1- SIM\n2- NÃO\n").strip()

            opcaoMenu = input(menuPrincipal)

        case "2":
            print("-"*30+"VERIFICAÇÃO DE VALIDADES"+"-"*30)
            historicoAlertas.clear()

            if(len(listaProdutos)==0):
                print("\nNenhum produto cadastrado")
            else:
                for produto in listaProdutos:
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
                    print("\nProduto: "+produto["nome"]+" | Cat: "+produto["categoria"]+" | Qtd: "+str(produto["quantidade"]))
                    print("Validade: "+dataFormatada+" | Dias restantes: "+str(diasRestantes)+" | Status: "+statusAtual)
                    print("Ação: "+acaoRecomendada)

            opcaoMenu = input(menuPrincipal)

        case "3":
            print("-"*30+"BUSCAR PRODUTO"+"-"*30)
            if(len(listaProdutos)==0):
                print("\nNenhum produto cadastrado para buscar.")
            else:
                termoBusca = input("\nDIGITE O NOME DO PRODUTO PARA BUSCAR: ").strip().lower()
                encontrados = []

                for produto in listaProdutos:
                    if(termoBusca in produto["nome"].lower()):
                        encontrados.append(produto)

                if(len(encontrados)==0):
                    print("\nNENHUM PRODUTO ENCONTRADO COM ESSE NOME.")
                else:
                    print("\nPRODUTOS ENCONTRADOS ("+str(len(encontrados))+"):")
                    for item in encontrados:
                        diasRestantes = (item["validade"] - dataHoje).days
                        print("- "+item["nome"]+" | Qtd: "+str(item["quantidade"])+" | Validade: "+item["validade"].strftime("%d/%m/%Y")+" | Dias: "+str(diasRestantes))

            opcaoMenu = input(menuPrincipal)

        case "4":
            print("-"*30+"ATUALIZAR OU REMOVER PRODUTO"+"-"*30)
            if(len(listaProdutos)==0):
                print("\nEstoque vazio! Nada para atualizar ou remover.")
            else:
                for indice in range(len(listaProdutos)):
                    prod = listaProdutos[indice]
                    print(str(indice+1)+"- "+prod["nome"]+" (Qtd: "+str(prod["quantidade"])+", Val: "+prod["validade"].strftime("%d/%m/%Y")+")")

                subOpcao = input("\n1- ATUALIZAR QUANTIDADE\n2- REMOVER PRODUTO\n3- VOLTAR\n").strip()

                if(subOpcao=="1"):
                    idx = int(input("DIGITE O NÚMERO DO PRODUTO: ")) - 1
                    novaQtd = int(input("DIGITE A NOVA QUANTIDADE: "))
                    listaProdutos[idx]["quantidade"] = novaQtd
                    print("\nQUANTIDADE ATUALIZADA COM SUCESSO!")
                elif(subOpcao=="2"):
                    idx = int(input("DIGITE O NÚMERO DO PRODUTO PARA REMOVER: ")) - 1
                    removido = listaProdutos.pop(idx)
                    print("\nPRODUTO '"+removido["nome"]+"' REMOVIDO DO ESTOQUE!")

            opcaoMenu = input(menuPrincipal)

        case "5":
            print("-"*30+"RESUMO DO ESTOQUE"+"-"*30)
            if(len(listaProdutos)==0):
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

                print("\nTotal de produtos cadastrados: "+str(len(listaProdutos)))
                print("Total de unidades em estoque: "+str(totalUnidades))
                print("VENCIDOS: "+str(qtdVencidos)+" | CRÍTICOS: "+str(qtdCriticos)+" | ATENÇÃO: "+str(qtdAtencao)+" | OK: "+str(qtdOk))

            opcaoMenu = input(menuPrincipal)

        case "6":
            print("\nATÉ MAIS! OBRIGADO POR USAR O SISTEMA.")
            break