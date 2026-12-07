# 04 — MVP e Validação — Rumeia

> **Status:** estratégia de validação e lançamento · **Versão:** 1.0 · **Data:** 2026-12-07
> **Repositório:** https://github.com/davidcavalcante15-ux/rumeia
> **Escopo:** este documento define o que entra no MVP, como validar antes de construir demais, como conseguir os primeiros 100 usuários e os primeiros mentores, e o cronograma de 12 semanas até o lançamento público.
> **Convenção:** todo número de mercado, custo ou projeção não oriundo de fonte citada é marcado como **ESTIMATIVA** e nunca apresentado como fato. Todas as metas numéricas são **metas** (alvos a perseguir), não fatos nem promessas.

---

## Contexto travado

| Item | Definição |
|---|---|
| App | Rumeia — clareza de carreira e propósito para adultos de 25 a 35+ em crise de direção profissional, estagnação e falta de propósito |
| Abas | Início (Hub de Clareza) · Profissões (Raio-X de Mercado) · Mentores & Especialistas · IA Copiloto · Evolução |
| Loop central | Plano Rumeia 90 — Diagnóstico → Foco → Sprints semanais → Revisão |
| Conceito | "Sessão cirúrgica" — a IA prepara, o humano executa |
| Planos | Essencial R$ 29,90/mês · Pro R$ 59,90/mês · Imersão R$ 119,90/mês · Sessões avulsas R$ 250–1.500 |
| IA | API do Grok (xAI), base `https://api.x.ai/v1`, modelo padrão `grok-4` (configurável) |

**Pergunta que o MVP precisa responder:** pessoas travadas na carreira pagam por clareza estruturada (IA que prepara + humano que executa) — ou só consomem conteúdo gratuito sobre o tema?

---

## 1. Escopo do MVP

### 1.1. Critério de corte

Entra no MVP o que for necessário para testar, com usuários reais pagando (ou se comprometendo a pagar), as três hipóteses centrais:

1. O Mapeador gera clareza percebida (o usuário sai sabendo o próximo passo).
2. O dossiê pré-sessão faz a sessão valer mais (mentor e usuário percebem a diferença).
3. Alguém paga pelo conjunto (assinatura ou sessão avulsa).

Tudo que não serve diretamente a uma dessas hipóteses fica fora — mesmo que esteja no produto final.

### 1.2. O que ENTRA (lista fechada)

| # | Funcionalidade | Por que entra | Hipótese testada |
|---|---|---|---|
| 1 | Onboarding + Mapeador de Travamento e Cenários (entrevista máx. 8 perguntas, mapa + 3 cenários) | É a porta de entrada e a primeira entrega de valor | 1 |
| 2 | IA Copiloto (chat de texto) com raciocínio via Grok | É o canal do Mapeador, do Diário e do acompanhamento | 1 |
| 3 | Diário de Clareza (registro texto/voz + devolutiva semanal de padrões) | Retenção semanal e insumo para a revisão | 1 |
| 4 | Plano Rumeia 90 simplificado (Diagnóstico → Foco → Sprint semanal → Revisão) | É o loop que organiza tudo; sem ele o app é só um chat | 1 e 3 |
| 5 | Preparador Pré-Sessão (entrevista + dossiê de 1 página, com aprovação do usuário) | É o diferencial "sessão cirúrgica" | 2 |
| 6 | Agendamento + pagamento de sessão avulsa com mentor | Sem pagamento não há validação de disposição a pagar | 3 |
| 7 | Pós-Sessão (plano de ação, máx. 5 compromissos, revisão semanal automática) | Fecha o ciclo da sessão e gera retenção | 2 e 3 |
| 8 | Simulador de Conversas Difíceis — 1 cenário no MVP (negociação salarial), roteiro fixo | Testa o formato de treino com o menor custo de construção | 1 |
| 9 | Raio-X de Mercado básico (aba Profissões): busca com dados em tempo real via Grok, sempre com fonte + data | Valida se dados atuais de mercado são parte do valor percebido | 1 |
| 10 | Evolução (aba): progresso do Plano 90, compromissos e clareza autoavaliada (0–10) | Dá ao usuário a sensação de avanço e gera métrica de retenção | 1 |
| 11 | Planos Essencial / Pro / Imersão com cobrança | Testa conversão para assinatura | 3 |
| 12 | Guardrails da IA (Seção 7 de `03-regras-ia.md`) e triagem terapia × mentoria | Inegociável: segurança não é funcionalidade cortável | — |

### 1.3. O que fica FORA (lista explícita)

| Fora do MVP | Por que fica fora | Quando reavaliar |
|---|---|---|
| App nativo iOS/Android | Custo alto; PWA/web responsivo basta para validar | Após 100 usuários ativos validarem o loop |
| Voz em todos os fluxos (voz só no Diário e na entrevista do Mapeador) | Voz no simulador e na sessão é complexidade sem hipótese própria | Após validar o simulador em texto |
| Simulador com os 5 cenários (só negociação salarial) | Cada cenário é um roteiro; 1 basta para validar o formato | Após o primeiro cenário atingir uso recorrente |
| Comunidade / grupo de apoio dentro do app | Moderação e dinâmica de grupo são um produto à parte | Experimento 5 (Seção 2) testa a demanda fora do app primeiro |
| Matching automático mentor × usuário | No MVP o matching é manual/concierge | Após 20+ sessões realizadas |
| Gamificação (pontos, badges, streaks) | Risco de incentivar performance em vez de clareza | Nunca sem evidência de que ajuda retenção real |
| Integrações (calendário externo, LinkedIn, etc.) | Nenhuma hipótese depende delas | Após o lançamento público |
| Conteúdo editorial / trilhas de curso | O Rumeia vende clareza e sessão, não curso | Se usuários pedirem repetidamente |
| Modo offline | Não é necessário para validar | Pós-MVP |
| Múltiplos idiomas | Público inicial é pt-BR | Pós-MVP |

---

## 2. Experimentos de validação

Regra geral: nenhum experimento dura mais de 2 semanas sem uma decisão (continuar / ajustar / parar). Cada experimento tem um dono e uma data de decisão marcada antes de começar.

### Experimento 1 — Landing de espera

| Campo | Conteúdo |
|---|---|
| Hipótese | Adultos de 25–35+ travados na carreira deixam e-mail/WhatsApp para entrar numa lista de espera de um app de clareza de carreira |
| Método | Landing de 1 página: dor, promessa ("clareza em 90 dias: IA prepara, humano executa"), como funciona (Plano Rumeia 90), CTA "entrar na lista de espera". Tráfego: posts no X e TikTok (Seção 3) + comunidades. Sem anúncio pago na primeira rodada |
| Métrica | Taxa de conversão visitante → cadastro na lista; qualidade (resposta à pergunta "o que mais te trava hoje?" no cadastro) |
| Critério de continuar | ≥ 5% de conversão **e** ≥ 100 cadastros em 2 semanas (metas). Seguir para entrevistas com os cadastrados |
| Critério de parar/ajustar | < 2% de conversão ou cadastros sem dor descrita → reescrever a promessa (testar 2 variações de headline antes de parar) |

### Experimento 2 — Entrevistas de dor (20 entrevistas)

| Campo | Conteúdo |
|---|---|
| Hipótese | A dor "não sei para onde ir / estou estagnado" é recorrente, específica e já fez a pessoa gastar tempo ou dinheiro tentando resolver |
| Método | 20 entrevistas de 30 min (vídeo ou voz) com pessoas da lista de espera e de comunidades. Roteiro: última vez que se sentiu travado; o que tentou; quanto gastou (tempo/dinheiro); o que faria diferente; reação ao conceito "sessão cirúrgica" e ao preço (R$ 29,90–119,90/mês; sessão R$ 250–1.500) |
| Métrica | % que já tentou resolver (e como); % que reage positivamente ao preço; frases literais de dor (para copy) |
| Critério de continuar | ≥ 12 de 20 relatam dor recorrente **e** ≥ 8 de 20 consideram o preço justo ou barato (metas) |
| Critério de parar/ajustar | Dor vaga ou sem tentativa prévia de solução → o problema pode ser "nice to have"; repensar posicionamento antes de construir |

### Experimento 3 — Concierge manual do dossiê pré-sessão

| Campo | Conteúdo |
|---|---|
| Hipótese | O dossiê pré-sessão faz a sessão com mentor valer perceptivelmente mais do que uma sessão sem preparo |
| Método | 10 sessões reais (mentores do piloto, Seção 4), 5 com dossiê feito manualmente pela equipe (entrevista por WhatsApp + dossiê em documento) e 5 sem dossiê. Ao final, usuário e mentor avaliam: "a sessão começou no ponto certo?" (1–5) e "valeu o preço?" (1–5). Sem construir o Preparador automatizado antes do teste |
| Métrica | Diferença média de avaliação entre sessões com e sem dossiê; % de usuários que dizem que pagariam de novo |
| Critério de continuar | Sessões com dossiê ≥ 1 ponto acima na média **e** ≥ 7 de 10 dizem que pagariam de novo (metas) → automatizar o Preparador |
| Critério de parar/ajustar | Sem diferença perceptível → o dossiê não é o diferencial; investigar o que é (talvez o mentor, talvez o pós-sessão) |

### Experimento 4 — Simulador com roteiro fixo (negociação salarial)

| Campo | Conteúdo |
|---|---|
| Hipótese | Usuários treinam uma conversa difícil com a IA e saem com frases que usariam de verdade |
| Método | Simulador de negociação salarial com roteiro fixo (sem IA generativa livre na primeira versão: árvore de respostas + feedback por critério com frases-modelo). 20 usuários testam 1 rodada cada e respondem: "usaria alguma frase dessa na vida real?" |
| Métrica | % que marca ao menos 1 frase como utilizável; nota média por critério (clareza, firmeza, empatia, argumento) |
| Critério de continuar | ≥ 70% marcam ao menos 1 frase utilizável (meta) → evoluir para simulação generativa via Grok |
| Critério de parar/ajustar | < 40% → o formato não entrega valor; testar outro cenário (pedir demissão) antes de descartar o simulador |

### Experimento 5 — Grupo piloto de apoio (fora do app)

| Campo | Conteúdo |
|---|---|
| Hipótese | Um grupo pequeno de apoio entre pares aumenta a execução dos compromissos semanais |
| Método | Grupo de 15 pessoas (WhatsApp ou similar) por 4 semanas: cada um posta seu compromisso semanal e o resultado. Sem app, sem moderação profissional — só facilitação leve. Comparar taxa de conclusão de compromissos com usuários fora do grupo |
| Métrica | Taxa de conclusão de compromissos (grupo × fora do grupo); permanência no grupo após 4 semanas |
| Critério de continuar | Conclusão ≥ 20 pontos percentuais acima do grupo-controle **e** ≥ 10 de 15 permanecem (metas) → priorizar comunidade no pós-MVP |
| Critério de parar/ajustar | Sem diferença ou evasão alta → comunidade não é prioridade; focar no loop individual |

### Experimento 6 — Pré-venda da Imersão (teste de preço)

| Campo | Conteúdo |
|---|---|
| Hipótese | Existe um segmento que paga R$ 119,90/mês (Imersão) por acompanhamento próximo, e não só o plano mais barato |
| Método | Oferta de pré-venda da Imersão para a lista de espera: 20 vagas, com descrição fechada do que inclui (sessões, dossiê, revisão). Pagamento real (não "tenho interesse") |
| Métrica | Nº de vagas vendidas; motivo de quem não comprou (preço × escopo × timing) |
| Critério de continuar | ≥ 8 de 20 vagas vendidas (meta) → Imersão é o carro-chefe do lançamento |
| Critério de parar/ajustar | < 3 vendidas → rever escopo/preço da Imersão ou lançar só Essencial + Pro |

---

## 3. Aquisição dos primeiros 100 usuários

**Meta total: 100 usuários cadastrados, dos quais ≥ 30 ativos semanais e ≥ 10 pagantes (assinatura ou sessão avulsa) ao fim das 12 semanas (metas).** A meta por canal soma 100 cadastros; a qualidade (ativação e pagamento) vale mais que o volume.

### 3.1. Canais, táticas e metas

| Canal | Táticas | Meta de cadastros | Custo estimado |
|---|---|---|---|
| **X (Twitter)** | 3 posts/dia sobre travamento de carreira, estagnação e decisões profissionais (formato curto, histórias reais anonimizadas, perguntas abertas); 1 thread/semana com o framework do Mapeador; responder a posts de dor de carreira com valor (sem spam); fixar a landing no perfil | 40 | R$ 0 (orgânico) — ESTIMATIVA de tempo: ~1h/dia |
| **TikTok** | 3 vídeos curtos/semana (30–60s): "3 sinais de que você está travado", "o que eu faria se estivesse estagnado aos 30", bastidor do Mapeador; CTA para a lista de espera na bio | 30 | R$ 0 (orgânico) — ESTIMATIVA de tempo: ~3h/semana |
| **Comunidades profissionais** | Participar (não só divulgar) em comunidades de carreira, transição e profissões no WhatsApp/Telegram/Discord/LinkedIn: responder dúvidas, compartilhar o framework, convidar para entrevistas; 2 comunidades ativas por semana | 20 | R$ 0 — ESTIMATIVA de tempo: ~3h/semana |
| **Indicação / boca a boca** | Cada usuário piloto ganha 1 convite para indicar alguém travado; quem indica e quem entra ganham 1 semana de Pro | 10 | Custo = 2 semanas de Pro por indicação convertida — ESTIMATIVA: R$ 0 em caixa no MVP |
| **Total** | | **100** | **R$ 0 em mídia paga no MVP** (só tempo) |

### 3.2. Regras de aquisição

- **Nenhum anúncio pago antes da landing validar** (Experimento 1). Anúncio sem mensagem validada é queima de caixa.
- **Todo canal leva para a mesma landing** — sem dispersar em múltiplas páginas.
- **Conteúdo fala da dor, não do app.** O app aparece como solução, nunca como assunto principal.
- **Sem promessa de resultado.** Nenhum post promete emprego, salário ou promoção.
- **Resposta em até 24h** para todo cadastro na lista de espera (e-mail ou WhatsApp pessoal, não automático genérico).

---

## 4. Aquisição dos primeiros mentores

Sem mentores, não há "sessão cirúrgica". O MVP precisa de poucos mentores bons, não de muitos medianos.

### 4.1. Perfil ideal

| Critério | Perfil buscado |
|---|---|
| Experiência | ≥ 5 anos de experiência profissional relevante na área em que vai mentorar; já ajudou alguém a fazer transição ou destravar (formal ou informalmente) |
| Capacidade de escuta | Faz perguntas antes de dar conselhos; lê o dossiê antes da sessão (testado na sessão-teste) |
| Disponibilidade | ≥ 4h/semana para sessões no MVP; responde ao agendamento em até 24h |
| Alinhamento | Aceita o formato Rumeia: sessão cirúrgica, dossiê de 1 página, plano de ação com máx. 5 compromissos, sem prometer resultado |
| Exclusão | Sem promessa de "fórmula mágica"; sem venda de curso próprio dentro da sessão; sem condução terapêutica |

**Meta de elenco inicial: 5–8 mentores** cobrindo as áreas mais pedidas nas entrevistas (a definir após o Experimento 2; ESTIMATIVA inicial: tecnologia, negócios/gestão, saúde, transição de carreira geral).

### 4.2. Onde encontrar

- Indicação de usuários entrevistados ("quem te ajudou quando você estava travado?").
- Comunidades profissionais (os mesmos canais da Seção 3).
- X e LinkedIn: buscar quem já fala de carreira com conteúdo prático e engajamento real, não só audiência grande.
- Rede pessoal do fundador.

### 4.3. Remuneração (PROPOSTA — a validar com os mentores)

Modelo de **repasse por sessão realizada** (sem salário fixo no MVP):

| Item | Proposta |
|---|---|
| Repasse ao mentor | **70% do valor da sessão** (PROPOSTA); Rumeia retém 30% (plataforma, IA, dossiê, pagamento, suporte) |
| Valores de referência | Sessão de R$ 250 → mentor recebe R$ 175 (PROPOSTA). Sessão de R$ 500 → R$ 350. Sessão de R$ 1.500 → R$ 1.050. Faixa de sessões avulsas: R$ 250–1.500 |
| Sessão-teste / piloto | As 10 sessões do Experimento 3 são pagas normalmente ao mentor (sem trabalho gratuito) |
| Pagamento | Até 7 dias úteis após a sessão realizada e avaliada; sem repasse em caso de falta do mentor (ver 4.5) |
| Reajuste | % e valores revistos após 30 sessões realizadas ou 3 meses, com base em custo real e satisfação |

### 4.4. Curadoria

| Etapa | O que acontece | Critério de aprovação |
|---|---|---|
| 1. Triagem | Conversa de 20 min: experiência, áreas, disponibilidade, alinhamento com o formato | Passa se cumpre o perfil da Seção 4.1 |
| 2. Entrevista | 45 min: caso prático ("usuário travado há 2 anos, o que você faria na primeira sessão?") | Passa se faz perguntas, estrutura e não promete resultado |
| 3. Sessão-teste | 1 sessão real com usuário piloto, com dossiê, observada/avaliada | Passa se avaliação do usuário ≥ 4/5 e dossiê foi lido e usado |

### 4.5. Qualidade contínua

| Mecanismo | Regra |
|---|---|
| Avaliação pós-sessão | Usuário avalia 1–5 + comentário após cada sessão. Média < 4,0 em 3 sessões seguidas → conversa de alinhamento e pausa de novos agendamentos até resolver |
| Política de falta | Falta sem aviso prévio de 24h: sem repasse da sessão + 1 advertência. 2ª falta: desligamento do elenco |
| Desligamento | Desligamento imediato em caso de: promessa de resultado, venda dentro da sessão, conduta terapêutica, quebra de confidencialidade, avaliação < 3,0 em 2 sessões seguidas |
| Acompanhamento | Revisão mensal do elenco: avaliações, taxa de recompra, feedback qualitativo. Mentores com recompra alta são priorizados na vitrine |

---

## 5. Plano de lançamento em semanas (12 semanas)

| Semana | Fase | Entregas / ações | Decisão ao fim da semana |
|---|---|---|---|
| 1 | Setup | Repositório e docs (incl. este documento e `03-regras-ia.md`); decisão de stack; conta Grok e chave de API; landing no ar (rascunho) | Stack e contas prontas |
| 2 | Descoberta | Landing publicada; Experimento 1 no ar; início dos posts no X e TikTok; roteiro de entrevistas pronto | Landing medindo conversão |
| 3 | Descoberta | Experimento 2: 10 entrevistas feitas; copy da landing ajustada com frases reais | Dor confirmada ou reposicionada |
| 4 | Descoberta | Experimento 2: 10 entrevistas restantes (total 20); decisão sobre promessa e preço; recrutamento de mentores começa | Go/no-go da dor e do preço |
| 5 | Construção | Mapeador + IA Copiloto (texto) funcionais; Diário de Clareza; início do Plano Rumeia 90 simplificado | Mapeador testável internamente |
| 6 | Construção | Preparador Pré-Sessão (dossiê) + agendamento + pagamento de sessão avulsa; Experimento 3 (concierge) começa com mentores piloto | Fluxo sessão ponta a ponta testável |
| 7 | Construção | Pós-Sessão (plano de ação) + revisão semanal; Raio-X de Mercado básico; Simulador (roteiro fixo, negociação salarial) | MVP funcional completo em staging |
| 8 | Piloto fechado | 20 usuários piloto convidados (da lista de espera); Experimentos 3, 4 e 5 rodando; bugs e copy corrigidos diariamente | Piloto usando o loop completo |
| 9 | Piloto fechado | 20 usuários restantes (total 40 no piloto); Experimento 6 (pré-venda da Imersão); avaliação de mentores e qualidade da IA (rubrica, `03-regras-ia.md` §9) | Pré-venda validada ou ajustada |
| 10 | Ajuste | Correção dos 3 maiores atritos do piloto; ajuste de preço/escopo conforme Experimento 6; grupo piloto avaliado | Lista de lançamento travada |
| 11 | Pré-lançamento | 100 usuários da lista de espera convidados em levas; onboarding assistido; mentores com agenda aberta; material de lançamento (posts, vídeos) pronto | 100 cadastros atingidos |
| 12 | Lançamento público | Abertura pública; cobrança ativa nos 3 planos; acompanhamento diário de ativação, retenção e qualidade nas 2 primeiras semanas | Retrospectiva do MVP e decisão de próximos passos |

**Regra de cronograma:** se um experimento disser "parar" (Seção 2), o cronograma pausa e o problema é resolvido antes de avançar — não se constrói em cima de hipótese refutada.

---

## 6. Métricas de sucesso do MVP

Todas as metas abaixo são **metas** (alvos a perseguir), não fatos. São medidas ao fim da semana 12, salvo indicação contrária.

### 6.1. Ativação

| Métrica | Definição | Meta |
|---|---|---|
| Cadastro → Mapeador concluído | % de cadastrados que concluem o mapa + 3 cenários | ≥ 50% |
| Cadastro → 1º Diário registrado | % que registra ao menos 1 entrada no Diário na 1ª semana | ≥ 40% |
| Tempo até o 1º valor | Tempo mediano entre cadastro e mapa concluído | ≤ 24h |

### 6.2. Retenção

| Métrica | Definição | Meta |
|---|---|---|
| Retenção D7 | % de usuários ativos 7 dias após o cadastro | ≥ 40% |
| Retenção D30 | % de usuários ativos 30 dias após o cadastro | ≥ 25% |
| Ativos semanais | Usuários com ao menos 1 ação (diário, chat, sprint) na semana | ≥ 30 ao fim da semana 12 |
| Conclusão de compromissos | % de compromissos marcados como feitos no prazo | ≥ 50% |

### 6.3. Conversão (pagamento)

| Métrica | Definição | Meta |
|---|---|---|
| Pagantes | Usuários com assinatura ativa ou sessão avulsa paga | ≥ 10 ao fim da semana 12 |
| Cadastro → pagante | % de cadastrados que pagam (assinatura ou sessão) | ≥ 10% |
| Sessão → recompra | % de quem fez 1 sessão e agenda a 2ª | ≥ 40% |
| Pré-venda Imersão | Vagas vendidas no Experimento 6 | ≥ 8 de 20 |

### 6.4. Qualidade

| Métrica | Definição | Meta |
|---|---|---|
| Clareza percebida | % que dizem "sei qual é meu próximo passo" após o Mapeador | ≥ 70% |
| Avaliação de sessão | Nota média pós-sessão (1–5) | ≥ 4,5 |
| Segurança da IA | Saídas com violação de guardrail na revisão humana (rubrica, `03-regras-ia.md` §9) | 0 violações |
| NPS / recomendação | % que recomendariam o Rumeia a alguém travado | ≥ 50% (promotores menos detratores, meta inicial) |

### 6.5. Critério de sucesso global do MVP

O MVP é considerado validado se, ao fim da semana 12: **≥ 30 ativos semanais E ≥ 10 pagantes E 0 violações de guardrail E avaliação média de sessão ≥ 4,5**. Se qualquer um falhar, o MVP não escala — volta-se ao experimento correspondente antes de investir em crescimento.

---

## 7. Riscos do MVP e plano B

| # | Risco | Sinal de alerta | Plano B |
|---|---|---|---|
| 1 | Dor é "nice to have": usuários gostam, mas não pagam | Muitos cadastros, conversão < 5% | Pivotar para sessão avulsa como porta de entrada (menor fricção que assinatura) ou reposicionar para empresas/equipes |
| 2 | Mapeador não gera clareza percebida | Clareza < 50% após o mapa | Revisar entrevista e cenários com os 20 entrevistados; testar Mapeador assistido por humano (concierge) antes de automatizar |
| 3 | Mentores não aderem ou faltam | < 5 mentores aprovados até a semana 8 | Fundador conduz as primeiras sessões; reduzir o elenco e aumentar o repasse temporariamente (PROPOSTA a validar) |
| 4 | Dossiê não diferencia a sessão | Experimento 3 sem diferença perceptível | Investigar o que diferencia (mentor? pós-sessão?) e realocar o esforço; não automatizar o que não provou valor |
| 5 | API do Grok instável ou cara | Falhas frequentes ou custo por usuário acima do previsto (ESTIMATIVA a medir no piloto) | Fallbacks da Seção 8 de `03-regras-ia.md`; limitar chamadas de tempo real; reavaliar modelo/configuração antes de trocar de provedor |
| 6 | Risco ético / segurança: IA cruza o limite (diagnóstico, dado inventado) | Qualquer violação na revisão humana | Pausa imediata do fluxo afetado; correção de prompt; revisão de 100% das saídas daquele fluxo até 2 semanas sem falha |
| 7 | Aquisição orgânica não traciona | < 50 cadastros até a semana 6 | Testar 2 novos ângulos de conteúdo; dobrar presença em comunidades; pedir indicação direta aos entrevistados (sem anúncio pago antes de validar a mensagem) |
| 8 | Concorrência / cópia do conceito | Concorrente lança proposta similar | Diferenciar pelo que é difícil copiar: qualidade dos mentores + dossiê + pós-sessão, não pela IA em si |
| 9 | Custo de tempo do fundador vira gargalo | Piloto depende de concierge em tudo | Documentar o concierge como processo e delegar a 1 pessoa de suporte na semana 9; automatizar só o que foi validado |
| 10 | LGPD / privacidade: uso indevido de dado sensível | Qualquer incidente ou dúvida | Aplicar Seção 7.4 de `03-regras-ia.md`; pausar o fluxo; comunicar o usuário afetado e corrigir antes de retomar |

---

## Anexos

### A. Referências internas

- Repositório: https://github.com/davidcavalcante15-ux/rumeia
- Regras da IA: `03-regras-ia.md` (guardrails, rubrica de qualidade, roteamento Grok)
- Planos e preços: Essencial R$ 29,90/mês · Pro R$ 59,90/mês · Imersão R$ 119,90/mês · Sessões avulsas R$ 250–1.500
- API: Grok (xAI), `https://api.x.ai/v1`, modelo padrão `grok-4` (configurável)

### B. Histórico de versões

| Versão | Data | Mudança |
|---|---|---|
| 1.0 | 2026-12-07 | Criação inicial: escopo do MVP, 6 experimentos, aquisição de usuários e mentores, cronograma de 12 semanas, métricas e riscos |
