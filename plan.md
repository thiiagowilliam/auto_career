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