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
Decomposição do problema em partes :
1- Cadastrar os produtos e suas respectivas datas de validade.
2- Obter a data atual do sistema
3-Calcular quantos dias faltam para cada produto vencer
4-Classificar os produtos em categorias de risco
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
    listaProdutos <- []
    historicoAlertas <- []
    dataHoje <- DATA_ATUAL()

    REPITA
        MOSTRAR menu (1-Cadastrar, 2-Validades, 3-Buscar, 4-Atualizar/Remover, 5-Resumo, 6-Sair)
        LER opcaoMenu até estar entre 1 e 6

        ESCOLHA opcaoMenu:
            CASO 1: cadastrarProduto(listaProdutos)
            CASO 2: verificarValidades(listaProdutos, historicoAlertas, dataHoje)
            CASO 3: buscarProduto(listaProdutos, dataHoje)
            CASO 4: atualizarOuRemoverProduto(listaProdutos)
            CASO 5: resumoEstoque(listaProdutos, dataHoje)
            CASO 6: MOSTRAR despedida
    ATÉ opcaoMenu = 6
FIM

FUNÇÃO cadastrarProduto(listaProdutos)
    REPITA
        LER nome (não vazio)
        LER categoria (não vazia)
        LER quantidade (inteiro >= 0)
        LER validade (formato DD/MM/AAAA válido)
        ADICIONAR {nome, categoria, quantidade, validade} em listaProdutos
        LER opcaoContinuar (1-Sim ou 2-Não)
    ATÉ opcaoContinuar = 2
FIM FUNÇÃO

FUNÇÃO verificarValidades(listaProdutos, historicoAlertas, dataHoje)
    LIMPAR historicoAlertas
    SE listaProdutos vazia ENTÃO
        MOSTRAR "Nenhum produto cadastrado"
        RETORNAR
    PARA CADA produto EM listaProdutos FAÇA
        dias <- produto.validade - dataHoje
        SE dias < 0 ENTÃO status <- "VENCIDO"; acao <- "Descartar"
        SENÃO SE dias <= 7 ENTÃO status <- "CRÍTICO"; acao <- "Criar Promoção"
        SENÃO SE dias <= 30 ENTÃO status <- "ATENÇÃO"; acao <- "Priorizar reposição"
        SENÃO status <- "OK"; acao <- "Dentro do prazo"
        ADICIONAR {nome, quantidade, dias, status, acao} em historicoAlertas
        MOSTRAR dados do produto, dias, status e acao
FIM FUNÇÃO

FUNÇÃO buscarProduto(listaProdutos, dataHoje)
    SE listaProdutos vazia ENTÃO
        MOSTRAR "Nenhum produto cadastrado"
        RETORNAR
    LER termo (não vazio, em minúsculas)
    FILTRAR produtos cujo nome contém termo
    MOSTRAR encontrados (nome, quantidade, validade e dias restantes) ou aviso de não encontrado
FIM FUNÇÃO

FUNÇÃO atualizarOuRemoverProduto(listaProdutos)
    SE listaProdutos vazia ENTÃO
        MOSTRAR "Estoque vazio"
        RETORNAR
    LISTAR produtos numerados (1 até tamanho)
    LER subOpcao (1-Atualizar, 2-Remover, 3-Voltar)
    SE subOpcao = 1 ENTÃO
        LER índice válido e novaQuantidade (inteiro >= 0)
        listaProdutos[índice].quantidade <- novaQuantidade
    SENÃO SE subOpcao = 2 ENTÃO
        LER índice válido
        REMOVER listaProdutos[índice]
FIM FUNÇÃO

FUNÇÃO resumoEstoque(listaProdutos, dataHoje)
    SE listaProdutos vazia ENTÃO
        MOSTRAR "Nenhum produto cadastrado"
        RETORNAR
    totalUnidades, vencidos, criticos, atencao, ok <- 0
    PARA CADA produto EM listaProdutos FAÇA
        totalUnidades <- totalUnidades + produto.quantidade
        dias <- produto.validade - dataHoje
        INCREMENTAR contador conforme faixa (dias < 0, <= 7, <= 30 ou > 30)
    MOSTRAR total de produtos, totalUnidades e os quatro contadores
FIM FUNÇÃO


4) Reflexão Crítica :

   
   Reflexão crítica - Gabriel Cardozo

Durante a disciplina, tive a oportunidade de compreender muitas coisas, muito mais do que era minha expectativa inicial. Mais do que ensinar o básico de algumas linguagens de programação, a disciplina abriu meus olhos para o mundo da computação. Foram conteúdos que mudaram minha forma de compreender o mundo, como o pensamento computacional, e aumentaram ainda mais meu interesse pela computação, tanto na área de hardware quanto na de software. Mesmo que a experiência tenha sido bem diferente do que eu imaginava, foi uma surpresa positiva em todos os sentidos

   Reflexão Crítica - João Gabriel   
   
Ao longo da disciplina, aprendi lista e funções . No desafio computacional, apliquei na prática a decomposição do problema em partes menores, a abstração dos dados relevantes e a construção de um algoritmo representado por fluxograma e implementado em Python.  - João Gabriel

Reflexão crítica - João Vítor Coelho

A disciplina foi inspiradora, pois houve tanto a parte técnica e teórica quanto a parte experimental e de testemunho. Querendo ou não, as experiência vividas pelo docente e relatadas em aula dão dimensão do campo de estudo e da oferta de trabalho para nós, alunos. Programar pode até parecer fácil, mas entender o cerne do problema e se planejar para definir e traçar a melhor linha de raciocínio para resolver o problema é o grande diferencial, que o professor conseguiu transmitir em sala. Os 4 pilares do pensamento computacional não serão mais esquecidos: decomposição, identificação de padrões, abstração e estratégia de solução.

Reflexão Crítica - Matheus Lemos

Nas aulas e estudos de Fundamentos da Computação, o avanço mais marcante foi entender como o hardware e a lógica se conectam na prática. Na parte de sistema computacional, aprofundei o funcionamento da arquitetura de Von Neumann — o ciclo de busca, decodificação e execução da CPU, o papel de memórias, barramentos e dispositivos de E/S, além dos quatro pilares do pensamento computacional (decomposição, reconhecimento de padrões, abstração e algoritmos). Já na parte numérica, ficou muito mais claro como a máquina representa tudo em bits e bytes, os intervalos de inteiros e as conversões entre bases decimal, binária, octal e hexadecimal, tanto no raciocínio manual quanto em algoritmos.

Ao conectar essa base com Python, percebi o quanto a linguagem vai muito além de escrever comandos soltos: ela funciona como um laboratório rápido para materializar a lógica e testar ideias concretas. Usando estruturas como listas e dicionários, laços e condicionais, consegui enxergar o Python em frentes bem amplas — desde conversores de base numérica e animações no terminal até organizadores de gastos e sistemas de controle de validade de produtos —, consolidando a base algorítmica que sustenta o restante da minha formação em Ciência da Computação e o desenvolvimento de aplicações reais.

Reflexão Crítica- Rafael Aguiar 

Ciência e Tecnologia, adquiri conhecimentos importantes sobre pensamento computacional, lógica de programação, desenvolvimento de algoritmos e funcionamento dos computadores.
Aprendi os quatro pilares do pensamento computacional: decomposição, reconhecimento de padrões, abstração e algoritmos, compreendendo como utilizá-los para resolver problemas de maneira lógica e organizada. Também estudei pseudocódigos, fluxogramas, variáveis, tipos de dados e boas práticas de programação.
Nas atividades práticas, tive contato com a linguagem Python, aprendendo a desenvolver algoritmos utilizando operadores e estruturas condicionais, como if, elif, else e match case, além de compreender a importância da organização e da melhoria dos códigos.
Também conheci a arquitetura de computadores, incluindo o modelo de Von Neumann, a diferença entre hardware e software e o funcionamento da CPU, das memórias e dos dispositivos de entrada e saída. Estudei ainda os sistemas de numeração binário, decimal, octal e hexadecimal, suas conversões e os diferentes paradigmas de programação.
A disciplina foi fundamental para minha formação acadêmica, pois ampliou meus conhecimentos sobre computação e desenvolveu habilidades como raciocínio lógico, organização e resolução de problemas. Compreendi que a computação vai além de utilizar computadores e programar, sendo uma ferramenta importante para analisar situações, desenvolver soluções e melhorar processos, conhecimentos que poderei aplicar tanto na minha formação quanto na vida profissional.

Reflexão Crítica - Thiago Leite 

As aulas de Fundamentos da Computação ampliaram a minha visão sobre tecnologias que uso todos os dias, deixando de vê-las apenas como ferramentas prontas para compreendê-las em seus mecanismos internos. Estudar a arquitetura de hardware, como processadores, memórias de armazenamento e dispositivos de entrada e saída, mostrou como limites físicos e escolhas de projeto condicionam o desempenho, o custo e a eficiência energética das máquinas.
Na camada de software, entender a representação da informação em bits e bytes, a conversão entre bases numéricas e a estruturação de dados revelou que toda abstração complexa depende de regras precisas. Escrever meus primeiros códigos em Python evidenciou como a lógica se traduz em instruções executáveis, mas também expôs o quanto pequenos erros de raciocínio ou de estrutura podem comprometer o resultado final.
Já as fases do pensamento computacional trouxeram um repertório teórico para decompor problemas amplos, identificar padrões e criar soluções estruturadas antes mesmo de programar. Ainda assim, esse aprendizado levanta questões críticas: dominar a técnica não basta se não houver atenção à qualidade dos dados, à eficiência das escolhas e aos impactos reais que os sistemas computacionais produzem nas pessoas e no cotidiano.

