from datetime import date
from cadastro import cadastrarProduto
from validades import verificarValidades
from busca import buscarProduto
from atualizar_remover import atualizarOuRemoverProduto
from resumo import resumoEstoque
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
