# Game Studio para o Paperclip

**Rode o [Claude Code Game Studios](https://github.com/Donchitos/Claude-Code-Game-Studios)
como uma empresa no [Paperclip](https://github.com/paperclipai/paperclip).** Este
repositório é um pacote de empresa do Paperclip: os 49 papéis do Claude Code Game
Studios (CCGS) viram agentes do Paperclip num organograma de estúdio, e cada um
trabalha dentro do repositório do seu jogo.

[English](README.md)

## Como as peças se encaixam

Nada é fork. Cada projeto continua o que é e se atualiza sozinho:

- **Paperclip** é o app que roda a empresa (organograma, tarefas, orçamento, aprovações). Você instala com `npx paperclipai`.
- **CCGS** é o template do projeto do jogo (49 agentes, skills, hooks, regras de bloqueio). Fica no repositório do seu jogo.
- **Este repositório** é o pacote que liga os dois (`company/`), importado no Paperclip.

O Paperclip acorda um agente para uma tarefa e roda o Claude Code no repositório
do jogo. O Claude Code carrega o CCGS dessa pasta: o agente recebe o arquivo do
seu papel, os subagentes e skills do CCGS e os hooks e regras de bloqueio.

## Começo rápido

Precisa de Node.js 24.11+, Python 3.9+, Git e Claude Code logado.

```bash
gh repo create meu-jogo --template Donchitos/Claude-Code-Game-Studios --private --clone
npx paperclipai@latest onboard --yes
git clone https://github.com/JaimeJunr/game-studio-paperclip.git && cd game-studio-paperclip
python3 scripts/sync.py --local --cwd "$HOME/caminho/do/meu-jogo"
npx paperclipai company import ./local/company --target new \
  --agents producer,creative-director,technical-director,game-designer,lead-programmer,qa-lead \
  --dry-run
```

Rode a importação de novo sem `--dry-run` para aplicar. Os agentes chegam
pausados: retome-os no Paperclip e dê a primeira tarefa ao Producer.

As regras que o pacote acrescenta, o custo, o que já foi testado e como ele
acompanha o CCGS estão no [README em inglês](README.md).
