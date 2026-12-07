# Rumeia — Arquitetura de Informação

> **Documento:** 02 — Arquitetura de Informação
> **App:** Rumeia — clareza de carreira e propósito
> **Tagline:** "Encontre o rumo. Recomece com clareza."
> **Público:** adultos de 25 a 35+ em crise de direção profissional, estagnação e falta de propósito
> **Status:** documento de trabalho (não publicado)
> **Repositório:** https://github.com/davidcavalcante15-ux/rumeia
> **Data:** 07/12/2026

---

## 0. Leitura rápida

- **Navegação principal:** 5 abas inferiores — Início (Hub de Clareza), Profissões (Raio-X de Mercado), Mentores & Especialistas, IA Copiloto, Evolução.
- **Loop central:** Plano Rumeia 90 — Diagnóstico → Foco → Sprints semanais → Revisão.
- **Conceito operacional:** "sessão cirúrgica" — a IA prepara (dossiê pré-sessão), o humano executa.
- **Planos:** Essencial R$ 29,90/mês · Pro R$ 59,90/mês · Imersão R$ 119,90/mês. Sessões avulsas R$ 250–1.500.
- **Regra de conteúdo:** este documento não afirma parcerias, números de mercado como fato nem credenciais de profissionais. Onde houver dado de mercado (ex.: salário), ele só aparece com fonte e data, ou não aparece.

---

## 1. Mapa da arquitetura de informação

```
RUMEIA
│
├── ONBOARDING (antes das abas)
│   ├── Boas-vindas
│   ├── Diagnóstico inicial (perguntas)
│   ├── Consentimento LGPD
│   └── Resultado do diagnóstico → Foco inicial → Início
│
├── ABA 1 — INÍCIO (Hub de Clareza)
│   ├── Resumo do Plano 90 (progresso, semana atual, próximo passo)
│   ├── Diagnóstico contínuo (check-in rápido)
│   ├── Trilhas de recomeço
│   │   ├── Trilha: detalhe (etapas, progresso)
│   │   └── Trilha: etapa (conteúdo + ação)
│   ├── Atalho: Sessão sob demanda
│   └── Lembretes e próximos eventos
│
├── ABA 2 — PROFISSÕES (Raio-X de Mercado)
│   ├── Lista de profissões (busca + filtros)
│   ├── Ficha da profissão
│   │   ├── Rotina real
│   │   ├── Salário (com fonte e data)
│   │   ├── Habilidades
│   │   ├── Impacto da IA
│   │   └── Cursos
│   └── Comparar profissões (até 2)
│
├── ABA 3 — MENTORES & ESPECIALISTAS
│   ├── Busca e filtros
│   ├── Perfil do mentor
│   │   ├── Sobre / abordagem
│   │   ├── Avaliações
│   │   └── Disponibilidade
│   ├── Agendar sessão
│   │   ├── Escolha de horário
│   │   ├── Tipo de sessão
│   │   ├── Pagamento
│   │   └── Confirmação
│   ├── Sala de sessão
│   │   ├── Pré-sessão (dossiê)
│   │   ├── Durante (notas)
│   │   └── Pós-sessão (avaliação)
│   └── Minhas sessões (agendadas, passadas, remarcar/cancelar)
│
├── ABA 4 — IA COPILOTO (home das ferramentas)
│   ├── Mapeador de Travamento
│   │   ├── Entrevista guiada
│   │   ├── Mapa visual do travamento
│   │   └── Cenários de desbloqueio
│   ├── Preparador Pré-Sessão
│   │   ├── Perguntas
│   │   ├── Dossiê gerado
│   │   └── Enviar ao mentor
│   ├── Pós-Sessão
│   │   ├── Resumo
│   │   ├── Plano de ação em etapas
│   │   └── Compromissos
│   ├── Simulador de conversas difíceis
│   │   ├── Escolha de cenário
│   │   ├── Simulação
│   │   └── Feedback
│   └── Grupos de apoio
│       ├── Lista de grupos por fase de vida
│       ├── Regras do grupo
│       └── Conversa do grupo
│
├── ABA 5 — EVOLUÇÃO
│   ├── Diário de clareza
│   │   ├── Nova entrada
│   │   └── Histórico de entradas
│   ├── Padrões detectados
│   ├── Metas semanais
│   └── Plano 90 — visão completa
│       ├── Visão da semana
│       ├── Sprints
│       └── Revisão (semanal e de ciclo)
│
└── PERFIL / ASSINATURA (acesso pelo avatar no topo)
    ├── Perfil (dados, preferências)
    ├── Plano atual
    ├── Upgrade / troca de plano
    ├── Sessões (histórico e créditos)
    ├── Pagamento
    ├── Notificações
    └── Cancelamento
```

### 1.1. Onde mora cada coisa (decisões de agrupamento)

| Conteúdo | Local | Por quê |
|---|---|---|
| Plano 90 — resumo da semana | Início (resumo) + Evolução (visão completa) | Resumo no hub para ação diária; detalhe em Evolução para revisão |
| Sprints semanais | Evolução → Plano 90 | Sprint é unidade de progresso, não de descoberta |
| Trilhas de recomeço | Início | São o "próximo passo" do hub |
| Sessão sob demanda | Início (atalho) + Mentores (fluxo completo) | Atalho encurta o caminho; o fluxo mora onde o mentor mora |
| Ferramentas de IA | IA Copiloto | Um só lugar para tudo que a IA faz; evita espalhar IA pelo app |
| Grupos de apoio | IA Copiloto → Grupos de apoio | Grupo é ferramenta de apoio, não aba própria (evita aba 6) |
| Diário de clareza | Evolução | Diário é registro de progresso, não ferramenta de IA |
| Minhas sessões | Mentores → Minhas sessões | Sessão pertence ao contexto do mentor |
| Assinatura e pagamento | Perfil / Assinatura | Separado das abas para não poluir a navegação de uso diário |

### 1.2. Profundidade máxima

Nenhum fluxo principal passa de **4 níveis** a partir de uma aba (aba → seção → tela → detalhe). O agendamento é o fluxo mais longo: Mentores → Perfil do mentor → Agendar → Pagamento → Confirmação (5 telas, mas 1 fluxo linear, sem ramificação).

---

## 2. Princípios de UX

1. **Clareza antes de volume.** Uma tela, uma decisão. Se uma tela precisa explicar demais, ela está tentando fazer duas coisas — divida.
2. **Um próximo passo por tela.** Toda tela termina com uma única ação principal visível. Ações secundárias ficam em texto, nunca em botão concorrente.
3. **Linguagem adulta, sem jargão de autoajuda.** Fala direta, concreta, sem "desperte seu potencial" ou "você é capaz de tudo". Frases curtas, verbos de ação, nada de promessa de resultado.
4. **Progresso visível, sempre.** O usuário precisa ver onde está no Plano 90, na trilha e na semana — sem abrir outra tela. Progresso é o antídoto da estagnação.
5. **A IA prepara, o humano decide.** Nenhuma ferramenta de IA apresenta sua saída como verdade final. Todo dossiê, mapa ou resumo traz "revise e edite antes de usar" e permite edição.
6. **Nada de dado sem fonte e data.** Salário, demanda e qualquer número de mercado só aparecem acompanhados de fonte e data de referência. Sem fonte, o campo mostra "sem dados verificados" — nunca um número inventado.
7. **Sem beco sem saída.** Todo estado vazio, erro ou bloqueio termina com uma ação concreta (tentar de novo, falar com suporte, ver alternativa gratuita). Nenhuma tela termina em "nada aqui".
8. **Respeito ao momento do usuário.** O app não empurra sessão, upgrade ou conteúdo no meio de um exercício. Ofertas aparecem em pontos de decisão (paywall, fim de fluxo), nunca no meio de uma ferramenta.

---

## 3. Wireframes textuais das telas principais

**Convenção de leitura.** Cada tela segue o mesmo formato: Objetivo → Componentes (de cima para baixo) → Estados → CTAs (texto exato) → Ao tocar. "CTA principal" é o botão de ação única da tela. Textos de botão entre aspas são literais.

---

### 3.1. Onboarding

#### 3.1.1. Boas-vindas

**Objetivo:** apresentar o Rumeia em uma tela e levar o usuário ao diagnóstico inicial sem prometer resultado.

**Componentes (de cima para baixo):**
1. Logotipo Rumeia + marca d'água sutil (rumeia/bússola)
2. Título: "Encontre o rumo. Recomece com clareza."
3. Subtítulo (2 linhas): "Um plano de 90 dias para sair da estagnação e decidir o próximo passo da sua carreira — com diagnóstico, foco e acompanhamento."
4. Três itens com ícone + texto curto:
   - "Diagnóstico — entenda onde você está travado"
   - "Plano de 90 dias — um foco por vez, em sprints semanais"
   - "Mentores e IA — preparo com IA, decisão com pessoas"
5. Nota pequena: "Sem promessas milagrosas. O trabalho é seu; o Rumeia organiza o caminho."
6. CTA principal: "Começar meu diagnóstico"
7. Link de texto: "Já tenho conta? Entrar"

**Estados:**
- *Carregando:* tela de abertura (splash) com logotipo por até 2 s.
- *Erro:* se o app não carregar os textos iniciais, mostra "Não foi possível carregar. Verifique sua conexão." + botão "Tentar de novo".

**Ao tocar:**
- "Começar meu diagnóstico" → primeira pergunta do diagnóstico inicial (3.1.2).
- "Já tenho conta? Entrar" → tela de login (e-mail + senha).

#### 3.1.2. Perguntas do diagnóstico inicial

**Objetivo:** coletar o mínimo necessário para gerar o primeiro foco do Plano 90. São 8 perguntas, uma por tela, com barra de progresso "Pergunta X de 8".

**Componentes (de cima para baixo):**
1. Barra de progresso + "Pergunta X de 8" + botão "Voltar" (a partir da 2ª)
2. Pergunta em destaque (título)
3. Texto de apoio curto (1 linha, quando necessário)
4. Área de resposta (varia por pergunta — ver tabela)
5. CTA principal: "Continuar"
6. Link de texto: "Pular esta pergunta" (apenas nas perguntas 5–8)

| # | Pergunta | Formato de resposta |
|---|---|---|
| 1 | "O que mais pesa hoje na sua vida profissional?" | Escolha única (5 opções: "Não sei para onde ir" / "Estou estagnado" / "Quero mudar de área" / "Quero crescer onde estou" / "Me sinto sem propósito") |
| 2 | "Como está sua situação atual?" | Escolha única ("Empregado" / "Desempregado" / "Autônomo/freelancer" / "Estudando" / "Em transição") |
| 3 | "Há quanto tempo você se sente assim?" | Escolha única ("Menos de 6 meses" / "6 meses a 1 ano" / "1 a 3 anos" / "Mais de 3 anos") |
| 4 | "O que você faz hoje?" | Campo de texto livre curto (cargo/área) + sugestão de preenchimento automático |
| 5 | "O que você gostaria de estar fazendo daqui a 1 ano?" | Texto livre (opcional) |
| 6 | "Quanto tempo por semana você consegue dedicar a isso?" | Escolha única ("Até 2h" / "2 a 5h" / "5 a 10h" / "Mais de 10h") |
| 7 | "O que já tentou antes?" | Múltipla escolha ("Cursos" / "Mentoria" / "Mudar de emprego" / "Nada ainda" / "Outro") |
| 8 | "Como prefere ser acompanhado?" | Múltipla escolha ("Sozinho, com as ferramentas" / "Com mentor humano" / "Em grupo" / "Ainda não sei") |

**Estados:**
- *Vazio:* nenhuma opção selecionada → CTA "Continuar" desabilitado (cinza, sem ação).
- *Preenchido:* opção selecionada → CTA habilitado.
- *Erro:* falha ao salvar a resposta → mensagem inline "Não salvamos sua resposta. Toque em Continuar para tentar de novo." — a resposta não se perde.

**Ao tocar:**
- "Continuar" → salva a resposta e avança para a próxima pergunta. Na pergunta 8 → tela de consentimento LGPD (3.1.3).
- "Voltar" → pergunta anterior, com a resposta anterior preservada.
- "Pular esta pergunta" → avança sem salvar; a pergunta fica marcada como "não respondida" no diagnóstico.

#### 3.1.3. Consentimento LGPD

**Objetivo:** obter consentimento explícito e informado antes de qualquer uso de dados do diagnóstico, em linguagem simples.

**Componentes (de cima para baixo):**
1. Título: "Seus dados, suas regras"
2. Texto curto (3 frases): o que é coletado (respostas do diagnóstico, uso do app), para quê (gerar o plano e as ferramentas de IA) e o que NÃO acontece (os dados não são vendidos nem compartilhados com terceiros sem sua autorização).
3. Checkbox 1 (obrigatório): "Li e concordo com o uso dos meus dados para gerar meu plano e as ferramentas do Rumeia."
4. Checkbox 2 (opcional): "Aceito receber lembretes e conteúdos por e-mail e notificação."
5. Links de texto: "Política de Privacidade" e "Termos de Uso" (abrem em visualizador interno).
6. CTA principal: "Concordo e ver meu resultado"

**Estados:**
- *Vazio:* checkbox 1 desmarcado → CTA desabilitado.
- *Erro:* falha ao registrar o consentimento → "Não conseguimos registrar. Toque de novo." + botão "Tentar de novo".

**Ao tocar:**
- "Concordo e ver meu resultado" → gera o resultado do diagnóstico (tela de transição com carregamento, máx. 5 s) → Início (Hub de Clareza) com o primeiro foco sugerido.
- "Política de Privacidade" / "Termos de Uso" → visualizador interno; ao fechar, volta para esta tela com as escolhas preservadas.

---

### 3.2. Início / Hub de Clareza

**Objetivo:** em uma rolagem, responder "onde estou, o que faço agora e o que vem depois". É a tela que o usuário abre todos os dias.

**Componentes (de cima para baixo):**
1. Topo: saudação "Olá, [nome]" + data de hoje + avatar (toque → Perfil / Assinatura)
2. **Cartão Plano 90** (destaque visual):
   - "Plano 90 — Semana X de 13"
   - Barra de progresso do ciclo + "Dia Y de 90"
   - Foco atual (1 linha): "Foco da semana: [foco]"
   - Próximo passo (1 linha, com checkbox): "[próxima ação]"
   - CTA de texto: "Ver meu Plano 90 →" (vai para Evolução → Plano 90)
3. **Cartão Diagnóstico contínuo:**
   - "Como você está hoje?" + 5 opções rápidas de humor/energia (ícones com rótulo: "Travado", "Cansado", "Neutro", "Motivado", "Claro")
   - Após escolher: confirmação "Registrado. Valeu por checar." + link "Ver meus padrões →"
4. **Seção Trilhas de recomeço:**
   - Título da seção + "Ver todas →"
   - Cartões horizontais (rolagem lateral): nome da trilha, nº de etapas, progresso, tempo estimado
5. **Cartão Sessão sob demanda:**
   - "Precisa falar com alguém agora?"
   - "Sessões avulsas a partir de R$ 250. A IA prepara o dossiê; o mentor conduz."
   - CTA: "Ver mentores disponíveis"
6. **Próximos eventos:** sessão agendada (data/hora + mentor) ou estado vazio "Nenhuma sessão agendada."
7. Navegação inferior (5 abas)

**Estados:**
- *Vazio (usuário novo, sem plano):* cartão Plano 90 mostra "Seu plano está pronto" + CTA "Ver meu foco inicial" (em vez do progresso).
- *Vazio (sem trilha iniciada):* cartões de trilha mostram "Começar" em vez de progresso.
- *Vazio (sem sessão):* seção de eventos mostra "Nenhuma sessão agendada." + link "Agendar uma sessão".
- *Carregando:* esqueletos (skeleton) nos cartões por até 2 s; nunca tela branca.
- *Erro:* falha de rede → banner no topo "Você está offline. Mostrando seus dados salvos." + conteúdo em cache; botão "Tentar de novo" no banner.

**CTAs e ao tocar:**
- "Ver meu Plano 90 →" → Evolução → Plano 90.
- Opção de humor/energia → registra o check-in do dia; segunda escolha no mesmo dia substitui a anterior.
- "Ver meus padrões →" → Evolução → Padrões detectados.
- Cartão de trilha → detalhe da trilha.
- "Ver mentores disponíveis" → Mentores & Especialistas com filtro "disponível hoje".
- Evento de sessão → Sala de sessão (pré-sessão).

---

### 3.3. Plano 90 (Evolução → Plano 90)

**Objetivo:** mostrar o ciclo completo — onde estou na semana, o que falta no sprint e o que a revisão vai avaliar.

**Componentes (de cima para baixo):**
1. Cabeçalho: "Plano 90" + ciclo atual ("Ciclo 1 — [data de início] a [data de fim]") + botão "Editar foco"
2. Linha do tempo do ciclo (4 fases, com a atual destacada):
   `Diagnóstico ✓ → Foco (atual) → Sprints semanais → Revisão`
3. **Visão da semana:**
   - "Semana X de 13" + datas da semana
   - Meta da semana (1 frase, editável)
   - Lista de ações da semana, cada uma com checkbox, prazo e origem (trilha, sessão, IA)
4. **Sprints:**
   - Sprint atual em destaque (nº, datas, progresso em %)
   - Lista das sprints anteriores (concluída / em andamento / pulada) com % de conclusão
   - CTA de texto: "Ver sprint anterior"
5. **Revisão:**
   - Próxima revisão: data + "O que será avaliado: foco, ações concluídas, clareza (nota de 1 a 5)"
   - Última revisão (se houver): nota de clareza + 1 frase de resumo
   - CTA: "Fazer revisão da semana" (habilitado a partir de sexta-feira da semana corrente)
6. CTA principal (fixo no rodapé): "Concluir ação de hoje"

**Estados:**
- *Vazio:* nenhuma ação na semana → "Nenhuma ação nesta semana. Toque em Adicionar ação." + botão "Adicionar ação".
- *Preenchido:* ações com checkbox; ao marcar todas, o cartão da semana mostra "Semana concluída. Bom trabalho." + CTA "Fazer revisão da semana".
- *Carregando:* esqueleto da lista de ações.
- *Erro:* "Não carregamos seu plano. Toque para tentar de novo." + botão "Tentar de novo".

**Ao tocar:**
- Checkbox de ação → marca como concluída (com animação curta) e atualiza o progresso da sprint.
- "Editar foco" → tela de edição do foco (texto + data de revisão do foco).
- "Fazer revisão da semana" → fluxo de revisão (4 perguntas curtas, nota de clareza, resumo gerado).
- "Concluir ação de hoje" → marca a próxima ação pendente como concluída e rola para a seguinte.

---

### 3.4. Profissões / Raio-X

#### 3.4.1. Lista de profissões

**Objetivo:** deixar o usuário explorar profissões e comparar opções antes de decidir um foco.

**Componentes (de cima para baixo):**
1. Campo de busca: "Buscar profissão…" (com ícone de lupa)
2. Filtros (chips roláveis): "Todas" · "Em alta demanda" · "Transição comum" · "Remoto" · "Sem faculdade" · "Com IA" — toque alterna o filtro; múltiplos filtros somam.
3. Ordenar por (menu): "Relevância" / "Salário (maior)" / "Salário (menor)" / "A–Z"
4. Lista de cartões, cada um com: nome da profissão, 1 linha de descrição, faixa salarial com fonte ("R$ X–Y · Fonte: [fonte], [mês/ano]"), selo quando aplicável ("Impacto da IA: alto/médio/baixo") e seta.
5. Contador: "N profissões"

**Estados:**
- *Vazio (busca sem resultado):* "Nenhuma profissão encontrada para '[termo]'." + botão "Limpar busca".
- *Vazio (filtro sem resultado):* "Nenhum resultado com esses filtros." + botão "Limpar filtros".
- *Carregando:* esqueleto de 3 cartões.
- *Erro:* "Não carregamos a lista. Toque para tentar de novo."

**Ao tocar:**
- Cartão → ficha da profissão (3.4.2).
- Chip de filtro → aplica/remove o filtro e recarrega a lista.
- "Comparar" (ícone no cartão, ao manter pressionado ou no menu) → adiciona à comparação (máx. 2); com 2 selecionadas aparece o botão "Comparar agora".

#### 3.4.2. Ficha da profissão

**Objetivo:** dar uma visão honesta da profissão — rotina, dinheiro, habilidades, risco de IA e caminho de entrada — sem vender a profissão.

**Componentes (de cima para baixo):**
1. Cabeçalho: nome da profissão + botão "Salvar" (favorito) + botão "Compartilhar"
2. Resumo em 2 linhas
3. **Rotina real:** 3–5 itens em lista ("Como é um dia típico"), cada um com 1 frase
4. **Salário:** faixa ("R$ X a R$ Y por mês") + nível (júnior/pleno/sênior, quando houver dado) + fonte e data em destaque: "Fonte: [nome da fonte], [mês/ano]." — se não houver dado verificado: "Sem dados verificados de salário para esta profissão."
5. **Habilidades:** duas colunas — "Técnicas" e "Comportamentais", cada uma com 3–6 itens
6. **Impacto da IA:** selo (alto/médio/baixo) + 2–3 frases explicando o que a IA já faz e o que continua humano; sem previsões numéricas sem fonte
7. **Cursos:** lista de cursos (nome, instituição/plataforma, formato, duração, preço quando informado) — sem selo de "recomendado pelo Rumeia" salvo quando houver critério explícito
8. CTA principal (fixo no rodapé): "Definir como meu foco" — só aparece se o usuário não tiver esse foco ativo
9. Link de texto: "Comparar com outra profissão"

**Estados:**
- *Carregando:* esqueleto das seções.
- *Erro:* "Não carregamos esta ficha." + botão "Tentar de novo".
- *Salvo:* botão "Salvar" muda para "Salvo ✓".

**Ao tocar:**
- "Definir como meu foco" → confirmação ("Seu foco atual será substituído. Continuar?") → foco atualizado no Plano 90 + retorno ao Início com confirmação.
- "Salvar" → adiciona aos favoritos (visível na lista com selo "Salva").
- Curso → abre a página do curso no navegador interno (sem sair do app).

---

### 3.5. Mentores & Especialistas

#### 3.5.1. Busca e filtros

**Objetivo:** encontrar um mentor adequado ao momento do usuário, não o "melhor" em abstrato.

**Componentes (de cima para baixo):**
1. Campo de busca: "Buscar por nome ou especialidade…"
2. Filtros (chips): "Disponível hoje" · "Transição de carreira" · "Propósito" · "Liderança" · "Primeiro emprego" · "Preço: até R$ 500" · "Online" · "Presencial"
3. Ordenar por: "Disponibilidade" / "Avaliação" / "Preço (menor)" / "Preço (maior)"
4. Lista de cartões de mentor: foto, nome, especialidade (1 linha), avaliação (estrelas + nº de avaliações), preço da sessão ("a partir de R$ X"), próximo horário livre ("Hoje, 18h" / "Amanhã, 9h"), selo "Novo" quando aplicável
5. CTA de texto no topo: "Não sabe por onde começar? Fazer o Mapeador de Travamento →"

**Estados:**
- *Vazio (busca sem resultado):* "Nenhum mentor encontrado." + botão "Limpar busca" + sugestão "Ver todos os mentores".
- *Vazio (sem disponibilidade):* cartão mostra "Sem horários nesta semana" em vez do próximo horário.
- *Carregando:* esqueleto de 3 cartões.
- *Erro:* "Não carregamos os mentores." + botão "Tentar de novo".

**Ao tocar:**
- Cartão → perfil do mentor (3.5.2).
- "Fazer o Mapeador de Travamento →" → Copiloto → Mapeador de Travamento.

#### 3.5.2. Perfil do mentor

**Objetivo:** dar informação suficiente para decidir o agendamento — quem é, como trabalha, o que outros dizem e quando está livre.

**Componentes (de cima para baixo):**
1. Cabeçalho: foto grande, nome, especialidade, avaliação (estrelas + nº de avaliações), selo de verificação "Perfil verificado pelo Rumeia"
2. **Sobre:** texto curto (até 4 linhas, com "Ler mais")
3. **Como trabalha:** formato das sessões (online/presencial), duração (ex.: 50 min), o que acontece na sessão (3 itens)
4. **Experiência:** lista de experiências informadas pelo mentor (cargo, área, período) — apresentadas como declaradas pelo profissional, sem selo de checagem externa
5. **Avaliações:** nota média + distribuição (5 a 1 estrela) + 3 avaliações recentes (texto, autor com inicial, data); link "Ver todas as avaliações"
6. **Disponibilidade:** próximos 7 dias em grade (dia + horários livres); toque num horário pré-seleciona para o agendamento
7. CTA principal (fixo no rodapé): "Agendar sessão — a partir de R$ X"

**Estados:**
- *Sem avaliações:* "Este mentor ainda não tem avaliações." (sem estrelas vazias inventadas)
- *Sem horários:* "Sem horários livres nos próximos 7 dias." + botão "Avise-me quando abrir horário"
- *Carregando:* esqueleto.
- *Erro:* "Não carregamos este perfil." + botão "Tentar de novo".

**Ao tocar:**
- Horário na grade → seleciona o horário e avança para Agendar sessão (3.6) com horário pré-preenchido.
- "Agendar sessão — a partir de R$ X" → Agendar sessão (3.6).
- "Ver todas as avaliações" → lista completa de avaliações.
- "Avise-me quando abrir horário" → confirmação "Vamos te avisar." + opção de desfazer.

---

### 3.6. Agendar sessão

**Objetivo:** fechar o agendamento em 4 passos claros, sem surpresa de preço.

**Componentes (de cima para baixo):**
1. Indicador de passos: `1 Horário → 2 Tipo → 3 Pagamento → 4 Confirmação`
2. **Passo 1 — Horário:** grade de 7 dias + horários livres; mostra duração (50 min) e fuso ("Horários em BRT")
3. **Passo 2 — Tipo:** cartões de tipo de sessão (ex.: "Sessão única — R$ X" / "Sessão + dossiê prévio — R$ Y"), cada um com 2 linhas de descrição; o preço total aparece em destaque
4. **Passo 3 — Pagamento:** resumo (mentor, data, hora, tipo, valor), método de pagamento (cartão salvo / novo cartão / Pix), campo de cupom (opcional)
5. **Passo 4 — Confirmação:** resumo completo + "O que acontece agora" (dossiê pré-sessão, lembrete 1h antes, link da sala)
6. CTA principal por passo: "Continuar" → "Continuar" → "Confirmar pagamento" → "Concluir"
7. Link de texto em todos os passos: "Cancelar agendamento"

**Estados:**
- *Horário indisponível (alguém agendou antes):* o horário some da grade; se já estava selecionado, aviso "Este horário acabou de ser ocupado. Escolha outro." e volta ao passo 1.
- *Erro de pagamento:* "Pagamento não aprovado. Verifique os dados ou tente outro método." — o agendamento NÃO é criado; o horário fica reservado por 10 min com contador visível.
- *Carregando:* "Processando pagamento…" com indicador; botão desabilitado.
- *Sucesso:* tela de confirmação com resumo + botões "Preparar minha sessão" (vai ao Preparador Pré-Sessão) e "Ver minhas sessões".

**Ao tocar:**
- "Continuar" → avança o passo, validando a seleção (sem horário ou sem tipo, o botão fica desabilitado).
- "Confirmar pagamento" → processa o pagamento; em caso de sucesso, cria a sessão e mostra a confirmação.
- "Cancelar agendamento" → confirmação "Sair sem agendar?" → volta ao perfil do mentor.
- "Preparar minha sessão" → Copiloto → Preparador Pré-Sessão com a sessão já vinculada.

---

### 3.7. Sala de sessão

A sala tem três momentos — pré, durante e pós — na mesma tela, com o estado mudando conforme o horário da sessão.

#### 3.7.1. Pré-sessão (dossiê)

**Objetivo:** garantir que o usuário chegue preparado e que o mentor tenha contexto — a "sessão cirúrgica" começa aqui.

**Componentes (de cima para baixo):**
1. Cabeçalho: mentor, data, hora, duração, tipo de sessão + contador "Começa em Xh Ymin"
2. **Dossiê pré-sessão** (gerado pelo Preparador; se ainda não existir, cartão vazio):
   - Resumo do momento atual (3–5 linhas)
   - Objetivo da sessão (1 frase)
   - 3 perguntas prioritárias
   - Contexto: foco do Plano 90, semana atual, padrões do diário
   - Selo "Enviado ao mentor em [data/hora]" ou botão "Enviar ao mentor"
3. Botão de texto: "Editar dossiê" (abre o Preparador Pré-Sessão)
4. Checklist de preparo: "Dossiê enviado" · "Local silencioso reservado" · "Anotei minhas perguntas"
5. CTA principal: "Entrar na sala" (habilitado 10 min antes do horário)
6. Link de texto: "Remarcar ou cancelar" (regras em 4.9)

**Estados:**
- *Vazio (sem dossiê):* cartão "Você ainda não preparou esta sessão." + botão "Preparar agora" (vai ao Preparador).
- *Dossiê não enviado:* botão "Enviar ao mentor" visível; aviso "O mentor só vê o dossiê depois que você enviar."
- *Carregando:* esqueleto do dossiê.
- *Erro:* "Não carregamos sua sessão." + botão "Tentar de novo".

**Ao tocar:**
- "Enviar ao mentor" → envia o dossiê; o selo muda para "Enviado ao mentor em [data/hora]" e o botão some.
- "Entrar na sala" → abre a sala de vídeo (durante a sessão, 3.7.2). Antes de 10 min do horário, o botão mostra "A sala abre 10 min antes" e fica desabilitado.

#### 3.7.2. Durante a sessão (notas)

**Objetivo:** registrar o que importa sem tirar a atenção da conversa.

**Componentes (de cima para baixo):**
1. Vídeo do mentor (área principal) + miniatura do próprio vídeo + controles (microfone, câmera, sair)
2. Cronômetro da sessão ("32 min de 50 min") + aviso aos 5 min finais ("Faltam 5 minutos")
3. **Notas:** campo de texto rápido + botão "Adicionar nota" (a nota fica com o horário da sessão); lista de notas já feitas (toque para editar/excluir)
4. **Dossiê à vista:** botão "Ver dossiê" abre o dossiê em painel lateral (sem sair da sala)
5. Botão de texto: "Encerrar sessão" (pede confirmação: "Encerrar agora? O mentor será avisado.")

**Estados:**
- *Sem notas:* campo vazio com placeholder "Anote aqui — uma frase basta."
- *Conexão instável:* banner "Conexão instável. Suas notas estão salvas neste aparelho."
- *Queda de vídeo:* "O vídeo caiu. Tentando reconectar…" + botão "Sair e entrar de novo"; as notas não se perdem.
- *Sessão encerrada pelo mentor:* "A sessão foi encerrada." + botão "Ir para o pós-sessão".

**Ao tocar:**
- "Adicionar nota" → salva a nota com o minuto da sessão e limpa o campo.
- "Encerrar sessão" → confirmação → encerra e vai para o Pós-Sessão (3.11).
- Controles de microfone/câmera → ligam/desligam imediatamente, com estado visual claro (ícone + rótulo, não só cor).

#### 3.7.3. Pós-sessão (avaliação)

**Objetivo:** fechar o ciclo da sessão com avaliação e encaminhar para o plano de ação.

**Componentes (de cima para baixo):**
1. Título: "Sessão concluída"
2. Avaliação do mentor: 5 estrelas + campo opcional "O que foi mais útil?" + checkbox "Recomendaria este mentor"
3. Avaliação da própria clareza: "Depois desta sessão, sua clareza está…" (escala 1–5: "Mais confuso" a "Muito mais claro")
4. CTA principal: "Enviar avaliação e ver meu plano de ação"
5. Link de texto: "Pular avaliação"

**Estados:**
- *Vazio:* nenhuma estrela selecionada → CTA desabilitado.
- *Erro:* "Não enviamos sua avaliação." + botão "Tentar de novo" (a avaliação fica salva no aparelho).

**Ao tocar:**
- "Enviar avaliação e ver meu plano de ação" → envia e abre o Pós-Sessão (3.11).
- "Pular avaliação" → abre o Pós-Sessão sem enviar avaliação.

---

### 3.8. Copiloto (home das ferramentas)

**Objetivo:** ser o balcão único das ferramentas de IA — o usuário vê o que a IA pode preparar para ele, sem precisar lembrar o nome de cada ferramenta.

**Componentes (de cima para baixo):**
1. Cabeçalho: "IA Copiloto" + subtítulo "A IA prepara. Você decide. O humano executa."
2. **Cartão de contexto:** "Com base no seu Plano 90, a ferramenta mais útil agora é: [nome da ferramenta]" + botão "Abrir" (recomendação, não obrigação)
3. Grade de ferramentas (cartão por ferramenta, com ícone, nome, 1 linha de descrição e selo de plano quando restrito):
   - Mapeador de Travamento
   - Preparador Pré-Sessão
   - Pós-Sessão
   - Simulador de conversas difíceis
   - Grupos de apoio
4. **Histórico recente:** últimos 3 itens gerados (dossiês, mapas, simulações) com data + botão "Abrir"
5. Aviso fixo no rodapé da tela: "As ferramentas de IA organizam suas ideias. Elas não substituem o mentor nem tomam decisões por você."

**Estados:**
- *Vazio (sem histórico):* seção de histórico mostra "Nada por aqui ainda. Sua primeira ferramenta aparece aqui."
- *Ferramenta bloqueada (plano Essencial):* cartão com selo "Pro" e cadeado; toque abre o paywall (ver seção 5).
- *Carregando:* esqueleto da grade.
- *Erro:* "Não carregamos as ferramentas." + botão "Tentar de novo".

**Ao tocar:**
- Cartão de ferramenta → abre a ferramenta.
- Item do histórico → abre o item gerado.
- Cartão bloqueado → paywall do plano correspondente.

---

### 3.9. Mapeador de Travamento

**Objetivo:** transformar "estou travado" em um mapa visível do que trava — e em cenários concretos de desbloqueio.

#### 3.9.1. Entrevista guiada

**Componentes (de cima para baixo):**
1. Barra de progresso: "Pergunta X de 6" + botão "Sair" (salva o progresso)
2. Pergunta em destaque + texto de apoio (1 linha)
3. Área de resposta (escolha única, múltipla ou texto livre, conforme a pergunta)
4. CTA principal: "Continuar"
5. Link de texto: "Voltar"

Perguntas (fixas, nesta ordem): (1) "O que está acontecendo agora?" (texto livre curto); (2) "O que você já tentou?" (múltipla); (3) "O que te impede de tentar de novo?" (escolha única: medo / dinheiro / tempo / não sei por onde começar / outro); (4) "O que aconteceria se nada mudasse em 1 ano?" (texto livre); (5) "O que seria um primeiro passo aceitável?" (texto livre); (6) "Quão urgente isso parece?" (escala 1–5).

**Estados:**
- *Vazio:* sem resposta → CTA desabilitado (perguntas de texto exigem ao menos 1 caractere; "Pular" disponível nas perguntas 4 e 5).
- *Carregando (geração do mapa):* "Montando seu mapa…" com indicador (máx. 10 s).
- *Erro na geração:* "Não conseguimos montar o mapa. Suas respostas estão salvas." + botão "Tentar de novo".

**Ao tocar:**
- "Continuar" → próxima pergunta; na 6ª → gera o mapa (3.9.2).
- "Sair" → salva o progresso; ao voltar, retoma da pergunta onde parou.

#### 3.9.2. Mapa visual do travamento (em texto)

**Componentes (de cima para baixo):**
1. Título: "Seu mapa de travamento"
2. Mapa em blocos de texto:

```
        ┌─────────────────────────┐
        │  SITUAÇÃO ATUAL         │
        │  [resumo em 1 frase]    │
        └────────────┬────────────┘
                     │
        ┌────────────┴────────────┐
        │  O QUE TRAVA            │
        │  • [trava 1]            │
        │  • [trava 2]            │
        │  • [trava 3]            │
        └────────────┬────────────┘
                     │
        ┌────────────┴────────────┐
        │  O QUE JÁ FOI TENTADO   │
        │  • [tentativa 1]        │
        └────────────┬────────────┘
                     │
        ┌────────────┴────────────┐
        │  CUSTO DE NÃO MUDAR     │
        │  [resumo em 1 frase]    │
        └─────────────────────────┘
```

3. Nota abaixo do mapa: "Este mapa foi montado a partir das suas respostas. Revise antes de usar — edite qualquer bloco."
4. Botão de texto por bloco: "Editar" (abre a resposta original para edição; o mapa é regenerado)
5. CTA principal: "Ver cenários de desbloqueio"

**Estados:**
- *Editado:* bloco editado mostra selo "Editado por você".
- *Erro:* "Não carregamos o mapa." + botão "Tentar de novo".

**Ao tocar:**
- "Editar" → edita o bloco; o mapa é atualizado na tela.
- "Ver cenários de desbloqueio" → 3.9.3.

#### 3.9.3. Cenários de desbloqueio

**Componentes (de cima para baixo):**
1. Título: "Três caminhos possíveis"
2. Três cartões de cenário, cada um com: nome ("Cenário A — Ajuste dentro do atual"), 2–3 linhas de descrição, "Primeiro passo" (1 ação concreta), "Risco" (1 linha honesta), "Tempo estimado"
3. Aviso: "Nenhum cenário é uma recomendação. Compare e escolha — ou leve os três para o mentor."
4. CTA por cartão: "Escolher este cenário" (define o cenário como base do foco, com confirmação)
5. CTA principal (rodapé): "Levar ao Preparador Pré-Sessão"

**Estados:**
- *Cenário escolhido:* cartão marcado com selo "Escolhido" e CTA muda para "Trocar cenário".
- *Sem cenário escolhido:* CTA do rodapé continua disponível.

**Ao tocar:**
- "Escolher este cenário" → confirmação → o cenário vira sugestão de foco no Plano 90 (o usuário confirma ou descarta na tela do Plano).
- "Levar ao Preparador Pré-Sessão" → abre o Preparador com o mapa e o cenário anexados.

---

### 3.10. Preparador Pré-Sessão

**Objetivo:** produzir, em poucos minutos, um dossiê que o mentor consiga ler em 2 minutos e usar na sessão.

**Componentes (de cima para baixo):**
1. Cabeçalho: "Preparar sessão com [nome do mentor]" + data/hora da sessão
2. **Perguntas** (5, uma por vez ou em lista única — lista única, com rolagem):
   - "Qual é o objetivo desta sessão?" (texto livre)
   - "O que mudou desde a última sessão?" (texto livre, pré-preenchido com o resumo do pós-sessão anterior quando houver)
   - "Qual decisão você precisa tomar?" (texto livre)
   - "O que você quer evitar nesta sessão?" (texto livre, opcional)
   - "Algum contexto que o mentor precisa saber?" (texto livre, opcional)
3. Botão de texto: "Preencher com base no meu Plano 90" (pré-preenche as respostas com dados do plano, editáveis)
4. CTA principal: "Gerar dossiê"
5. **Dossiê gerado:**
   - Cartão de pré-visualização: objetivo (1 frase), 3 perguntas prioritárias, contexto (foco, semana, padrões)
   - Botões: "Editar dossiê" (texto editável) · "Enviar ao mentor" (CTA principal)
   - Selo após envio: "Enviado ao mentor em [data/hora]"
6. Link de texto: "Voltar para a sala de sessão"

**Estados:**
- *Vazio:* nenhuma resposta → "Gerar dossiê" desabilitado; dica "Responda ao menos o objetivo da sessão."
- *Gerando:* "Gerando seu dossiê…" (máx. 10 s).
- *Erro na geração:* "Não geramos o dossiê. Suas respostas estão salvas." + botão "Tentar de novo".
- *Enviado:* selo de enviado + botão "Ver dossiê enviado".

**Ao tocar:**
- "Gerar dossiê" → gera a pré-visualização do dossiê.
- "Enviar ao mentor" → envia; o dossiê passa a aparecer na Sala de sessão (3.7.1) como enviado.
- "Editar dossiê" → abre o texto do dossiê para edição livre antes do envio.

---

### 3.11. Pós-Sessão

**Objetivo:** converter a sessão em um plano de ação com etapas e compromissos — nada do que foi decidido se perde.

**Componentes (de cima para baixo):**
1. Cabeçalho: "Pós-sessão com [nome do mentor]" + data
2. **Resumo:** texto gerado a partir das notas da sessão + avaliação (editável), com selo "Revise antes de salvar"
3. **Plano de ação em etapas:** lista de etapas numeradas, cada uma com: ação (1 frase), prazo sugerido, responsável ("Você" / "Mentor"); cada etapa tem checkbox e botão "Editar"
4. Botão de texto: "+ Adicionar etapa"
5. **Compromissos:** lista separada, cada item com texto + data-limite + lembrete (liga/desliga); compromisso vencido sem conclusão mostra "Atrasado" (com texto, não só cor)
6. CTA principal: "Salvar plano de ação"
7. Após salvar: botões "Ver no Plano 90" (as etapas viram ações da semana) e "Voltar ao Início"

**Estados:**
- *Vazio (sem notas da sessão):* resumo mostra "Sem notas registradas nesta sessão. Escreva um resumo manual." + campo de texto.
- *Vazio (sem etapas):* "Nenhuma etapa ainda." + botão "Adicionar etapa".
- *Salvo:* confirmação "Plano salvo. As etapas entraram na sua semana." + selo "Salvo em [data/hora]".
- *Erro:* "Não salvamos o plano." + botão "Tentar de novo" (o conteúdo fica no aparelho).

**Ao tocar:**
- "Salvar plano de ação" → salva; as etapas entram como ações da semana corrente no Plano 90.
- Checkbox de etapa/compromisso → marca como concluída e atualiza o progresso da semana.
- "Ver no Plano 90" → Evolução → Plano 90, com as novas ações destacadas.

---

### 3.12. Simulador de conversas difíceis

**Objetivo:** treinar, sem risco real, conversas que o usuário vem adiando (pedir aumento, pedir demissão, dizer não, negociar prazo).

#### 3.12.1. Escolha de cenário

**Componentes (de cima para baixo):**
1. Título: "O que você quer treinar?"
2. Lista de cenários (cartão por cenário): nome, contexto (1 linha), dificuldade (Iniciante / Intermediário / Difícil), duração estimada
   - Cenários iniciais: "Pedir aumento" · "Pedir demissão" · "Dizer não a mais trabalho" · "Negociar prazo" · "Pedir feedback" · "Falar sobre insatisfação"
3. Botão de texto: "Criar meu próprio cenário" (abre campo de texto livre: com quem, sobre o quê, o que está em jogo)
4. CTA por cartão: "Começar simulação"

**Estados:**
- *Vazio (cenário personalizado sem texto):* botão "Começar simulação" desabilitado até preencher os 3 campos.
- *Carregando:* esqueleto da lista.

**Ao tocar:**
- "Começar simulação" → abre a simulação (3.12.2).

#### 3.12.2. Simulação

**Componentes (de cima para baixo):**
1. Cabeçalho: nome do cenário + botão "Encerrar" (pede confirmação; o progresso é salvo)
2. Contexto fixo no topo: "Você está falando com [papel, ex.: seu gestor]. Ele acabou de dizer: '[fala inicial]'."
3. Área de conversa (estilo chat): falas do interlocutor simulado + campo de resposta do usuário (texto livre) + botão "Enviar"
4. Sugestões de resposta (3 chips, opcionais, abaixo do campo): "Ser direto" · "Pedir tempo" · "Reconhecer o outro lado" — tocar preenche o campo (editável antes de enviar)
5. Contador de trocas: "Troca 3 de 8" (a simulação tem 8 trocas; encerra antes se o usuário tocar "Encerrar")
6. Ao fim das 8 trocas: tela de encerramento "Simulação concluída" + botão "Ver meu feedback"

**Estados:**
- *Carregando (resposta do simulador):* indicador "O interlocutor está respondendo…" (máx. 10 s).
- *Erro:* "A simulação parou. Suas mensagens estão salvas." + botões "Tentar de novo" e "Ver feedback parcial".
- *Encerrada pelo usuário:* resumo parcial + botão "Ver feedback".

**Ao tocar:**
- "Enviar" → envia a resposta e aguarda a réplica simulada.
- Chip de sugestão → preenche o campo de texto (não envia sozinho).
- "Ver meu feedback" → 3.12.3.

#### 3.12.3. Feedback

**Componentes (de cima para baixo):**
1. Título: "Seu feedback"
2. Nota geral (texto, não número isolado): "Você foi direto e manteve o tom respeitoso. Faltou fechar com um pedido claro."
3. Três blocos: "O que funcionou" (2–3 itens) · "O que pode melhorar" (2–3 itens) · "Frase para levar" (1 frase pronta, copiável, com botão "Copiar")
4. Botão de texto: "Ver a conversa completa" (abre o histórico da simulação)
5. CTA principal: "Treinar de novo"
6. Link de texto: "Escolher outro cenário"

**Estados:**
- *Feedback parcial (simulação encerrada antes do fim):* aviso no topo "Simulação incompleta — o feedback cobre apenas as trocas feitas."
- *Erro:* "Não geramos o feedback." + botão "Tentar de novo".

**Ao tocar:**
- "Copiar" → copia a frase; confirmação "Copiado."
- "Treinar de novo" → reinicia o mesmo cenário.
- "Escolher outro cenário" → volta para 3.12.1.

---

### 3.13. Evolução

**Objetivo:** mostrar que o trabalho está acumulando — diário, padrões e metas num só lugar.

**Componentes (de cima para baixo):**
1. Cabeçalho: "Evolução" + período ("Últimos 30 dias")
2. **Resumo visual (texto + números):** check-ins registrados (nº), ações concluídas (nº), sessões feitas (nº), nota média de clareza (x/5) — sem gráfico que dependa só de cor
3. **Diário de clareza:**
   - CTA principal da seção: "Escrever no diário"
   - Últimas 3 entradas (data + 2 linhas + nota de clareza) + link "Ver todo o diário →"
4. **Padrões detectados:** cartões de padrão ("Nas últimas 3 semanas, seus check-ins de segunda-feira são os mais baixos."), cada um com "Ver entradas relacionadas" e botão "Descartar padrão"
5. **Metas semanais:** meta da semana atual + progresso + histórico das últimas 4 semanas (cumprida / parcial / não cumprida — com texto, não só cor)
6. **Plano 90 — visão completa:** link para a tela do Plano 90 (3.3)

**Estados:**
- *Vazio (sem entradas no diário):* "Seu diário está vazio. A primeira entrada leva 1 minuto." + botão "Escrever no diário".
- *Vazio (sem padrões):* "Ainda não detectamos padrões. Com 7 check-ins, os primeiros aparecem aqui."
- *Carregando:* esqueleto das seções.
- *Erro:* "Não carregamos sua evolução." + botão "Tentar de novo".

**Ao tocar:**
- "Escrever no diário" → abre a tela de nova entrada (3.13.1).
- "Ver entradas relacionadas" → lista filtrada do diário.
- "Descartar padrão" → remove o padrão (com opção de desfazer por 5 s).

#### 3.13.1. Nova entrada do diário de clareza

**Componentes (de cima para baixo):**
1. Título: "Diário de clareza" + data de hoje
2. Nota de clareza: escala 1–5 ("1 — Totalmente perdido" a "5 — Totalmente claro"), com rótulo em texto em cada ponto
3. Pergunta-guia: "O que ficou mais claro hoje?" (texto livre, mínimo 1 caractere)
4. Campo opcional: "O que ainda está confuso?" (texto livre)
5. CTA principal: "Salvar entrada"
6. Link de texto: "Cancelar"

**Estados:**
- *Vazio:* sem nota e sem texto → CTA desabilitado.
- *Salvo:* confirmação "Entrada salva." + retorno ao Evolução com a nova entrada no topo.
- *Erro:* "Não salvamos a entrada." + botão "Tentar de novo" (o texto fica no campo).

**Ao tocar:**
- "Salvar entrada" → salva e volta para Evolução.
- "Cancelar" → descarta (pede confirmação se houver texto digitado).

---

### 3.14. Grupos de apoio

**Objetivo:** dar ao usuário um lugar de conversa com pessoas na mesma fase — sem virar rede social.

#### 3.14.1. Lista de grupos por fase de vida

**Componentes (de cima para baixo):**
1. Título: "Grupos de apoio"
2. Filtros (chips): "Todos" · "Em transição" · "Primeiro emprego" · "Recolocação" · "Mudança de área" · "Liderança"
3. Lista de cartões de grupo: nome, fase de vida, nº de membros, nº de mensagens hoje, selo "Moderado" + descrição em 1 linha
4. Aviso no topo da lista: "Grupos são moderados. Leia as regras antes de entrar."

**Estados:**
- *Vazio (filtro sem resultado):* "Nenhum grupo nesta fase." + botão "Limpar filtros".
- *Carregando:* esqueleto de 3 cartões.
- *Erro:* "Não carregamos os grupos." + botão "Tentar de novo".

**Ao tocar:**
- Cartão → regras do grupo (3.14.2).

#### 3.14.2. Regras do grupo

**Componentes (de cima para baixo):**
1. Nome do grupo + descrição completa
2. Regras numeradas (5, fixas): (1) respeito acima de tudo; (2) sem autopromoção ou venda; (3) sem conselho médico ou jurídico; (4) o que é dito no grupo fica no grupo; (5) a moderação pode remover mensagens e membros.
3. Checkbox: "Li e concordo com as regras"
4. CTA principal: "Entrar no grupo" (desabilitado até marcar o checkbox)
5. Link de texto: "Voltar à lista"

**Ao tocar:**
- "Entrar no grupo" → entra e abre a conversa do grupo (3.14.3).

#### 3.14.3. Conversa do grupo

**Componentes (de cima para baixo):**
1. Cabeçalho: nome do grupo + nº de membros online + botões: "Regras" e "Sair do grupo"
2. Mensagens (estilo chat): autor (primeiro nome + inicial do sobrenome), hora, texto; mensagens do moderador com selo "Moderador"
3. Aviso fixo acima do campo de escrita: "Lembre-se das regras. Seja respeitoso."
4. Campo de escrita + botão "Enviar"
5. Ações por mensagem (toque longo): "Responder" · "Denunciar" · "Copiar"

**Estados:**
- *Vazio (grupo novo):* "Ninguém escreveu ainda. Seja o primeiro a dizer oi — ou só leia por enquanto."
- *Mensagem denunciada:* "Denúncia enviada à moderação. Obrigado." (a mensagem some da sua vista até a moderação decidir)
- *Erro de envio:* "Mensagem não enviada." + botão "Tentar de novo" (o texto fica no campo).
- *Removido pela moderação:* "Você foi removido deste grupo. Veja as regras ou fale com o suporte." + botão "Ver grupos".

**Ao tocar:**
- "Enviar" → publica a mensagem.
- "Sair do grupo" → confirmação "Sair do grupo? Você pode voltar quando quiser." → volta à lista.
- "Denunciar" → envia à moderação com motivo (lista curta: "Ofensa" / "Spam ou venda" / "Conteúdo inadequado" / "Outro").

---

### 3.15. Perfil / Assinatura

**Objetivo:** concentrar tudo que é conta, plano e dinheiro — longe do fluxo de uso diário.

**Componentes (de cima para baixo):**
1. Cabeçalho: foto, nome, e-mail + botão "Editar perfil"
2. **Plano atual:** nome do plano, preço, data de renovação, selo do plano; CTA: "Ver planos e trocar" (abre a tela de planos)
3. **Sessões:** créditos/sessões incluídas no plano (quando houver), próximas sessões, histórico de sessões (com link "Ver todas")
4. **Pagamento:** método atual (ex.: "Cartão •••• 1234") + botões "Trocar método" e "Ver faturas"
5. **Notificações:** atalhos para os ajustes (lembretes de sessão, resumo semanal, novidades) — cada um com liga/desliga
6. **Conta:** "Alterar senha" · "Exportar meus dados (LGPD)" · "Excluir conta"
7. **Assinatura:** botão de destaque negativo: "Cancelar assinatura" (abre o fluxo de cancelamento, 4.8)
8. Versão do app + link "Fale com o suporte"

**Estados:**
- *Sem método de pagamento:* "Nenhum método cadastrado." + botão "Adicionar método".
- *Sem sessões:* "Nenhuma sessão ainda." + botão "Ver mentores".
- *Carregando:* esqueleto das seções.
- *Erro:* "Não carregamos seus dados." + botão "Tentar de novo".

**Ao tocar:**
- "Ver planos e trocar" → tela de planos (comparativo Essencial / Pro / Imersão + upgrade/downgrade).
- "Cancelar assinatura" → fluxo de cancelamento (4.8).
- "Exportar meus dados (LGPD)" → gera o arquivo e avisa por e-mail quando estiver pronto.
- "Excluir conta" → confirmação em 2 passos (senha + confirmação final); exclusão irreversível, com aviso explícito.

---

## 4. Fluxos passo a passo

**Convenção:** cada passo é uma tela. "Desvio" é um caminho alternativo; "Erro" é o que acontece quando algo falha. Todos os fluxos terminam com uma confirmação visível — nunca com uma tela em branco.

### 4.1. Onboarding + diagnóstico

1. Usuário abre o app pela primeira vez → tela de abertura (splash, até 2 s).
2. Boas-vindas (3.1.1) → toca "Começar meu diagnóstico".
3. Diagnóstico inicial (3.1.2): responde as perguntas 1 a 8, uma por tela.
   - *Desvio:* toca "Pular esta pergunta" (perguntas 5–8) → avança sem salvar.
   - *Desvio:* toca "Voltar" → pergunta anterior com a resposta preservada.
   - *Erro:* falha ao salvar → mensagem inline, resposta preservada, "Continuar" tenta de novo.
4. Consentimento LGPD (3.1.3): marca o checkbox obrigatório, opcionalmente o de comunicações → toca "Concordo e ver meu resultado".
   - *Desvio:* toca "Política de Privacidade" ou "Termos de Uso" → visualizador interno → volta com as escolhas preservadas.
   - *Erro:* falha ao registrar → "Tentar de novo".
5. Tela de transição: "Montando seu primeiro foco…" (até 5 s) → resultado do diagnóstico: foco sugerido + 1 frase de resumo.
6. Toca "Começar meu Plano 90" → Início (Hub de Clareza) com o plano criado.
   - *Desvio:* toca "Trocar meu foco" no resultado → abre a lista de profissões para escolher outro foco antes de entrar no hub.

### 4.2. Agendar sessão

1. Mentores & Especialistas → busca/filtros (3.5.1) → toca no cartão do mentor.
2. Perfil do mentor (3.5.2) → escolhe um horário na grade **ou** toca "Agendar sessão — a partir de R$ X".
3. Agendar sessão — Passo 1 Horário (3.6): confirma ou escolhe o horário → "Continuar".
   - *Erro:* horário ocupado nesse meio-tempo → aviso e retorno ao passo 1 com a grade atualizada.
4. Passo 2 Tipo: escolhe o tipo de sessão → "Continuar".
5. Passo 3 Pagamento: confere o resumo, escolhe o método, aplica cupom (opcional) → "Confirmar pagamento".
   - *Erro:* pagamento não aprovado → mensagem, agendamento não criado, horário reservado por 10 min com contador; o usuário pode trocar o método e tentar de novo.
   - *Desvio:* toca "Cancelar agendamento" → confirmação → volta ao perfil do mentor.
6. Passo 4 Confirmação: resumo + "O que acontece agora" → toca "Concluir".
7. Tela de confirmação: sessão criada + botões "Preparar minha sessão" e "Ver minhas sessões".
   - *Desvio:* toca "Preparar minha sessão" → vai direto ao Preparador Pré-Sessão (4.3) com a sessão vinculada.

### 4.3. Pré-sessão (dossiê)

1. Início → cartão "Próximos eventos" → toca na sessão agendada **ou** Sala de sessão (3.7.1) → "Preparar agora".
2. Preparador Pré-Sessão (3.10): responde as 5 perguntas (ou toca "Preencher com base no meu Plano 90" e edita).
3. Toca "Gerar dossiê" → pré-visualização do dossiê.
   - *Erro:* falha na geração → "Tentar de novo"; respostas salvas.
4. Revisa e, se quiser, toca "Editar dossiê" → edita o texto → volta à pré-visualização.
5. Toca "Enviar ao mentor" → selo "Enviado ao mentor em [data/hora]".
6. Toca "Voltar para a sala de sessão" → Sala de sessão mostra o dossiê como enviado e o checklist atualizado.
   - *Desvio:* o usuário fecha o app no meio → o progresso (respostas e dossiê gerado, mesmo não enviado) fica salvo; ao voltar, retoma de onde parou.

### 4.4. Pós-sessão (plano de ação)

1. Sala de sessão (durante) → "Encerrar sessão" → confirmação → Pós-sessão — avaliação (3.7.3).
2. Avalia o mentor (estrelas + comentário opcional) e a própria clareza (1–5) → "Enviar avaliação e ver meu plano de ação".
   - *Desvio:* toca "Pular avaliação" → vai direto ao plano de ação sem avaliar.
3. Pós-Sessão (3.11): revisa o resumo gerado (edita se quiser) → revisa as etapas do plano de ação (edita, remove, adiciona).
4. Revisa os compromissos (ajusta datas e lembretes) → toca "Salvar plano de ação".
   - *Erro:* falha ao salvar → "Tentar de novo"; conteúdo preservado no aparelho.
5. Confirmação: "Plano salvo. As etapas entraram na sua semana." → toca "Ver no Plano 90".
6. Plano 90 (3.3): as novas ações aparecem destacadas na semana corrente.

### 4.5. Simulador de conversas difíceis

1. Copiloto → cartão "Simulador de conversas difíceis".
2. Escolha de cenário (3.12.1): toca num cenário **ou** cria o próprio (preenche com quem, sobre o quê, o que está em jogo) → "Começar simulação".
3. Simulação (3.12.2): lê a fala inicial → escreve a resposta (ou usa um chip de sugestão e edita) → "Enviar" → aguarda a réplica → repete até 8 trocas.
   - *Desvio:* toca "Encerrar" → confirmação → vai ao feedback parcial.
   - *Erro:* falha na resposta do simulador → "Tentar de novo" ou "Ver feedback parcial".
4. Tela de encerramento: "Simulação concluída" → "Ver meu feedback".
5. Feedback (3.12.3): lê o que funcionou, o que pode melhorar e a "frase para levar" (copia se quiser).
6. Toca "Treinar de novo" (repete o cenário) **ou** "Escolher outro cenário" (volta ao passo 2).

### 4.6. Diário de clareza

1. Evolução → seção Diário de clareza → "Escrever no diário".
   - *Atalho:* Início → cartão Diagnóstico contínuo → após o check-in, link "Escrever no diário".
2. Nova entrada (3.13.1): escolhe a nota de clareza (1–5) → responde "O que ficou mais claro hoje?" → opcionalmente "O que ainda está confuso?".
3. Toca "Salvar entrada" → confirmação "Entrada salva." → volta ao Evolução com a entrada no topo.
   - *Desvio:* toca "Cancelar" com texto digitado → confirmação "Descartar esta entrada?" → descarta ou continua escrevendo.
   - *Erro:* falha ao salvar → "Tentar de novo"; texto preservado.
4. Com 7 check-ins/entradas, a seção Padrões detectados passa a mostrar o primeiro padrão (ver 3.13).

### 4.7. Entrar num grupo de apoio

1. Copiloto → cartão "Grupos de apoio".
2. Lista de grupos (3.14.1): aplica filtro por fase de vida (opcional) → toca no cartão do grupo.
3. Regras do grupo (3.14.2): lê as 5 regras → marca "Li e concordo com as regras" → "Entrar no grupo".
   - *Desvio:* não marca o checkbox → CTA desabilitado; toca "Voltar à lista" para sair.
4. Conversa do grupo (3.14.3): lê as mensagens; para participar, escreve e toca "Enviar".
   - *Desvio:* toca "Sair do grupo" → confirmação → volta à lista.
   - *Erro:* falha no envio → "Tentar de novo"; texto preservado.
   - *Moderação:* mensagem denunciada some da vista do usuário até decisão; remoção do grupo mostra aviso com caminho para o suporte.

### 4.8. Upgrade de plano

1. Perfil / Assinatura → "Ver planos e trocar" **ou** paywall (ao tocar numa função bloqueada).
2. Tela de planos: comparativo Essencial R$ 29,90/mês · Pro R$ 59,90/mês · Imersão R$ 119,90/mês — cada coluna com o que inclui e o que não inclui; o plano atual marcado com "Seu plano atual".
3. Toca no plano desejado → resumo da troca (novo valor, quando passa a valer, cobrança proporcional quando aplicável) → "Confirmar troca".
   - *Desvio (downgrade):* aviso "Você perderá acesso a [funções] ao fim do ciclo atual." → confirmação em 2 passos.
4. Pagamento (se houver cobrança imediata): método salvo ou novo → "Confirmar pagamento".
   - *Erro:* pagamento não aprovado → mensagem, plano não alterado, botão "Tentar de novo".
5. Confirmação: "Seu plano agora é [plano]." + botão "Explorar o que mudou" (abre a função recém-liberada, quando houver).
6. **Cancelamento (fluxo separado):** Perfil / Assinatura → "Cancelar assinatura" → tela com o que será perdido + oferta de pausa (quando disponível) → motivo do cancelamento (lista curta, opcional) → confirmação em 2 passos ("Cancelar mesmo assim") → confirmação "Assinatura cancelada. Você mantém o acesso até [data]."

### 4.9. Remarcar / cancelar sessão

**Remarcar:**
1. Mentores → "Minhas sessões" → toca na sessão agendada → "Remarcar".
2. Grade de horários do mesmo mentor (próximos 14 dias) → escolhe novo horário → resumo da mudança → "Confirmar remarcação".
3. Confirmação: "Sessão remarcada para [data/hora]." + lembrete atualizado.
   - *Erro:* novo horário ocupado nesse meio-tempo → aviso e grade atualizada.
   - *Desvio:* sem horário com o mesmo mentor → opção "Ver outros mentores" (abre a busca com o mesmo tipo de sessão).

**Cancelar:**
1. Mentores → "Minhas sessões" → toca na sessão → "Cancelar sessão".
2. Tela de cancelamento: motivo (lista curta, opcional) + aviso da política (abaixo) → "Confirmar cancelamento".
3. Confirmação: "Sessão cancelada." + botão "Agendar outra sessão".

**Política de falta (texto exibido na tela de cancelamento e no agendamento):**
- Cancelamento até 24h antes: reembolso integral ou crédito integral, à escolha do usuário.
- Cancelamento entre 24h e 2h antes: crédito de 50% do valor para uma próxima sessão.
- Cancelamento com menos de 2h ou falta sem aviso: sem reembolso e sem crédito.
- Atraso do usuário acima de 15 min: a sessão é considerada falta (mesma regra acima).
- Falta ou atraso do mentor: reembolso integral + crédito de uma sessão de mesmo valor.
- A política aparece por escrito antes da confirmação do pagamento e do cancelamento — nunca só nos termos.

---

## 5. Regras de navegação e estados globais

### 5.1. Navegação inferior (sempre visível, exceto em fluxos de pagamento e na sala de vídeo)

| Aba | Ícone + rótulo | Destino ao tocar |
|---|---|---|
| Início | casa · "Início" | Hub de Clareza |
| Profissões | lupa/gráfico · "Profissões" | Raio-X de Mercado |
| Mentores | pessoas · "Mentores" | Busca de mentores |
| Copiloto | estrela/robô · "Copiloto" | Home das ferramentas de IA |
| Evolução | gráfico ascendente · "Evolução" | Diário, padrões, metas, Plano 90 |

- Tocar na aba já ativa rola a tela para o topo (não recarrega).
- O botão "voltar" do sistema volta uma tela dentro da aba; na raiz da aba, volta para o Início; no Início, pede confirmação para sair do app.
- Links profundos (notificação, e-mail) abrem a tela de destino dentro da aba correspondente, com a navegação inferior preservada.

### 5.2. Paywall — o que cada plano vê

Matriz de acesso (✓ incluído · 🔒 bloqueado com paywall · — não se aplica):

| Função | Essencial R$ 29,90 | Pro R$ 59,90 | Imersão R$ 119,90 |
|---|---|---|---|
| Diagnóstico inicial e contínuo | ✓ | ✓ | ✓ |
| Plano 90 (foco, sprints, revisão) | ✓ | ✓ | ✓ |
| Diário de clareza | ✓ | ✓ | ✓ |
| Trilhas de recomeço | ✓ (básicas) | ✓ | ✓ |
| Raio-X de profissões (lista e ficha) | ✓ | ✓ | ✓ |
| Comparar profissões | 🔒 | ✓ | ✓ |
| Mapeador de Travamento | 🔒 | ✓ | ✓ |
| Preparador Pré-Sessão | 🔒 | ✓ | ✓ |
| Pós-Sessão (plano de ação) | 🔒 | ✓ | ✓ |
| Simulador de conversas difíceis | 🔒 | ✓ (limitado) | ✓ |
| Grupos de apoio | ✓ (1 grupo) | ✓ | ✓ |
| Sessões com mentor | avulsas R$ 250–1.500 | avulsas R$ 250–1.500 | incluídas conforme o plano* |
| Agendamento prioritário | — | — | ✓ |

\* O que "incluídas conforme o plano" cobre (quantidade e tipo de sessão) é definido na tela de planos e no checkout — este documento não inventa o número aqui.

**Comportamento do paywall:**
- Função bloqueada aparece com selo do plano mínimo ("Pro" ou "Imersão") e cadeado — nunca some da tela (o usuário precisa saber que ela existe).
- Ao tocar numa função bloqueada, abre o paywall: o que a função faz, o que o plano atual não cobre, o preço do plano que libera, botões "Ver planos" (CTA principal) e "Agora não" (fecha sem pressão).
- O paywall nunca aparece no meio de um exercício ou de uma ferramenta em uso — só na entrada da função bloqueada.
- Após o upgrade, o usuário volta direto para a função que tentou abrir (não para o Início).
- Sessões avulsas (R$ 250–1.500) podem ser compradas em qualquer plano; o preço exato é o do mentor e do tipo de sessão, mostrado antes do pagamento.

### 5.3. Notificações e lembretes

| Notificação | Quando dispara | Ação ao tocar |
|---|---|---|
| Lembrete de sessão | 24h antes e 1h antes | Abre a Sala de sessão (pré-sessão) |
| Dossiê pendente | 12h antes da sessão, se o dossiê não foi enviado | Abre o Preparador Pré-Sessão |
| Check-in diário | Horário escolhido pelo usuário (padrão: 20h) | Abre o Início no cartão de diagnóstico |
| Revisão da semana | Sexta-feira, 18h | Abre o Plano 90 na revisão |
| Compromisso vencendo | No dia do prazo, 9h | Abre o Pós-Sessão / compromissos |
| Resposta no grupo | Quando alguém responde sua mensagem (opt-in) | Abre a conversa do grupo |
| Novo horário do mentor | Quando abre horário de mentor favoritado | Abre o perfil do mentor |
| Resumo semanal | Domingo, 19h | Abre Evolução |

**Regras:**
- Todas as notificações podem ser ligadas/desligadas individualmente em Perfil → Notificações.
- Nenhuma notificação de marketing (oferta, upgrade) é enviada sem o opt-in explícito do checkbox de comunicações do onboarding.
- Lembretes de sessão e de compromisso vencendo não podem ser desligados enquanto houver sessão agendada ou compromisso ativo — o usuário desliga o compromisso, não o lembrete.
- Notificações usam texto, nunca só emoji ou só cor, para transmitir urgência.

### 5.4. Estados globais

- **Offline:** banner fixo "Você está offline. Mostrando seus dados salvos." — leitura e escrita local funcionam (diário, notas, check-in); envio de dossiê, pagamento e agendamento ficam indisponíveis com aviso explícito; tudo sincroniza ao voltar a conexão, com confirmação "Seus dados foram sincronizados."
- **Sessão expirada:** ao abrir o app com login expirado, tela de login simples (e-mail + senha + "Esqueci minha senha"); nenhum dado local é apagado.
- **Manutenção:** tela "O Rumeia está em manutenção. Voltamos em breve." com horário previsto quando houver; nada é perdido.
- **Conta excluída:** após a exclusão (Perfil → Excluir conta), o app volta ao onboarding de boas-vindas.

---

## 6. Acessibilidade e mobile-first

### 6.1. Mobile-first

- Desenhado primeiro para celular (largura de referência 360–430 px); tablet e desktop reaproveitam o mesmo layout com largura máxima de conteúdo (sem esticar texto em tela larga).
- Navegação inferior com 5 abas — todas alcançáveis com o polegar; o CTA principal de cada tela fica no rodapé, acima da navegação, nunca no topo.
- Rolagem vertical como padrão; rolagem horizontal só em carrosséis de cartões (trilhas, filtros), sempre com indicação de que há mais conteúdo.
- Nenhuma ação essencial exige gesto complexo (arrastar, pinça, toque longo) — toque longo é atalho, nunca o único caminho.
- O app funciona com uma mão: controles de vídeo e de sessão ficam na metade inferior da tela.

### 6.2. Texto e leitura

- Fonte mínima de corpo: 16 sp; rótulos secundários: 14 sp; nada abaixo de 12 sp.
- Altura de linha mínima 1,4× o tamanho da fonte; parágrafos com no máximo 3 linhas por bloco em telas de leitura.
- Textos respeitam a configuração de tamanho de fonte do sistema (não travam o tamanho).
- Contraste mínimo 4,5:1 para texto normal e 3:1 para texto grande e ícones informativos (WCAG AA).
- Linguagem simples: frases curtas, sem jargão; termos técnicos (ex.: "sprint") sempre acompanhados de explicação na primeira aparição.

### 6.3. Cor, ícones e estados

- Nenhuma informação é transmitida só por cor: status sempre têm texto ou ícone junto ("Concluída ✓", "Atrasado", "Bloqueado — Pro").
- Botões têm rótulo de texto — nunca só ícone — quando a ação é principal ou destrutiva.
- Área de toque mínima: 48 × 48 dp; botões principais com altura mínima de 52 dp.
- Foco visível para navegação por teclado/leitores de tela; ordem de leitura segue a ordem visual (de cima para baixo).

### 6.4. Leitores de tela e entrada

- Todos os componentes interativos têm rótulo acessível (ex.: o botão de favoritar lê "Salvar profissão nos favoritos", não "estrela").
- Imagens informativas têm descrição; imagens decorativas são ignoradas pelo leitor de tela.
- Campos de formulário têm rótulo visível (não só placeholder) e mensagem de erro ligada ao campo.
- A sala de vídeo oferece legendas automáticas quando disponíveis e transcrição das notas por texto.
- O app não depende de som: nenhum alerta é só sonoro; vibração é opcional e complementar.

### 6.5. Cognição e atenção

- Uma decisão por tela (princípio 2); formulários longos são divididos em passos com progresso visível.
- Textos de erro dizem o que aconteceu e o que fazer ("Não salvamos sua resposta. Toque em Continuar para tentar de novo.") — nunca códigos.
- Tempo é generoso: nada expira em menos de 10 min sem aviso; o contador de reserva de horário no pagamento (10 min) é visível.
- Modo de "pouca energia": o check-in diário e o diário aceitam 1 toque / 1 frase — o usuário não precisa escrever um texto para registrar o dia.

---

## 7. Itens fora do escopo deste documento

- Identidade visual (cores, tipografia, logotipo) — documento próprio de design.
- Textos finais de marketing e das telas — revisão de conteúdo posterior.
- Regras de negócio detalhadas (valores exatos de cada tipo de sessão, quantidade de sessões incluídas na Imersão, comissões) — definidas no documento comercial.
- Integrações (pagamento, vídeo, notificações push) — documento técnico.

---

*Documento de trabalho do app Rumeia — repositório: https://github.com/davidcavalcante15-ux/rumeia*
