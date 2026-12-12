from datetime import date
from cadastro import cadastrarProduto
from validades import verificarValidades
from busca import buscarProduto
from atualizar_remover import atualizarOuRemoverProduto
from resumo import resumoEstoque
from datetime import datetime

#Cadatro Produtos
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
#teste 

print("-" * 30 + "CONTROLE DE VALIDADE DE PRODUTOS" + "-" * 30)

listaProdutos = []
historicoAlertas = []
dataHoje = date.today()

menuPrincipal = "\nSELECIONE UMA OPÇÃO:\n1- CADASTRAR PRODUTO\n2- VERIFICAR VALIDADES\n3- BUSCAR PRODUTO\n4- ATUALIZAR OU REMOVER PRODUTO\n5- RESUMO DO ESTOQUE\n6- SAIR\n"
opcaoMenu = input("\nOLÁ! SEJA BEM-VINDO AO SISTEMA!\n" + menuPrincipal)

while(opcaoMenu != "1" and opcaoMenu != "2" and opcaoMenu != "3" and opcaoMenu != "4" and opcaoMenu != "5" and opcaoMenu != "6"):
    opcaoMenu = input("\nOPÇÃO INVÁLIDA! TENTE NOVAMENTE.\n" + menuPrincipal)

while(opcaoMenu >= "1" and opcaoMenu <= "6"):

    match opcaoMenu:
        case "1":
            cadastrarProduto(listaProdutos)
            opcaoMenu = input(menuPrincipal)

        case "2":
            verificarValidades(listaProdutos, historicoAlertas, dataHoje)
            opcaoMenu = input(menuPrincipal)

        case "3":
            buscarProduto(listaProdutos, dataHoje)
            opcaoMenu = input(menuPrincipal)

        case "4":
            atualizarOuRemoverProduto(listaProdutos)
            opcaoMenu = input(menuPrincipal)

        case "5":
            resumoEstoque(listaProdutos, dataHoje)
            opcaoMenu = input(menuPrincipal)

        case "6":
            print("\nATÉ MAIS! OBRIGADO POR USAR O SISTEMA.")
            break
