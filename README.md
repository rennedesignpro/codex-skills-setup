# Codex em português

Uso esta configuração para alternar entre código, criação de artes, revisão de interfaces e modelagem 3D. As regras ficam em [AGENTS.example.md](AGENTS.example.md). O Ponytail roda em modo full por padrão. O Codex escolhe as outras skills conforme o pedido.

## Instalação

Use Python 3.11 ou mais recente. No Windows, abra o PowerShell. Se preferir baixar o ZIP do GitHub, extraia o arquivo e abra o terminal na pasta que contém `instalar.py`.

```sh
git clone https://github.com/rennedesignpro/codex-skills-setup.git
cd codex-skills-setup
python instalar.py --simular --externas --instrucoes
```

Confira a lista e revise as instruções e os scripts antes de instalar. Para instalar o conjunto completo, execute o comando abaixo e abra uma nova conversa no Codex.

```sh
python instalar.py --externas --instrucoes
```

| Opção | O que acontece |
|---|---|
| Sem opções | Copia 66 pastas de skills para `~/.codex/skills`. Funciona offline após baixar o repositório. |
| `--externas` | Baixa do GitHub as seis pastas de [externas.json](externas.json), com versões fixadas por commit. Inclui Figma, quatro skills do Kapso e Taste com suas subskills. |
| `--instrucoes` | Copia as regras para `~/.codex/AGENTS.md` se o arquivo ainda não existir. Se já existir, compare os dois arquivos e incorpore as regras que quiser. |
| `--destino ./teste` | Instala em outra pasta. Use também para uma instalação com CODEX_HOME personalizado. |
| `--simular` | Mostra o plano sem gravar nem baixar arquivos. |

O instalador preserva pastas existentes por inteiro, inclusive versões antigas. Se um download falhar, execute o comando novamente. Para desfazer, remova apenas os itens que a execução marcou como novos. Guarde a saída do terminal.

## Plugins e conexões

Consulte [plugins.json](plugins.json) para ver os pacotes, as versões observadas e as skills de cada plugin. O campo `enabled` registra a configuração local. Um valor nulo indica que não havia uma preferência explícita. Visualize aparece em duas origens. A disponibilidade varia por conta e versão do aplicativo.

1. Abra Plugins no Codex e procure os serviços que pretende usar. Conecte cada conta separadamente, por exemplo GitHub, Figma, Canva e Semrush. Google Agenda e Slack também precisam de instalação e login.
2. Para os marketplaces externos, use os projetos [EGM](https://github.com/google/elephant-goldfish-model), [Instagram Skills](https://github.com/sergebulaev/instagram-skills) e [Makeathing](https://github.com/eraybasar/makeathing). Siga a instalação para Codex indicada por cada autor.
3. Compare [plugins.example.toml](plugins.example.toml) com seu config.toml. Copie apenas as seções desejadas após instalar os pacotes. Evite duplicar seções. O instalador não altera esse arquivo.
4. Recursos do aplicativo como geração de imagens, áudio, memória, documentos, navegador e controle do computador dependem da plataforma. As skills internas vêm com a versão do Codex instalada.

## Dependências opcionais

- Para testes com Playwright MCP, instale Node.js e Chrome. Adicione o trecho abaixo ao config.toml se ainda não tiver esse servidor. Para o MCP da [21st](https://21st.dev), obtenha a configuração da sua própria conta. O Node REPL depende do aplicativo.
- Para o Agent Reach, siga o [guia do projeto](https://github.com/Panniantong/Agent-Reach) e confira os canais com `agent-reach doctor --text`.
- Para WhatsApp, configure o Kapso no seu projeto e confira `kapso status`. A instalação das skills de Instagram e LinkedIn permite planejar conteúdo. Acesso às contas e publicação exigem autorizações próprias.
- Para modelagem 3D, crie um ambiente Python 3.12 em `~/.codex/venvs/codex-3d-builds` e instale cadquery, trimesh, networkx, lxml, numpy e plotly nele. Revise qualquer modelo Python antes de executá-lo.
- Sentry, Vercel e os serviços externos do linter do Unslop usam credenciais próprias. Guarde segredos fora do Git.

```toml
[mcp_servers.playwright]
command = "npx"
args = ["-y", "@playwright/mcp@0.0.88", "--headless", "--isolated", "--browser", "chrome"]
```

## Personalização e autoria

As seis skills com prefixo `vale-` são modelos para adaptar à sua empresa. Os dois perfis de LinkedIn usam instruções genéricas. Preencha as referências da marca, os custos e o histórico profissional no seu ambiente privado.

O pacote público exclui sessões, conversas, configurações pessoais, permissões de execução e credenciais. Consulte [fontes.json](fontes.json) para as origens mapeadas e os arquivos de licença de cada pasta. Os componentes externos mantêm os termos dos respectivos autores. Você pode copiar, adaptar e compartilhar o instalador, os modelos e as instruções autorais deste projeto com atribuição a rennedesignpro.
