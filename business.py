"""Decisions and limitations for each project, with optional scenario calculators."""

from typing import Any

BUSINESS: dict[str, Any] = {
    "fraud-investigation-agents": {
        "pt": {
            "decision": "Custo da revisão de alertas",
            "value": "As regras classificaram os alertas com a mesma taxa de acerto em menos tempo. Os agentes produziram também um relatório com as transações que fundamentam cada parecer.",
            "risk": "Para estimar o benefício do relatório, falta medir o tempo de revisão dos analistas, incluindo os casos que exigem uma nova investigação.",
        },
        "en": {
            "decision": "Cost of alert review",
            "value": "Rules classified alerts just as accurately in less time. The agents also produced a report identifying the transactions behind each assessment.",
            "risk": "Estimating the benefit of the reports requires measuring analyst review time, including cases that need a fresh investigation.",
        },
    },
    "sec-mcp-agent": {
        "pt": {
            "decision": "Uso em análises de risco",
            "value": "A consulta direciona o analista ao trecho relevante do relatório. A conferência da empresa, do período e da unidade de medida continua necessária antes de incorporar o valor à análise.",
            "risk": "Uma resposta pode passar na verificação dos números e ainda deixar parte da pergunta em aberto. Por isso o projeto registra os dois resultados separadamente.",
        },
        "en": {
            "decision": "Use in risk analysis",
            "value": "The search directs analysts to a relevant passage. Company, period and units still require review before a figure enters a risk assessment.",
            "risk": "An answer can pass the numerical check and still miss part of the question. The evaluation tracks those outcomes separately.",
        },
    },
    "olist-ai-analyst": {
        "pt": {
            "decision": "Revisão do período e dos filtros",
            "value": "O resumo pode reproduzir todos os números da consulta corretamente mesmo quando os filtros excluem meses de vendas. A apresentação do SQL permite conferir o período antes de usar os totais.",
            "risk": "A conferência automática dos números mede a fidelidade do texto ao resultado. A consulta de referência mede se o resultado responde à pergunta original.",
        },
        "en": {
            "decision": "Review of time ranges and filters",
            "value": "A summary can quote every result correctly even when a filter excludes months of sales. Access to the SQL lets reviewers check the period behind the totals.",
            "risk": "Numerical checks measure whether the text matches the query output. The reference query tests whether that output answers the original question.",
        },
    },
    "llm-guardrails-redteam": {
        "pt": {
            "decision": "Permissões de acesso a ferramentas",
            "value": "As permissões de cada ferramenta limitam as ações disponíveis ao agente mesmo quando o filtro de entrada deixa passar uma instrução externa.",
            "risk": "A cobertura se restringe aos casos avaliados. Cada integração adicional exige testes com os documentos e as permissões do respectivo fluxo.",
        },
        "en": {
            "decision": "Tool access permissions",
            "value": "Tool permissions restrict the actions available to an agent even when an external instruction passes the input filter.",
            "risk": "Coverage is limited to the evaluated cases. New integrations require tests using their own documents and permissions.",
        },
    },
    "llm-evals-observability": {
        "pt": {
            "decision": "Critérios para liberar uma versão",
            "value": "Quando uma entrada idêntica passa a falhar, a equipe consegue reproduzir o defeito e localizar a mudança responsável. Quando só a avaliação semanal piora, a primeira providência é examinar as chamadas que mudaram.",
            "risk": "A pontuação agregada pode permanecer estável mesmo que a versão nova erre uma pergunta antes respondida corretamente. O histórico permite comparar os resultados por pergunta.",
        },
        "en": {
            "decision": "Release criteria",
            "value": "When identical input starts failing, the team can reproduce the bug and trace it to a change. When only the weekly score dips, the first step is to inspect the calls that changed.",
            "risk": "The overall score can stay flat even if a new version fails a previously successful question. Run history supports question-level comparisons.",
        },
    },
    "finetune-and-serve": {
        "pt": {
            "decision": "Custo mensal por volume de requisições",
            "value": "A cobrança da API varia com o uso. Na hospedagem própria, o custo mensal permanece fixo até que o volume exija uma máquina adicional.",
            "risk": "Os preços abaixo cobrem processamento. A escolha também depende do custo de conferir e corrigir os campos extraídos por cada alternativa.",
        },
        "en": {
            "decision": "Monthly cost by request volume",
            "value": "API charges vary with usage. Self-hosting costs stay fixed until demand requires another machine.",
            "risk": "The estimates cover processing. The cost of reviewing and correcting extracted fields could change the choice.",
        },
        "calc": "finetune",
    },
    "llm-from-scratch": {
        "pt": {
            "decision": "Impacto das otimizações no desempenho",
            "value": "O ganho com o cache aumentou com o comprimento do texto. Durante o treinamento, a operação otimizada de atenção do PyTorch teve desempenho semelhante ao da implementação original.",
            "risk": "Os testes usam uma CPU e um contexto curto. Uma equipe que trabalhe com GPU ou documentos extensos precisaria repetir a comparação no próprio ambiente.",
        },
        "en": {
            "decision": "Performance impact of optimizations",
            "value": "The benefit of caching grew with text length. During training, PyTorch’s fused attention performed similarly to the original implementation.",
            "risk": "These tests used a CPU and a short context. Teams working with GPUs or longer documents would need to benchmark their own setup.",
        },
    },
    "sec-filings-rag": {
        "pt": {
            "decision": "Escolha do método de busca",
            "value": "O resultado favorece a busca por palavras-chave quando os analistas conhecem a terminologia da empresa. Para avaliar consultas por assunto, a amostra precisa incluir perguntas escritas sem acesso prévio aos documentos.",
            "risk": "Localizar o parágrafo é uma etapa. A interpretação de datas, unidades e valores na resposta exige outra verificação.",
        },
        "en": {
            "decision": "Selecting a retrieval method",
            "value": "The results favor keyword search when analysts know the company’s terminology. Evaluating topic searches requires questions written without prior access to the filings.",
            "risk": "Finding a passage is one step. Dates, units and figures in the generated answer need a separate check.",
        },
    },
    "freight-intelligence": {
        "pt": {
            "decision": "Dimensionamento da capacidade de transporte",
            "value": "Para o transporte aéreo, o volume anterior é a referência a superar antes de justificar um modelo mais caro. Na ferrovia, o erro menor em toneladas-quilômetro ajuda a planejar o esforço da rede, enquanto o peso ainda importa para dimensionar o carregamento.",
            "risk": "O erro agregado por país pode ocultar desvios em rotas individuais. A contratação de transporte exige uma avaliação específica do corredor de interesse.",
        },
        "en": {
            "decision": "Freight capacity planning",
            "value": "For air freight, last year’s volume sets the bar for a more expensive model. For rail, the smaller error in tonne-kilometres helps with network planning, while loading capacity still depends on weight.",
            "risk": "National error rates can conceal deviations on individual routes. Freight contracts require a corridor-level assessment.",
        },
    },
    "realtime-fraud-detection-ml": {
        "pt": {
            "decision": "Volume de alertas para revisão",
            "value": "Quando a incidência de fraude cai, os alarmes falsos representam uma parcela maior da fila de revisão, mesmo que as taxas de detecção e de falsos positivos permaneçam estáveis.",
            "risk": "No teste, o modelo identificou 76% das ocorrências, que somavam 66% do valor fraudado. Multiplicar os casos pela perda média pressupõe que os valores se distribuem de maneira uniforme entre casos detectados e perdidos.",
        },
        "en": {
            "decision": "Alert review workload",
            "value": "As fraud becomes less frequent, false alarms account for a larger share of the queue even when detection and false positive rates stay constant.",
            "risk": "The model caught 76% of cases but only 66% of the money involved. Using an average loss assumes detected and missed cases have the same average value.",
        },
        "calc": "fraud",
    },
    "realtime-fraud-streaming": {
        "pt": {
            "decision": "Monitoramento do volume de pagamentos",
            "value": "A equipe pode verificar primeiro até que minuto o resumo está completo e se as consultas continuam avançando. Isso ajuda a distinguir uma mudança no volume de uma interrupção na coleta.",
            "risk": "A janela de espera atende ao monitoramento agregado. Para autorizar uma compra no caixa, seria preciso avaliar cada transação antes de fechar a janela.",
        },
        "en": {
            "decision": "Monitoring payment volume",
            "value": "An operator can check the last complete minute and whether processing is advancing before treating a drop as a change in sales.",
            "risk": "The waiting period suits aggregate monitoring. An authorization system would have to assess a payment before that window closes.",
        },
    },
    "supply-chain-risk-intelligence": {
        "pt": {
            "decision": "Custo da intervenção nos pedidos prioritários",
            "value": "O saldo mensal desconta o custo de revisar todos os pedidos selecionados do valor estimado dos atrasos evitados. A eficácia da intervenção é uma premissa da simulação.",
            "risk": "Um piloto com grupos comparáveis ajudaria a medir a eficácia da intervenção. A taxa de atraso observada sozinha não fornece essa resposta.",
        },
        "en": {
            "decision": "Cost of intervention on priority orders",
            "value": "Monthly net value deducts the cost of reviewing all selected orders from the estimated value of prevented delays. The simulation treats intervention effectiveness as an assumption.",
            "risk": "A pilot with comparable groups would help measure how often intervention works. The observed delay rate alone can’t answer that question.",
        },
        "calc": "supply",
    },
    "nyc-tip-mlops": {
        "pt": {
            "decision": "Interpretação do ganho de desempenho",
            "value": "A regra de promoção escolhe o modelo que ordenou melhor as corridas. Para decidir sobre uma mudança no aplicativo, ainda seria preciso saber quantas previsões mudariam a experiência do passageiro.",
            "risk": "Uma amostra grande torna visíveis diferenças pequenas. A avaliação não mediu aumento nas gorjetas nem na receita dos motoristas.",
        },
        "en": {
            "decision": "Interpreting the performance gain",
            "value": "The promotion rule chooses the model that ranked trips better. A product decision would also require knowing how often a different prediction would change the rider’s experience.",
            "risk": "Large samples can reveal small differences. The evaluation measured neither a lift in tips nor an increase in driver earnings.",
        },
    },
    "nyc-taxi-lakehouse": {
        "pt": {
            "decision": "Variação na duração das viagens",
            "value": "O tempo médio de viagem caiu 15,2% no inverno da taxa e 11,6% no anterior. A distância variou quase da mesma forma nos dois períodos, resultado compatível com aumento da velocidade média.",
            "risk": "Para avaliar a política em toda a cidade, seria preciso acompanhar outros meios de transporte. Esta análise descreve as viagens de táxi amarelo.",
        },
        "en": {
            "decision": "Changes in trip duration",
            "value": "Mean trip duration fell 15.2% in the winter with the fee and 11.6% a year earlier. Distance changed almost identically across winters, consistent with higher travel speeds.",
            "risk": "Assessing the citywide policy would require looking at other modes of transport. This study covers yellow cabs.",
        },
    },
    "olist-cloud-warehouse": {
        "pt": {
            "decision": "Revisões de períodos anteriores",
            "value": "Uma venda de janeiro pode receber uma avaliação em fevereiro. Ao consultar janeiro novamente, o analista verá a avaliação junto da venda. Para fechar um relatório, vale registrar a data de extração ao lado do mês de referência.",
            "risk": "O custo de uma consulta depende das colunas e partições lidas. A queda de bytes em uma consulta específica não se traduz diretamente na mesma redução da fatura mensal.",
        },
        "en": {
            "decision": "Revisions to prior reporting periods",
            "value": "A January sale might get a review in February. A new query for January will show that feedback alongside the sale. A monthly report benefits from stating both the reporting period and the extraction date.",
            "risk": "Query cost depends on the columns and partitions scanned. The reduction in bytes for one query won’t translate directly to the same reduction in a monthly bill.",
        },
    },
    "olist-analytics": {
        "pt": {
            "decision": "Prioridades de atendimento em entregas atrasadas",
            "value": "A maior diferença nas avaliações aparece nos primeiros seis dias de atraso. A partir daí, a nota média se mantém próxima de 1,7. Essa distribuição indica uma faixa de interesse para testar ações preventivas.",
            "risk": "A estimativa do efeito de uma intervenção exige comparar pedidos semelhantes com e sem atendimento antecipado.",
        },
        "en": {
            "decision": "Service priorities for overdue deliveries",
            "value": "Ratings differ most across the first six days of delay. After that, the mean stays close to 1.7. This pattern identifies a window for testing early interventions.",
            "risk": "Estimating the effect of an intervention requires comparing similar orders with and without early assistance.",
        },
    },
    "economic-data-platform": {
        "pt": {
            "decision": "Compatibilidade entre períodos de referência",
            "value": "Para comparar juros, câmbio e inflação, a equipe pode começar pela última data disponível em cada série e escolher um intervalo comum.",
            "risk": "A última leitura válida continua visível durante uma indisponibilidade. Para uma análise de fechamento, é importante conferir se o mês de referência já foi publicado.",
        },
        "en": {
            "decision": "Matching reporting periods",
            "value": "When comparing rates, exchange movements and inflation, check the latest date in each series and select a shared period.",
            "risk": "The last valid observation stays visible during an outage. For month-end reporting, check that the release for the period is available.",
        },
    },
    "hospcall": {
        "pt": {
            "decision": "Continuidade do atendimento entre plantões",
            "value": "A equipe pode consultar o chamado, a identificação de quem o assumiu e as intervenções da administração. Isso ajuda a esclarecer o atendimento quando a pessoa que respondeu estava cobrindo um colega.",
            "risk": "O encerramento do chamado pode ocorrer depois do início do atendimento. Para medir a espera, seria necessário registrar a chegada do cuidador ao quarto.",
        },
        "en": {
            "decision": "Continuity of care across shifts",
            "value": "Supervisors can review the call, the person who took it and administrative changes. That matters when a caregiver covers for a colleague.",
            "risk": "Call closure can occur after care begins. Measuring wait times would require recording the caregiver’s arrival in the room.",
        },
    },
    "iefa-sales-stock": {
        "pt": {
            "decision": "Conferência de vendas e pagamentos",
            "value": "O relatório separa as vendas por forma de pagamento. Se o valor de uma modalidade divergir dos comprovantes, as voluntárias podem concentrar a conferência naquele grupo de vendas.",
            "risk": "A loja usa o sistema nos dias de funcionamento, segundo o relatório final. A versão entregue não controla a abertura e o fechamento do caixa. A conciliação ainda cabe à equipe.",
        },
        "en": {
            "decision": "Sales and payment reconciliation",
            "value": "The report groups sales by payment method. If one subtotal differs from the receipts, volunteers can focus on that group of sales.",
            "risk": "The final report records use on regular opening days. The delivered version does not manage opening and closing balances. Staff still reconcile the till.",
        },
    },
}

LABELS: dict[str, Any] = {
    "pt": {
        "view": "Leitura do projeto",
        "manager": "Decisão",
        "tech": "Parte técnica",
    },
    "en": {
        "view": "Project view",
        "manager": "Decision",
        "tech": "Technical details",
    },
}
