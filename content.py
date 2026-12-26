"""Everything on the site that is not a project: profile, skills, education and the
interface text, in Portuguese (default) and English. Also the filter categories and the CI
workflow of each project, used for the live status badges."""

from typing import Any

AVATAR = "https://avatars.githubusercontent.com/u/183739024?v=4&s=320"
GITHUB_PROFILE = "https://github.com/DiegoTDDD"
EMAIL = "diegoleonardo380@gmail.com"
WHATSAPP = "https://wa.me/5517981857271"
PHONE = {"pt": "(17) 98185-7271", "en": "+55 17 98185-7271"}

# The three cases the home page opens with, each proving a different skill.
FEATURED = ["olist-cloud-warehouse", "freight-intelligence", "fraud-investigation-agents"]

# Filter categories for the project list.
CATEGORIES: dict[str, Any] = {
    "llm": {
        "pt": "LLMs e agentes",
        "en": "LLMs and agents",
    },
    "ml": {
        "pt": "Machine learning",
        "en": "Machine learning",
    },
    "mlops": {
        "pt": "MLOps",
        "en": "MLOps",
    },
    "data": {
        "pt": "Engenharia de dados",
        "en": "Data engineering",
    },
    "streaming": {
        "pt": "Streaming",
        "en": "Streaming",
    },
    "analytics": {
        "pt": "Análise e estatística",
        "en": "Analytics and statistics",
    },
    "team": {
        "pt": "Em equipe",
        "en": "Team projects",
    },
}

# slug -> (categories, main CI workflow file, or None for team projects without public CI)
META: dict[str, Any] = {
    "fraud-investigation-agents": (["llm"], "tests.yml"),
    "sec-mcp-agent": (["llm"], "tests.yml"),
    "olist-ai-analyst": (["llm", "analytics"], "tests.yml"),
    "llm-guardrails-redteam": (["llm"], "redteam.yml"),
    "llm-evals-observability": (["llm", "mlops"], "gate.yml"),
    "finetune-and-serve": (["llm", "mlops"], "ci.yml"),
    "llm-from-scratch": (["llm", "ml"], "tests.yml"),
    "sec-filings-rag": (["llm"], "tests.yml"),
    "freight-intelligence": (["data", "ml", "analytics"], "ci_pipeline.yml"),
    "realtime-fraud-detection-ml": (["ml", "streaming", "mlops"], "tests.yml"),
    "realtime-fraud-streaming": (["data", "streaming"], "tests.yml"),
    "supply-chain-risk-intelligence": (["analytics", "ml"], "tests.yml"),
    "nyc-tip-mlops": (["ml", "mlops"], "ci.yml"),
    "nyc-taxi-lakehouse": (["data"], "tests.yml"),
    "olist-cloud-warehouse": (["data"], "deploy.yml"),
    "olist-analytics": (["data", "analytics"], "dbt-check.yml"),
    "economic-data-platform": (["data"], "ci_pipeline.yml"),
    "hospcall": (["team"], None),
    "iefa-sales-stock": (["team", "data"], None),
}

PERSON: dict[str, Any] = {
    "name": "Diego Alves",
    "role": {
        "pt": "Engenheiro de dados",
        "en": "Data Engineer",
    },
    "location": {
        "pt": "Novo Horizonte, SP, Brasil",
        "en": "Novo Horizonte, SP, Brazil",
    },
    "intro": {
        "pt": "Projetos de infraestrutura em nuvem, processamento em tempo real e inteligência artificial aplicada à previsão de demanda, à detecção de fraudes e à análise de documentos financeiros.",
        "en": "Cloud infrastructure, stream processing and applied AI projects in demand forecasting, fraud detection and financial document analysis.",
    },
    "about": {
        "pt": [
            "Comecei na análise de dados, com consultas em SQL e relatórios de BI. Hoje trabalho também na integração de fontes, na modelagem das tabelas e na automação das rotinas de atualização.",
            "Na UNIVESP, participei de dois projetos em São José do Rio Preto. Acompanhei as voluntárias da loja do IEFA na implantação do sistema de vendas e estoque. No Hospcall, trabalhei com a equipe de enfermagem da AGERIP na definição dos registros necessários para acompanhar os chamados entre plantões.",
        ],
        "en": [
            "I started in analytics, writing SQL queries and building BI reports. My work now also includes integrating data sources, modeling tables and automating data refreshes.",
            "At UNIVESP, I helped develop and deploy two systems in São José do Rio Preto. At IEFA, I worked with shop volunteers as they adopted the inventory system. For Hospcall, I worked with AGERIP’s nursing staff to identify the records needed to follow calls across shifts.",
        ],
    },
}

EDUCATION: list[dict[str, Any]] = [
    {
        "course": {"pt": "Pós-graduação em Ciência de Dados e Big Data Analytics",
                   "en": "Postgraduate, Data Science and Big Data Analytics"},
        "school": "Faculdade IMES",
        "when": {"pt": "concluída em 2026", "en": "completed 2026"},
    },
    {
        "course": {"pt": "Bacharelado em Tecnologia da Informação", "en": "BSc, Information Technology"},
        "school": "UNIVESP",
        "when": {"pt": "conclusão prevista em 2026", "en": "expected 2026"},
    },
    {
        "course": {"pt": "Técnico em Inteligência Artificial", "en": "Technical degree, Artificial Intelligence"},
        "school": "IFNMG",
        "when": {"pt": "conclusão prevista em 2027", "en": "expected 2027"},
    },
    {
        "course": {"pt": "Tecnólogo em Gestão Empresarial", "en": "Technologist, Business Management"},
        "school": "Fatec Catanduva",
        "when": {"pt": "concluído em 2023", "en": "completed 2023"},
    },
]

# Every tool listed here is used in at least one project on the site.
SKILLS: list[Any] = [
    {"group": {"pt": "Linguagens e dados", "en": "Languages and data"},
     "items": ["Python", "SQL", "PySpark", "dbt", "DuckDB", "Polars", "PostgreSQL", "pandas"]},
    {"group": {"pt": "Engenharia de dados", "en": "Data engineering"},
     "items": ["Spark Structured Streaming", "Kafka / Redpanda", "Delta Lake", "Dagster"]},
    {"group": {"pt": "Cloud e infraestrutura", "en": "Cloud and infrastructure"},
     "items": ["Google Cloud", "BigQuery", "Terraform", "IAM", "Workload Identity Federation", "Docker", "GitHub Actions"]},
    {"group": {"pt": "Machine learning e estatística", "en": "Machine learning and statistics"},
     "items": ["XGBoost", "scikit-learn", "SHAP", "statsmodels", "lifelines", "Prophet", "PuLP", "MLflow", "Evidently"]},
    {"group": {"pt": "LLMs e agentes", "en": "LLMs and agents"},
     "items": ["PyTorch", "Transformers", "LoRA (PEFT)", "llama.cpp", "Ollama", "MCP", "LangGraph", "Qdrant", "RAGAS",
               "Langfuse", "OpenTelemetry"]},
    {"group": {"pt": "Produto e visualização", "en": "Product and visualization"},
     "items": ["FastAPI", "Streamlit", "Power BI"]},
]

LANGUAGES: dict[str, Any] = {
    "pt": ["Português (nativo)", "Inglês (C2)", "Espanhol (C1)"],
    "en": ["Portuguese (native)", "English (C2)", "Spanish (C1)"],
}

UI: dict[str, Any] = {
    "pt": {
        "lang": "pt-BR",
        "skip": "Pular para o conteúdo",
        "nav_projects": "Projetos",
        "nav_skills": "Habilidades",
        "nav_contact": "Contato",
        "theme": "Alternar tema claro e escuro",
        "other_lang": "English",
        "other_lang_label": "Read in English",
        "stat_projects": "projetos individuais",
        "stat_team": "projetos em equipe",
        "stat_demos": "demonstrações",
        "stat_books": "livros escritos",
        "see_projects": "Todos os projetos",
        "projects": "Projetos",
        "filter_label": "Filtrar projetos por área",
        "all": "Todos",
        "case": "Estudo de caso",
        "code": "Código",
        "demo": "Demonstração",
        "group_ai": "Engenharia de IA",
        "group_data": "Engenharia de dados e machine learning",
        "group_team": "Projetos com a AGERIP e o IEFA",
        "featured": "Projetos em destaque",
        "email": "E-mail",
        "whatsapp": "WhatsApp",
        "featured_proof": {
            "olist-cloud-warehouse": "O teste compara os registros da carga incremental com os de uma reconstrução completa no BigQuery.",
            "freight-intelligence": "Após a revisão do carregamento de dados, o painel atingiu um pico de 249,5 MiB com seis sessões simultâneas.",
            "fraud-investigation-agents": "A ampliação da amostra revelou erros recorrentes na classificação de compras em locais distantes.",
        },
        "featured_value": {
            "olist-cloud-warehouse": ("31 dias", "de pedidos em cada teste"),
            "freight-intelligence": ("512 MiB", "de memória no servidor"),
            "fraud-investigation-agents": ("30 → 150", "alertas simulados"),
        },
        "none": "Nenhum projeto nessa área.",
        "skills": "Habilidades",
        "education": "Formação",
        "languages": "Idiomas",
        "about": "Sobre",
        "contact": "Contato",
        "contact_text": "Disponível para trabalho remoto em engenharia de dados, análise de dados e BI.",
        "no_code": "Código privado da equipe",
        "my_part": "Minha contribuição",
        "github": "GitHub",
        "back": "Todos os projetos",
        "results": "Resultados",
        "results_caption": "Dados e testes do projeto",
        "results_caption_team": "Fonte – relatório final da UNIVESP",
        "limits": "Limites",
        "stack": "Tecnologias",
        "prev": "Anterior",
        "next": "Próximo",
        "ci": "Status do CI",
        "footer": "Os repositórios públicos documentam os experimentos. Os dados do Hospcall e do IEFA vêm dos relatórios finais da UNIVESP.",
        "source": "Código do site",
        "title_suffix": "engenharia de dados e IA",
        "description": "Portfólio de Diego Alves, engenheiro de dados em Novo Horizonte, SP. Projetos de logística, comércio eletrônico, pagamentos e IA, com código e demonstrações.",
        "notfound_title": "Página não encontrada",
        "notfound_text": "O endereço pode ter mudado. A página inicial reúne os projetos e os livros.",
        "notfound_link": "Ir para a página inicial",
    },
    "en": {
        "lang": "en",
        "skip": "Skip to content",
        "nav_projects": "Projects",
        "nav_skills": "Skills",
        "nav_contact": "Contact",
        "theme": "Switch light and dark theme",
        "other_lang": "Português",
        "other_lang_label": "Ler em português",
        "stat_projects": "individual projects",
        "stat_team": "team projects",
        "stat_demos": "demos",
        "stat_books": "books written",
        "see_projects": "All projects",
        "projects": "Projects",
        "filter_label": "Filter projects by area",
        "all": "All",
        "case": "Case study",
        "code": "Code",
        "demo": "Demo",
        "group_ai": "AI engineering",
        "group_data": "Data engineering and machine learning",
        "group_team": "Projects with AGERIP and IEFA",
        "featured": "Selected projects",
        "email": "Email",
        "whatsapp": "WhatsApp",
        "featured_proof": {
            "olist-cloud-warehouse": "A row-level comparison checks incremental updates against a full rebuild in BigQuery.",
            "freight-intelligence": "After changes to data loading, the dashboard peaked at 249.5 MiB with six concurrent sessions.",
            "fraud-investigation-agents": "The larger sample exposed recurring errors in the classification of purchases made far apart.",
        },
        "featured_value": {
            "olist-cloud-warehouse": ("31 days", "of orders per test"),
            "freight-intelligence": ("512 MiB", "of server memory"),
            "fraud-investigation-agents": ("30 → 150", "simulated alerts"),
        },
        "none": "No projects in this area.",
        "skills": "Skills",
        "education": "Education",
        "languages": "Languages",
        "about": "About",
        "contact": "Contact",
        "contact_text": "Available for remote roles in data engineering, analytics and business intelligence.",
        "no_code": "Private team repository",
        "my_part": "My contribution",
        "github": "GitHub",
        "back": "All projects",
        "results": "Results",
        "results_caption": "Project data and tests",
        "results_caption_team": "Source – final UNIVESP report",
        "limits": "Limits",
        "stack": "Tools",
        "prev": "Previous",
        "next": "Next",
        "ci": "CI status",
        "footer": "The public repositories document the experiments. Figures for Hospcall and IEFA come from the teams’ final reports to UNIVESP.",
        "source": "Site source",
        "title_suffix": "data and AI engineering",
        "description": "Diego Alves, data engineer in Novo Horizonte, Brazil. Explore the code and demos behind projects in logistics, e-commerce, payments and AI.",
        "notfound_title": "Page not found",
        "notfound_text": "This address may have changed. You can find the projects and books on the home page.",
        "notfound_link": "Go to the home page",
    },
}
