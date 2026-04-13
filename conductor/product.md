# Initial Concept

Projeto: AutoCareer.AI (Next-Gen Edition)
Descrição: Ecossistema multi-agente e autônomo para inteligência de carreira. Realiza scraping semântico de vagas, otimização iterativa de currículos via RAG (Retrieval-Augmented Generation) com foco em algoritmos ATS avançados, e gera estratégias completas de outreach e preparação técnica.

1. Visão Geral da Arquitetura (Workflow Agêntico)
Em vez de um fluxo de mão única, o AutoCareer.AI utiliza uma arquitetura baseada em Agentes Especialistas + Reflexão. O sistema não apenas gera o currículo, mas aciona um "Agente Avaliador" que pontua o currículo contra a vaga. Se a nota for menor que 90%, o currículo volta para reescrita automaticamente antes de gerar o PDF.

2. Inputs Requeridos (CLI Arguments / Config.yaml)
A interface via CLI deve aceitar um arquivo de configuração (ex: profile.yaml) ou argumentos robustos:

Target: Profissão + Nível + Modo + Localização/Fuso Horário.

Data Source: Caminho para o croqui.md, portfólio web (URL do GitHub/LinkedIn) para ingestão de contexto via RAG.

Restrições (Opcional): Empresas a ignorar, pretensão salarial mínima, stack tecnológica obrigatória.

Idioma de Saída: Suporte multi-idioma (ex: buscar vagas no exterior e traduzir o croqui para Inglês nativo).

3. Pipeline de Orquestração (Conductor)
O pipeline agora é modular e iterativo, dividido em 5 Fases.

Fase 1: Market Intelligence & Scraper Agent
Ação: Busca hiper-segmentada utilizando Search integrado do Gemini, filtrando ruídos.

Prompt Base: "Atue como um Analista de People Analytics. Busque as 3 vagas mais recentes para [Profissão] [Nível] no formato [Modo]. Analise profundamente cada descrição e extraia um JSON estrito contendo: { "job_id": "", "title": "", "company": "", "tech_stack_required": [], "soft_skills_required": [], "hidden_challenges": "O que a empresa realmente precisa resolver com essa contratação?" }."

Output: Validação via JSON Schema para garantir que o Conductor receba dados perfeitamente estruturados.

Fase 2: Gap Analysis & RAG Strategy (Novo)
Ação: Antes de reescrever, cruza o histórico do candidato com os requisitos da vaga para descobrir o que falta.

Prompt Base: "Analise o perfil do candidato [Croqui] versus a vaga [JSON da Fase 1]. Gere um relatório de 'Gap Analysis'. Mapeie quais competências o candidato possui que atendem à vaga, quais podem ser inferidas e quais são gaps reais. Defina a estratégia de narrativa para mitigar os gaps."

Output: Estratégia de posicionamento (strategy.json).

Fase 3: Iterative ATS Optimization (Writer + Critic Loop)
Esta fase envolve dois agentes conversando entre si via Conductor.

Agente A (Writer):

Ação: Escreve a primeira versão do currículo aplicando a estratégia da Fase 2.

Regra: Usar verbos de ação focados em impacto (Método XYZ do Google: Fiz X, medido por Y, resultando em Z).

Agente B (ATS Critic):

Ação: Simula um sistema Gupy/Workday. Avalia o output do Agente A.

Prompt: "Avalie este currículo para esta vaga. Dê uma pontuação de 0 a 100 baseada em densidade de palavras-chave, clareza métrica e legibilidade. Se a nota for < 90, forneça um JSON com os erros e o que reescrever. Se > 90, aprove."

Workflow: O Conductor repete esse loop até o Critic aprovar (limite de 3 iterações).

Output Final: optimized_resume.md.

Fase 4: Semantic PDF Rendering
Ação: Conversão de Markdown para PDF otimizado para Parsers.

Requisito do Estado da Arte:

Uso de Puppeteer injetando um HTML/CSS com tags semânticas (<header>, <section id="experience">).

Textos devem ser 100% selecionáveis (nada de renderização em imagem).

Inserção de Metadata no PDF (título, autor, palavras-chave da vaga nas propriedades do arquivo).

Output: [Empresa]_[Cargo]_[NomeCandidato].pdf.

Fase 5: 360º Prep & Outreach Toolkit
Ação: Preparar o candidato não apenas para a entrevista, mas para a prospecção ativa.

Outputs Gerados:

Plano de Estudos (Interview Script): Perguntas STAR, testes de código/cases prováveis e cronograma de 3 dias.

Cold DM (LinkedIn): Um script curto e persuasivo de 400 caracteres para o candidato enviar diretamente para os Tech Recruiters ou Tech Leads daquela empresa.

Cover Letter (Opcional): Carta de apresentação focada em impacto, caso o ATS exija.

4. Diretrizes Técnicas Avançadas para o Gemini CLI
Structured Outputs: Utilize a feature response_mime_type: application/json nas Fases 1, 2 e 3 (Critic) para evitar que o LLM retorne texto solto e quebre o orquestrador.

Context Caching: Se o croqui do usuário for muito grande (ex: histórico de 15 anos), utilize o Context Caching do Gemini para economizar tokens nas múltiplas chamadas da Fase 3.

Telemetria de CLI: Implemente barras de progresso (ex: biblioteca rich ou tqdm em Python) para mostrar o status em tempo real: [✓] Vagas Encontradas -> [↻] Otimizando Currículo (Iteração 2/3) -> [✓] PDF Gerado.

# Product Guide: AutoCareer.AI (Next-Gen Edition)

## 1. Product Vision

AutoCareer.AI is a sophisticated, multi-agent ecosystem designed to revolutionize career intelligence. It automates and optimizes the entire job application lifecycle, from market analysis to interview preparation. By leveraging advanced AI, including semantic search, Retrieval-Augmented Generation (RAG), and a unique iterative optimization loop, the system acts as a personal career strategist, ensuring candidates are perfectly positioned for their target roles.

## 2. Core Problem

The modern job market is saturated and highly competitive. Job seekers struggle to:
- Identify the best-fit opportunities from a sea of listings.
- Tailor their resumes effectively for each application to pass Applicant Tracking Systems (ATS).
- Understand the hidden requirements and challenges of a role.
- Prepare comprehensively for technical and behavioral interviews.

AutoCareer.AI addresses these challenges by providing an automated, data-driven, and strategic approach to job hunting.

## 3. Target Audience

- **Primary:** Mid-to-Senior level tech professionals (Software Engineers, Data Scientists, Product Managers) looking to optimize their career progression.
- **Secondary:** Ambitious junior professionals aiming to accelerate their entry into the tech industry.

## 4. Key Features & Workflow

The system operates through a modular, five-phase pipeline orchestrated by Conductor:

### Phase 1: Market Intelligence & Scraper Agent
- **Action:** Performs hyper-segmented job searches using advanced semantic analysis to identify the top 3 most relevant and recent opportunities.
- **Output:** A structured JSON object for each job, detailing required skills, company information, and inferred "hidden challenges" of the role.

### Phase 2: Gap Analysis & RAG Strategy
- **Action:** Ingests the candidate's profile (resume, portfolio, LinkedIn) and compares it against the target job's requirements to perform a detailed gap analysis.
- **Output:** A strategic narrative and positioning plan to mitigate identified gaps and highlight the candidate's strengths.

### Phase 3: Iterative ATS Optimization (Writer + Critic Loop)
- **Action:** A "Writer" agent drafts a resume based on the positioning strategy. A "Critic" agent then simulates an advanced ATS (like Gupy or Workday), scoring the resume.
- **Workflow:** This loop continues until the resume scores above a 90% match threshold, ensuring maximum ATS compatibility and impact.
- **Output:** A highly optimized, machine-readable `optimized_resume.md`.

### Phase 4: Semantic PDF Rendering
- **Action:** Converts the final Markdown resume into a semantically structured PDF.
- **Technical Specs:** Uses Puppeteer to inject a semantic HTML/CSS structure, ensuring all text is selectable and machine-parsable. PDF metadata is populated with relevant keywords from the job description.
- **Output:** A professionally formatted, ATS-friendly PDF resume.

### Phase 5: 360º Prep & Outreach Toolkit
- **Action:** Generates a comprehensive toolkit to prepare the candidate for the final stages.
- **Outputs:**
    - **Interview Prep Plan:** A 3-day study guide with likely technical questions, STAR method examples for behavioral questions, and case studies.
    - **LinkedIn Cold DM Script:** A concise, persuasive message for proactive outreach to recruiters or team leads.
    - **Cover Letter:** A tailored, impact-focused cover letter.

## 5. Technical & UX Principles
- **Structured Outputs:** All agent communications will use structured data (JSON) to ensure pipeline reliability.
- **Efficiency:** Utilizes advanced techniques like Context Caching for large inputs to manage token consumption.
- **User Experience:** A rich CLI interface with real-time progress bars will provide full visibility into the agent's operations.
- **Multi-lingual Support:** The system is designed to handle job searches and document generation in multiple languages.
