# Sistema de Validade para Comércios

Tema: Comércio
Componentes: 
1. Gabriel Cardozo Conceição
2. João Gabriel Souza Garcia
3. João Vitor Campos Coelho
4. Matheus Henrique Lemos Silva
5. Rafael Aguiar do Vale
6. Thiago Leite França

1) Etapa
Qual problema será resolvido?

O prejuízo financeiro e o desperdício de mercadorias em pequenos e médios comércios (mercearias, padarias, farmácias, minimercados) causados pela perda do prazo de validade dos produtos em estoque, além do risco à saúde do consumidor e multas sanitárias caso um item vencido seja vendido

Quem será beneficiado?

Comerciantes e gestores de estoque: Reduzem perdas financeiras, evitam multas da vigilância sanitária e conseguem criar promoções ("queima de estoque") antes que o produto vença.
Consumidores: Ganham segurança alimentar e acesso a produtos com descontos próximos ao vencimento

Como a contribuição pode contribuir?

Automatizando o controle manual (que geralmente é feito em cadernos ou planilhas estáticas). O sistema calcula automaticamente a diferença entre a data atual e a data de validade, classifica os produtos por nível de urgência e emite alertas antecipados para tomada de decisão.

2) Etapa
Decomposição do problema em partes :`
1- Cadastrar os produtos e suas respectivas datas de validade.
2- Obter a data atual do sistema
3-Calcular quantos dias faltam para cada produto vencer
4-classificar os produtos em categorias de risco
5- Exibir um relatório organizado para o comer ciante

Identificação de padrões :
Todos produtos possuem estruturas semelhantes (nome,lote e data de validade ) e passam pela mesma regra de verificação de validade : (Dias restantes) = (Data de validae) - (Data atual )  

Abstração : 
Para resolver o problema descartamos informações irrelevantes do produto e focamos apenas em nome do produto , data de validade e quantidade 
Definição de uma estratégica de solução : 
Criar um algoritmo baseado em estrutura de dados baseada em estruturas de repetições e estrutura condicionais . 

3) Etapa
Entrada : Nome do produto , quantidade , data de validade , e data atual
Processamento: Conversão das datas, subtração entre a data de validade e a data atual para obter os dias restantes, e comparação lógica desse resultado com faixas de alerta (ex: menor que 0 dias = vencido; até 7 dias = crítico).
Saídas: Lista categorizada exibindo o status de cada item e recomendações de ação (descarte ou promoção).
Representação dos dados :
1)nome:String
2)quantidade:Int
3)validade:Date
Pseudocódigo:
INÍCIO
    DEFINIR lista_produtos como vazia
    OBTER data_atual do sistema

    // Entrada de dados (exemplo com 3 produtos)
    PARA cada produto a ser cadastrado FAÇA
        LER nome, quantidade, data_validade
        ADICIONAR {nome, quantidade, data_validade} em lista_produtos
    FIM PARA

    // Processamento e Saída
    ESCREVER "=== RELATÓRIO DE VALIDADE ==="
    PARA cada item em lista_produtos FAÇA
        dias_restantes <- item.data_validade - data_atual

    SE dias_restantes < 0 ENTÃO
            ESCREVER "[VENCIDO] ", item.nome, " - Retirar da prateleira!"
        SENÃO SE dias_restantes <= 7 ENTÃO
            ESCREVER "[CRÍTICO] ", item.nome, " vence em ", dias_restantes, " dias. Criar promoção!"
        SENÃO SE dias_restantes <= 30 ENTÃO
            ESCREVER "[ATENÇÃO] ", item.nome, " vence em ", dias_restantes, " dias."
        SENÃO
            ESCREVER "[OK] ", item.nome, " dentro do prazo."
        FIM SE
    FIM PARA
FIM



