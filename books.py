"""The five books Diego wrote.
Three are in English (the Data-Driven Decisions trilogy) and two in Portuguese; the language
of each book is shown wherever the book appears. SQL and DAX excerpts follow the PDFs. The Python snippet illustrates the test."""

from typing import Any

# Each book: slug (cover file and anchor), language it is written in, pages, title, subtitle,
# thesis per site language, chapters (in the book's own language) and a short line from it.
BOOKS: list[dict[str, Any]] = [
    {
        "slug": "sql",
        "lang": "en",
        "pages": 101,
        "series": 1,
        "title": "SQL for Decisions",
        "subtitle": "Data-Driven Decisions, Book One",
        "thesis": {
            "pt": "O livro trata da escolha da unidade de análise em SQL. Nos exemplos de vendas, a relação entre clientes, pedidos e itens determina quais registros entram nas contagens. Os capítulos finais abordam a reutilização das consultas em modelos dbt.",
            "en": "The book examines how the unit of analysis affects SQL queries. Sales examples illustrate how the relationships between customers, orders and items change a count. Later chapters cover reusable dbt models.",
        },
        "chapters": [
            "The Decision Behind the Query",
            "Counting Honestly",
            "Trusting the Source",
            "Joining Tables Into a Question",
            "Reusable Logic With CTEs",
            "Ranking and Trends With Window Functions",
            "Turning Queries Into Models With dbt",
            "Performance When the Data Grows",
            "The SQL Decision, End to End",
            "Worked Build, Query by Query",
        ],
        "quote_page": 19,
        "quote": "A customer who renewed three times contributes three rows to a plain count and a single unit to a distinct count […]",
    },
    {
        "slug": "powerbi",
        "lang": "en",
        "pages": 94,
        "series": 2,
        "title": "Power BI for Decisions",
        "subtitle": "Data-Driven Decisions, Book Two",
        "thesis": {
            "pt": "O contexto de filtro em DAX determina quais vendas entram no cálculo da participação de cada categoria. Um dos exemplos mostra como um filtro aplicado também ao denominador faz todas as categorias aparecerem com 100% do total.",
            "en": "DAX filter context determines which sales count toward each category’s share. One example shows how applying the same filter to the denominator makes every category appear to account for 100% of sales.",
        },
        "chapters": [
            "Shaping Data With Power Query",
            "The Star Schema",
            "Measures That Mean Something",
            "Filter Context, the Idea Behind DAX",
            "The Chart Catalog as a Method",
            "Tables That Decide",
            "Designing the Message in Figma",
            "Telling the Story and Not Lying",
            "Refreshing and Sharing at Scale",
            "Worked Build, Wireframe to Published",
        ],
        "quote_page": 34,
        "quote": "The formula runs without error and returns a number at every level, which is exactly what makes the fault easy to miss.",
    },
    {
        "slug": "python",
        "lang": "en",
        "pages": 94,
        "series": 3,
        "title": "Python for Decisions",
        "subtitle": "Data-Driven Decisions, Book Three",
        "thesis": {
            "pt": "A análise de uma série mensal de margens combina exploração dos dados, teste de hipóteses e projeção de cenários. O último capítulo apresenta o notebook completo e a interpretação dos resultados.",
            "en": "A monthly margin series provides the data for exploratory analysis, hypothesis testing and scenario projections. The final chapter includes a complete notebook and an interpretation of the results.",
        },
        "chapters": [
            "The Notebook as a Decision Journal",
            "Cleaning and Reshaping With pandas",
            "Distributions and Segments",
            "Relationships and Correlation",
            "Is It Real? Significance and Confidence",
            "Time Series and Seasonality",
            "Projection and Scenarios",
            "Charts That Carry an Argument",
            "The Python Decision, End to End",
            "Worked Build, A Full Analysis, Cell by Cell",
        ],
        "quote_page": 79,
        "quote": "The monthly margin moves between four point one-six and six point zero-eight percent across the year […]",
    },
    {
        "slug": "negocios",
        "lang": "pt",
        "pages": 198,
        "title": "Anotações sobre Negócios",
        "subtitle": "Reflexões práticas para gerenciar, liderar e fazer acontecer",
        "thesis": {
            "pt": "O livro examina como gestores identificam problemas, avaliam propostas e tomam decisões. No capítulo sobre validação, a técnica dos cinco porquês ajuda a investigar uma dificuldade de contratação. A empresa só anuncia em canais gratuitos e desconhece o custo de manter vagas abertas.",
            "en": "The book examines how managers identify problems, assess proposals and make decisions. The chapter on validation uses the Five Whys to investigate a hiring problem. The company relies on free job listings and has yet to estimate the cost of leaving positions vacant.",
        },
        "chapters": [
            "Mentalidade e visão",
            "Validação do problema",
            "Estratégia competitiva e posicionamento",
            "Inovação e desenvolvimento de produto",
            "Liderança e gestão de alta performance",
            "Vendas, influência e persuasão",
            "Vieses cognitivos e tomada de decisões",
            "Escala, inovação e o porquê da queda dos gigantes",
        ],
        "quote_page": 38,
        "quote": "O empreendedor disciplinado trata cada suposição como hipótese a ser testada, não como fato estabelecido.",
    },
    {
        "slug": "canone",
        "lang": "pt",
        "pages": 1042,
        "title": "O Cânone da Ciência de Dados Moderna",
        "subtitle": "Territórios e fundamentos",
        "thesis": {
            "pt": "Obra de referência em sete partes. Os capítulos de estatística incluem inferência causal e experimentação. As seções de engenharia e aprendizado de máquina cobrem bancos de dados, séries temporais, redes neurais e operação de modelos.",
            "en": "A seven-part reference covering statistical inference, experiment design, data engineering and machine learning. Later chapters examine time series, neural networks and model operations.",
        },
        "chapters": [
        ],
        "quote_page": 398,
        "quote": "A análise diagnóstica formal é menos consolidada na cultura profissional do que merece.",
    },
]

# The Cânone's parts, with the page each starts on (from its table of contents) and their chapters.
CANONE_END = 1042
CANONE: list[Any] = [
    {"part": "I", "name": "O Alicerce", "en": "The foundation", "start": 11, "chapters": [
        (1, "A filosofia e o mindset do cientista de dados", 11), (2, "Python essencial e manipulação de arquivos", 60),
        (3, "Matemática fundamental para deep learning", 127), (4, "Excel e sua prática avançada", 191)]},
    {"part": "II", "name": "O Coração Estatístico", "en": "The statistical core", "start": 232, "chapters": [
        (5, "Análise exploratória de dados e visualização científica", 232), (6, "Probabilidade e distribuições", 319),
        (7, "Pensamento bayesiano", 355), (8, "Inferência causal e experimentação", 398)]},
    {"part": "III", "name": "Engenharia de Dados", "en": "Data engineering", "start": 436, "chapters": [
        (9, "Engenharia de dados, com bancos de dados na prática: PostgreSQL e MongoDB", 436),
        (10, "Fluxo canônico de machine learning e regressão", 534),
        (11, "Classificação clássica, árvores e florestas, com AutoML em profundidade", 586)]},
    {"part": "IV", "name": "Machine Learning Supervisionado e Não Supervisionado", "en": "Supervised and unsupervised "
     "machine learning", "start": 668, "chapters": [
        (12, "Não supervisionado e sistemas de recomendação", 668),
        (13, "Séries temporais, com análise prescritiva e otimização", 720)]},
    {"part": "V", "name": "Redes Neurais e a Fronteira da IA", "en": "Neural networks and the AI frontier",
     "start": 803, "chapters": [
        (14, "Aprendizado profundo", 803), (15, "Visão computacional e redes convolucionais", 840),
        (16, "Redes recorrentes e transformers", 874), (17, "Modelos generativos e deep reinforcement learning", 910)]},
    {"part": "VI", "name": "Sistemas de Dados em Escala e Operação de Modelos", "en": "Data systems at scale and "
     "model operations", "start": 947, "chapters": [(18, "Big data, stream processing e MLOps", 947)]},
    {"part": "VII", "name": "Comunicação, Gestão e Carreira", "en": "Communication, management and career",
     "start": 991, "chapters": [(19, "Comunicação, gestão e carreira", 991)]},
    {"part": "A", "name": "Apêndice: Projeto Completo de Data Science", "en": "Appendix: a complete data science "
     "project", "start": 1028, "chapters": []},
]

# One decision, worked through all three books of the trilogy.
DECISION: dict[str, Any] = {
    "pt": {
        "title": "Análise de margem e encerramento de uma linha de produtos",
        "intro": "No exemplo fictício da trilogia, uma linha de produtos ocupa o 47º lugar em faturamento entre 50. São 180 mil em vendas e 171 mil em custos. Faltam oito meses de contrato com o fornecedor. A empresa pode renovar, pagar para sair agora ou ir esgotando o estoque até o vencimento.",
        "verdict": "Os três cenários apontam margem positiva até o fim do contrato. A recomendação do estudo é suspender a reposição de estoque e encerrar a linha no vencimento, evitando a multa por rescisão antecipada.",
    },
    "en": {
        "title": "Margin analysis and product line discontinuation",
        "intro": "In the trilogy’s fictional example, a product line ranks 47th out of 50 by revenue. It brings in 180,000 and costs 171,000 to carry. Eight months remain on the supply contract. The company could renew, pay to exit early or sell down the stock until the contract expires.",
        "verdict": "Margins remain positive through the end of the contract under all three scenarios. The study recommends halting replenishment and discontinuing the line at expiry to avoid an early termination fee.",
    },
}

TOOLS: list[Any] = [
    {
        "key": "sql",
        "name": "SQL",
        "book": "SQL for Decisions",
        "where": {
            "pt": "p. 87",
            "en": "p. 87",
        },
        "code": "WITH line_sales AS (\n     SELECT product_line, SUM(quantity*unit_price) AS revenue\n     FROM stg_sales\n     WHERE sale_date >= '2023-07-01'\n     GROUP BY product_line\n),\nline_cost AS (\n     SELECT product_line, SUM(loaded_cost) AS cost\n     FROM stg_costs GROUP BY product_line\n)\nSELECT s.product_line, s.revenue, c.cost,\n          s.revenue - c.cost AS margin\nFROM line_sales s\nLEFT JOIN line_cost c USING (product_line)\nORDER BY margin;",
        "result": {
            "pt": "A consulta agrega as vendas e os custos por linha de produto antes da junção. A diferença entre os totais é de 9 mil.",
            "en": "The query aggregates sales and costs by product line before joining the tables. The difference between the totals is 9,000.",
        },
    },
    {
        "key": "powerbi",
        "name": "Power BI",
        "book": "Power BI for Decisions",
        "where": {
            "pt": "p. 27",
            "en": "p. 27",
        },
        "code": "Margin % = DIVIDE ( [Revenue] - [Cost], [Revenue] )",
        "result": {
            "pt": "De cada 100 em vendas, sobram 5. A medida recalcula essa proporção quando o leitor muda o período no relatório.",
            "en": "For every 100 in sales, 5 remain. The measure recalculates that share when the reader changes the reporting period.",
        },
    },
    {
        "key": "python",
        "name": "Python",
        "book": "Python for Decisions",
        "where": {
            "pt": "exemplo adaptado da p. 79",
            "en": "example adapted from p. 79",
        },
        "code": "t_stat, p_val = stats.ttest_ind(margin_pct[:6], margin_pct[6:])\nprint(f\"p = {p_val:.3f}\")",
        "result": {
            "pt": "A margem passou de 5,28% para 4,86%. O teste entre semestres deu p = 0,297, evidência insuficiente para afirmar que há uma queda persistente. Em outra etapa, as projeções até o vencimento variaram de 4,07% a 5,87%.",
            "en": "Margin slipped from 5.28% to 4.86%. The comparison between half years yielded p = 0.297, too little evidence to infer a sustained decline. A separate scenario analysis put margins between 4.07% and 5.87% through expiry.",
        },
    },
]

# The method the trilogy teaches, and the project on this site where each step shows most.
METHOD: list[Any] = [
    {
        "pt": "Definir a escolha",
        "en": "Frame the choice",
        "slug": "finetune-and-serve",
        "how": {
            "pt": "Ao comparar uma API com um servidor próprio, comece pela quantidade de pedidos que chegariam num mês fraco.",
            "en": "When comparing an API with a dedicated server, start with the request volume in a quiet month.",
        },
    },
    {
        "pt": "Conferir a fonte",
        "en": "Check the source",
        "slug": "economic-data-platform",
        "how": {
            "pt": "Se uma série econômica parou de chegar, confira a data da última observação antes de comparar os índices.",
            "en": "When one economic series stops updating, check its last observation before comparing indicators.",
        },
    },
    {
        "pt": "Documentar o cálculo",
        "en": "Document the work",
        "slug": "sec-mcp-agent",
        "how": {
            "pt": "Tente localizar cada valor no parágrafo citado. Às vezes a cifra existe, mas está em outra página.",
            "en": "Try finding each figure in the passage cited. Sometimes the number is right but it appears on a different page.",
        },
    },
    {
        "pt": "Interpretar a tendência",
        "en": "Interpret the trend",
        "slug": "nyc-taxi-lakehouse",
        "how": {
            "pt": "Para interpretar o movimento dos táxis em janeiro, olhe também o que ocorreu no inverno anterior.",
            "en": "To make sense of taxi ridership in January, look at the previous winter too.",
        },
    },
    {
        "pt": "Repetir a análise",
        "en": "Repeat the analysis",
        "slug": "llm-evals-observability",
        "how": {
            "pt": "Rode o mesmo modelo várias vezes antes de decidir que uma nova versão piorou.",
            "en": "Run the same model several times before deciding that an update made it worse.",
        },
    },
]

UI_BOOKS: dict[str, Any] = {
    "pt": {
        "nav": "Livros",
        "title": "Livros de Diego Alves",
        "lead": "O estudo da trilogia Data-Driven Decisions reúne as consultas em SQL, as medidas em DAX e os cenários de margem calculados em Python. Para os livros em português, estão disponíveis o sumário de Anotações sobre Negócios e o índice interativo do Cânone.",
        "shelf_en": "Em inglês",
        "shelf_pt": "Em português",
        "trilogy": "Trilogia Data-Driven Decisions",
        "written_in": {
            "en": "Escrito em inglês",
            "pt": "Escrito em português",
        },
        "lang_short": {
            "en": "Inglês",
            "pt": "Português",
        },
        "pages": "páginas",
        "chapters": "Capítulos",
        "open": "Explorar os livros e o caso prático",
        "map_title": "Por onde começar a leitura",
        "map_lead": "O comprimento da barra indica quantas páginas ocupa cada parte. Abra uma delas para localizar um capítulo.",
        "page": "p.",
        "method_title": "Dos livros aos projetos",
        "method_lead": "Cinco exercícios de leitura para experimentar com os projetos do portfólio.",
        "see_project": "Ver o projeto",
        "book_n": "Livro",
        "of_trilogy": "da trilogia",
        "tabs": "Ferramenta",
        "description": "Livros de Diego Alves sobre SQL, Power BI, Python, gestão e ciência de dados. Explore um caso de margem e os sumários das obras.",
        "teaser": "A trilogia Data-Driven Decisions acompanha a análise de rentabilidade de uma linha de produtos em SQL, Power BI e Python. As duas obras em português tratam de gestão empresarial e dos fundamentos da ciência de dados.",
    },
    "en": {
        "nav": "Books",
        "title": "Books by Diego Alves",
        "lead": "The Data-Driven Decisions case study brings together SQL queries, DAX measures and margin scenarios calculated in Python. The two books in Portuguese include a chapter guide for Notes on Business and an interactive index for The Canon of Modern Data Science.",
        "shelf_en": "In English",
        "shelf_pt": "In Portuguese",
        "trilogy": "Data-Driven Decisions trilogy",
        "written_in": {
            "en": "Written in English",
            "pt": "Written in Portuguese",
        },
        "lang_short": {
            "en": "English",
            "pt": "Portuguese",
        },
        "pages": "pages",
        "chapters": "Chapters",
        "open": "Explore the books and the worked example",
        "map_title": "Where to start reading",
        "map_lead": "Bar length represents the page count of each part. Expand a section for chapter titles in Portuguese and page numbers.",
        "page": "p.",
        "method_title": "From the books to the code",
        "method_lead": "Try these five exercises as you read through the projects.",
        "see_project": "See the project",
        "book_n": "Book",
        "of_trilogy": "of the trilogy",
        "tabs": "Tool",
        "description": "Books by Diego Alves on SQL, Power BI, Python, business and data science. Explore a worked margin analysis and chapter guides.",
        "teaser": "The Data-Driven Decisions trilogy examines product line profitability using SQL, Power BI and Python. The two books in Portuguese cover business management and the foundations of data science.",
    },
}

# English translations of the Portuguese titles, so English readers know what each book is.
TITLE_EN: dict[str, Any] = {
    "negocios": "Notes on Business",
    "canone": "The Canon of Modern Data Science",
}
