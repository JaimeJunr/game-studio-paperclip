# Game Studio para o Paperclip

**Rode o [Claude Code Game Studios](https://github.com/Donchitos/Claude-Code-Game-Studios)
como uma empresa no [Paperclip](https://github.com/paperclipai/paperclip) e
acompanhe o trabalho num painel web.** Os papéis do Claude Code Game Studios
(CCGS) viram agentes do Paperclip num organograma de estúdio. Cada agente roda o
Claude Code dentro do repositório do seu jogo; você acompanha e dirige o
trabalho pela interface do Paperclip.

[English](README.md)

![Painel do Paperclip de um estúdio de teste depois que os agentes planejaram um jogo](docs/img/ui-dashboard.png)

## O que você vê na interface

Sozinho, o CCGS roda numa sessão do Claude Code e você lê o terminal. Com o
Paperclip, o estúdio trabalha por conta própria e a interface é onde você fala
com ele:

- **Painel:** que agente está em que tarefa, o que está parado, gasto e aprovações.
- **Tarefas:** o trabalho em árvore; no teste, o Producer dividiu uma tarefa em cinco, uma por papel.
- **Página da tarefa:** o relatório de cada agente, as subtarefas que ele criou e as perguntas que ele faz a você, respondidas num formulário.
- **Agentes:** cada papel com seu modelo e situação; pausar, retomar ou testar de novo.
- **Custos:** tokens e execuções por agente, modelo e projeto, e teto mensal de gasto.

As capturas estão no [README em inglês](README.md).

## Duas instalações: Light e Studio

| | Light | Studio |
|---|---|---|
| Agentes | 6: Producer, Creative Director, Technical Director, Game Designer, Lead Programmer, QA Lead | os 49 papéis do CCGS |
| Fluxo do CCGS (`modes.rigor`) | `minimal`: brief de uma página, stories, código | `full`: documentos de design, arquitetura, épicos, sprints |
| Para quê | testar uma ideia de jogo gastando pouco | fazer um jogo de verdade |

As duas põem `modes.automation: autonomous` no `project.yaml` do jogo, para as
skills do CCGS decidirem e registrarem a decisão em vez de esperar alguém
responder, e já nascem com a tarefa **Kick off the studio** para o Producer. Ainda esperam por
você: mudança de escopo, apagar arquivo, mudança de schema e tudo em
`/setup-engine`, `/gate-check`, `/hotfix` e `/day-one-patch`.

## Começo rápido

Precisa de Node.js 24.11+, Python 3.9+, Git e Claude Code logado.

```bash
gh repo create meu-jogo --template Donchitos/Claude-Code-Game-Studios --private --clone
npx paperclipai@latest onboard --yes
git clone https://github.com/JaimeJunr/game-studio-paperclip.git && cd game-studio-paperclip
python3 scripts/sync.py --local --preset light --cwd "$HOME/caminho/do/meu-jogo"
npx paperclipai company import ./local/light --target new --yes
```

Depois, na interface (http://127.0.0.1:3100): em **Agents**, retome cada agente
(se o teste de algum falhar, abra o agente e escolha **Retry now**); em
**Tasks**, abra **Kick off the studio** e mude o status para **Todo**. Num jogo
novo, o Producer pergunta a ideia do jogo na própria tarefa.

Para contribuir, veja o [CONTRIBUTING.md](CONTRIBUTING.md); para relatar uma falha de segurança em privado, o [SECURITY.md](SECURITY.md).

Regras que o pacote acrescenta, custo, o que já foi testado, problemas
conhecidos e como ele acompanha o CCGS estão no [README em inglês](README.md).
