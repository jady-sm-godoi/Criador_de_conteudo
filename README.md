# Criador de Conteúdo

Agente de IA para criação de roteiros de vídeos curtos (Shorts/Reels) para YouTube, Instagram e outras plataformas sociais. O agente gera roteiros envolventes e dinâmicos, modelando o estilo de criadores de conteúdo que você escolhe.

O processo funciona assim: você adiciona vídeos de criadores cujo estilo gosta na pasta `videos/`. O agente transcreve esses vídeos e os usa como referência. Quando você solicita um roteiro, ele pesquisa o tema na web, você escolhe qual creator modelar, ele sugere +10 hooks no estilo chosen, e então escreve o roteiro final (150-250 palavras). Todo o conteúdo é gerado em inglês.

## Arquitetura

```
┌─────────────────────────────────────────────┐
│            Agno Agent (Playground)          │
│  ┌─────────────────────────────────────┐   │
│  │  TavilyTools (pesquisa web)         │   │
│  │  list_available_creators()          │   │
│  │  get_transcripts()                  │   │
│  └─────────────────────────────────────┘   │
└─────────────────────────────────────────────┘
                      │
          +-----------+-----------+
          ▼           ▼           ▼
       GPT-4.1    transcriptions.json  SQLite
       (OpenAI)   (banco de transcripts)  (sessões)
```

## Estrutura de Arquivos

```
criador-de-conteudo/
├── agent.py              # Agente principal (Agno + OpenAI)
├── reels_tools.py       # Ferramentas customizadas
├── transcripter.py      # Script para transcrever vídeos
├── pyproject.toml       # Dependências do projeto
├── .env                 # Variáveis de ambiente (API keys)
├── agent_sessions.db    # Banco SQLite de sessões
├── transcriptions.json  # Banco de transcrições
├── prompts/
│   └── copywriter.md    # Instruções do agente
└── videos/              # Vídeos para transcrever
    ├── creator1/
    ├── creator2/
    └── ...
```

## Instalação

```bash
# 1. Clone o repositório
git clone <repo-url>
cd criador-de-conteudo

# 2. Crie o ambiente virtual
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
# ou .venv\Scripts\activate  # Windows

# 3. Instale as dependências
pip install -r pyproject.toml

# 4. Configure as variáveis de ambiente
# Edite o arquivo .env com suas API keys:
# OPENAI_API_KEY=sua_chave_openai
# GROQ_API_KEY=sua_chave_groq
# TAVILY_API_KEY=sua_chave_tavily
```

## Uso

### Iniciar o agente

```bash
python agent.py
```

O agente inicia um servidor local na porta 7777. Para interagir, você usa o **Agno Playground**, a interface oficial do Agno.

### Conectando ao Agno Playground

O Agno Playground é uma interface web que permite conversar com agentes locais. Siga os passos:

#### Passo 1: Execute o agente

```bash
python agent.py
```

Você verá uma mensagem confirmando que o servidor está rodando em `http://localhost:7777`.

#### Passo 2: Autentique com Agno

Abra um novo terminal e execute:

```bash
ag setup
```

Siga as instruções para fazer login com sua conta Agno (gratuita). Isso permite que o Playground reconheça seu endpoint local.

#### Passo 3: Acesse o Playground

1. Acesse: https://app.agno.com/playground
2. Faça login com sua conta Agno
3. Na lista de endpoints, selecione `localhost:7777`
4. Comece a conversar com o agente!

### Por que usar o Agno Playground?

- **Interface amigável**: chat com o agente sem precisar de código
- **Visualização de tools**: Veja as ferramentas sendo executadas em tempo real
- **Histórico de conversas**: Suas sessões são salvas automaticamente
- **Debug facilitado**: Inspecione as chamadas de API e respostas

### Acesso direto (alternativo)

Se preferir, você pode acessar diretamente:
- Interface: http://localhost:7777
- API Docs: http://localhost:7777/docs

Nota: O acesso direto funciona, mas o Agno Playground oferece uma experiência melhor.

### Como o agente funciona

1. **Pesquisa**: O usuário solicita um tema → agente pesquisa na web → apresenta relatório
2. **Seleção de estilo**: Usuário escolhe qual creator modelar (veja ferramentas disponíveis)
3. **Geração de hooks**: Agente sugere 10+ hooks no estilo do creator
4. **Escrita do reel**: Com hook selecionado, agente escreve o reel (150-250 palavras)

### Solução de problemas

| Problema | Solução |
|----------|---------|
| Endpoint não aparece no Playground | Execute `ag setup` e faça login |
| Conexão recusada | Verifique se `python agent.py` está rodando |
| Problema no Safari | Use Chrome ou Edge (Safari pode bloquear conexões locais) |
| Erro de autenticação | Exportar `OPENAI_API_KEY` diretamente no terminal |

Para autenticação manual:
```bash
export OPENAI_API_KEY=sua_chave_aqui
python agent.py
```

### Transcrever novos vídeos

Colque vídeos em `videos/<nome_creator>/` e execute:

```bash
python transcripter.py
```

Gera/atualiza o arquivo `transcriptions.json`.

## Ferramentas Disponíveis

| Função | Descrição |
|--------|-----------|
| `TavilyTools` | Pesquisa web (integração Agno) |
| `list_available_creators()` | Lista creators disponíveis |
| `get_transcripts(creator)` | Retorna transcrições de um creator |

### Usando as ferramentas manualmente

```python
from reels_tools import list_available_creators, get_transcripts

# Listar creators
creators = list_available_creators()
print(creators)  # ['rourkeheath', 'kallaway', 'jeffnippard']

# Obter transcrições de um creator
transcripts = get_transcripts("kallaway")
print(transcripts)
```

## Configuração de APIs

O projeto usa 3 APIs:

| API | Variável | Função |
|-----|-----------|--------|
| OpenAI | `OPENAI_API_KEY` | Modelo de linguagem (GPT-4.1-mini) |
| Groq | `GROQ_API_KEY` | Transcrição de áudio (Whisper) |
| Tavily | `TAVILY_API_KEY` | Pesquisa web |

## Adicionar novos creators

1. Crie uma pasta em `videos/<nome_creator>/`
2. Adicione arquivos `.mp4` na pasta
3. Execute `python transcripter.py`
4. O agente já terá acesso às transcrições automaticamente

## Personalização

- **Modelo**: Edite `agent.py` linha 11 → `id="gpt-4.1-mini"` (troque por outro modelo)
- **Prompt**: Edite `prompts/copywriter.md` para alterar comportamento do agente
- **Estilo dos reels**: O prompt define que os reels devem ser escritos em **inglês**

## Tecnologias

- **Agno** - Framework de agentes de IA
- **FastAPI** - Servidor web
- **SQLite** - Armazenamento de sessões
- **Tavily** - Pesquisa web
- **Groq + Whisper** - Transcrição de áudio

## Licença

MIT