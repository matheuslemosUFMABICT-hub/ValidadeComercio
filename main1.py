def resumoEstoque(listaProdutos, dataHoje):
    print("--" * 30 + "RESUMO DO ESTOQUE" + "--" * 30)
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
       
        # Ponto de revisão: conferir se soma de itens bate com totalUnidades ou só com total de produtos
        print("VENCIDOS: " + str(qtdVencidos) + " | CRÍTICOS: " + str(qtdCriticos) + " | ATENÇÃO: " + str(qtdAtencao) + " | OK: " + str(qtdOk))
