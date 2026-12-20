# 🤖 DIO Agent

> Seu mentor com Inteligência Artificial para aprender mais e melhor na [DIO](https://dio.me).

O **DIO Agent** é um agente de IA que acompanha você na sua jornada de estudos. Ele conhece as experiências da DIO (Bootcamps, Formações, Cursos, Desafios e muito mais) e ajuda você a estudar, praticar e planejar a sua carreira.

Você não precisa saber programar nem instalar nada complicado. Em **3 passos**, o seu mentor está pronto para usar.

---

## 🛡️ Especialização: mentor de cibersegurança

Este fork especializa o DIO Agent em **análise de vulnerabilidades**. Em vez de responder direto, o agente **pergunta o contexto**, avalia **impacto, probabilidade e severidade** e orienta a correção, como faria um profissional de segurança. Nenhum modelo é treinado: o agente aprende só pelo que está escrito nos arquivos.

**Por quê:** segurança depende de contexto. A mesma falha pode ser crítica num servidor exposto e irrelevante num laboratório isolado. Um agente que pergunta antes de agir ensina o raciocínio, não só o resultado.

### O que foi criado ou alterado

| Arquivo | O que mudou |
|---------|-------------|
| [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) | **Novo.** Roteiro da análise: contexto, falha, exploração (conceito), risco, correção, validação |
| [`skills/vulnerability-analysis/README.md`](skills/vulnerability-analysis/README.md) | **Novo.** Explica a skill para pessoas |
| [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md) | **Novo.** Vulnerabilidade, ameaça, risco, tríade CIA e boas práticas |
| [`agent/persona.md`](agent/persona.md) | **Alterado.** Seção "Modo cibersegurança" |
| [`AGENTS.md`](AGENTS.md) | **Alterado.** Nova linha na tabela de skills e novo arquivo de conhecimento |
| [`examples/app.py`](examples/app.py) e [`examples/app_corrigido.py`](examples/app_corrigido.py) | **Novos.** Login vulnerável a SQL Injection e a versão corrigida, para testar o agente |

### Melhoria escolhida

A análise **sempre sai no mesmo formato** (vulnerabilidade, MITRE ATT&CK, impacto, probabilidade, severidade, correção, validação), o que permite comparar casos diferentes.

### Como rodar

1. Instale um harness (o Hermes, por exemplo) pela documentação da tabela abaixo.
2. Clone este repositório: `git clone https://github.com/Rafa-Oliv/dio-agent.git`
3. Abra um terminal **dentro da pasta `dio-agent`** e rode `hermes`. Aberto em outro lugar, ele não encontra os arquivos.
4. Teste: *"Analise o `examples/app.py` como especialista em AppSec."* Depois aplique a correção e peça uma nova varredura.
5. Teste o contexto: *"Tenho um servidor Ubuntu de laboratório exposto na internet."* O agente deve perguntar antes de sugerir comandos.

> Use apenas código e servidores seus, de laboratório.

### Evidências

Teste feito no Hermes, em um terminal aberto na pasta do projeto, com o `examples/app.py`.

**1. O agente pergunta o contexto antes de analisar.** Ele leu a persona, o conhecimento e a skill, e só então perguntou onde o código roda e se usa dados reais.

![Pergunta de contexto](docs/evidencias/1-pergunta-de-contexto.png)

**2. A análise sai no formato da skill.** Vulnerabilidade, OWASP, impacto, probabilidade e severidade. Como o contexto é laboratório local, a severidade ficou Baixa, e o agente avisou que mudaria num sistema real.

![Análise do app.py](docs/evidencias/2-analise-app-py.png)

**3. Correção com consulta parametrizada.**

![Correção aplicada](docs/evidencias/3-correcao-aplicada.png)

**4. Validação e nova varredura.** Login válido, senha errada e entrada com apóstrofo passaram nos testes, e a busca por SQL montado com texto não achou mais nada.

![Validação](docs/evidencias/4-validacao.png)

**5. Confirmação do aprendizado.** O agente pede para o estudante explicar com as próprias palavras.

![Confirmação de aprendizado](docs/evidencias/5-confirmacao-de-aprendizado.png)

> Observação: neste teste o agente reescreveu o `examples/app.py`. O arquivo do repositório foi restaurado para a versão vulnerável, e a versão corrigida está em `examples/app_corrigido.py`.

---

## ✨ Três palavras para começar

- 🧠 **Agente de IA:** um chatbot responde perguntas. Um *agente* vai além: lê, planeja e executa passos para ajudar você a alcançar um objetivo. É a diferença entre alguém que explica o caminho e alguém que caminha junto com você.
- 🖥️ **Harness:** é o programa onde o agente roda. O agente é o mentor, e o harness é a sala onde vocês se encontram. O mesmo mentor atende em salas diferentes, por isso o DIO Agent funciona em vários harnesses.
- 🧩 **Skill:** é uma habilidade do agente, descrita em um guia passo a passo. Você não precisa chamar a skill: o agente percebe o que você precisa e usa a certa sozinho.

Esses e outros termos estão no [Glossário](docs/glossary.md).

---

## 🚀 Comece em 3 passos

### 1️⃣ Instale um harness

Recomendamos o **Google Antigravity**, que tem limites de uso generosos para quem está começando. Mas qualquer harness da lista funciona: escolha um e siga a instalação da documentação oficial dele.

| Harness | Documentação oficial |
|---------|----------------------|
| Google Antigravity (recomendado) | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |
| Hermes | https://hermes-agent.nousresearch.com/docs |

### 2️⃣ Baixe o DIO Agent e abra no harness

Baixe este repositório do jeito mais simples para você:

- **Com Git:** no terminal, rode `git clone https://github.com/digitalinnovationone/dio-agent.git`
- **Sem Git:** no topo desta página, clique no botão verde **Code**, depois em **Download ZIP**, e extraia a pasta.

Depois, abra no harness a pasta do projeto, a que tem o arquivo `AGENTS.md` (pelo Git, ela se chama `dio-agent`; pelo .zip, `dio-agent-main`). O harness lê esse arquivo sozinho, e o agente já sabe quem é: o seu mentor de estudos da DIO.

### 3️⃣ Converse

Fale naturalmente, com as suas palavras. Nas primeiras vezes, vale usar um dos [modelos de prompt](#-modelos-de-prompt) abaixo: quanto mais contexto você dá, melhor o agente ajuda.

---

## 🧩 As skills do agente

| Skill | Para que serve | Experimente pedir |
|-------|----------------|-------------------|
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses, me ajuda?" |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta | "Travei nesse desafio, me ajuda?" |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos | "Não entendi o que é uma API." |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais (versões, lançamentos, mercado) com fontes citadas | "Qual a versão estável do Node hoje?" |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o seu portfólio e GitHub antes de buscar vagas | "O que falta no meu GitHub para uma vaga júnior?" |
| [Análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md) | Analisa falhas de segurança em laboratório: contexto, impacto, probabilidade, severidade e correção | "Analisa esse app.py e me diz se tem alguma vulnerabilidade." |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda você a escolher o próximo passo na Carreira AI Builder | "Qual Formação AI Builder combina comigo?" |

A pesquisa na web usa a busca do seu harness. Se ele não tiver busca própria, veja [como conectar o You.com](docs/youcom-mcp.md), que tem uma opção gratuita.

---

## 📝 Modelos de prompt

Copie, preencha o que está entre colchetes e envie. Não precisa de formato perfeito: o agente pede mais detalhes se precisar.

**🗺️ Plano de estudos**

```
Quero montar um plano de estudos.
- Meu objetivo: [ex: ser dev back-end, concluir um Bootcamp]
- O que quero fazer na DIO: [link ou nome do Bootcamp, Formação, Aceleração ou Carreira]
- O que já tenho: [um plano de ação ou de estudos, se tiver]
- Meu nível hoje: [iniciante, intermediário, avançado]
- Tempo disponível: [ex: 1 hora por dia, de segunda a sexta]
```

**🔓 Destravar desafio**

```
Estou travado em um Desafio de [Código, Projeto ou Criativo] da DIO.
- O que o desafio pede: [cole o enunciado ou, no Desafio de Projeto, o link do repositório do desafio]
- Onde eu travei: [explique o ponto da dificuldade]
- Meu código ou repositório: [cole o código ou o link, se tiver]
Me ajuda a destravar sem dar a resposta pronta.
```

**💡 Explicar conceito**

```
Me explica o conceito de [ex: API, laço de repetição, herança].
- Meu nível: [nunca vi, já ouvi falar, quero aprofundar]
```

**🧭 Caminho AI Builder**

```
Quero escolher meu próximo passo na Carreira AI Builder.
- O que quero construir com IA: [ex: um produto para o meu negócio, um software, agentes que automatizam processos, ainda não sei]
- Minha experiência com programação: [nenhuma, o básico, trabalho com desenvolvimento]
- Meu objetivo: [ex: mudar de carreira, tirar uma ideia do papel]
```

---

## 🔄 Mantenha o DIO Agent atualizado

O DIO Agent evolui com o tempo. Se você usou Git, rode `git pull` no terminal, dentro da pasta (ou peça para o próprio agente rodar). Se baixou o .zip, baixe de novo.

---

## 🗂️ Estrutura do repositório

```
dio-agent/
├── README.md                Este guia
├── AGENTS.md                Definição do agente (lida pelo harness)
├── CLAUDE.md                Atalho para o Claude Code
├── agent/
│   ├── persona.md           A personalidade e o tom do agente
│   └── knowledge/           O que o agente sabe sobre a DIO
├── skills/                  Uma pasta por skill, cada uma com o seu SKILL.md
└── docs/
    ├── glossary.md          Glossário de termos
    └── youcom-mcp.md        Como conectar a busca do You.com
```

---

## 🤝 Contribua

Tem uma ideia de skill? Veja [como criar uma skill](skills/README.md) e abra um pull request.

---

## 💬 Sobre este projeto

O DIO Agent foi criado para acompanhar você nos Bootcamps e Formações da DIO. A ideia é simples: aprender na era da IA fica mais fácil quando você tem um mentor disponível a qualquer hora.

Bons estudos, e vem com a gente. 🚀
