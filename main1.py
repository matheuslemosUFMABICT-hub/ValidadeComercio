from datetime import datetime

#Cadatro Produtos

    
#Listagem


#Buscar Produto


#Validades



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

