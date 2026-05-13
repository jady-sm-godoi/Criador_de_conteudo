# AGENTS.md

## Execução

```bash
python agent.py
```

Servidor inicia em `http://localhost:7777`. Acesse via https://app.agno.com/playground (faça login com `ag setup` primeiro).

## Adicionar novos creators

1. Colocar vídeos MP4 em `videos/<nome_creator>/`
2. Executar `python transcripter.py`
3. Arquivo `transcriptions.json` é atualizado automaticamente

## APIs necessárias (variáveis de ambiente)

- `OPENAI_API_KEY` - Modelo GPT-4.1-mini
- `TAVILY_API_KEY` - Pesquisa web
- `GROQ_API_KEY` - Transcrição (Whisper)

## Ferramentas do agente

- `TavilyTools` - Pesquisa web
- `list_available_creators()` - Lista creators do banco
- `get_transcripts(nome)` - Retorna transcrições de um creator

## Estrutura

```
├── agent.py              # Entry point (Agno Playground)
├── reels_tools.py       # Funções: get_transcripts, list_available_creators
├── transcripter.py      # Script para transcrever vídeos
├── prompts/copywriter.md  # Instruções do agente
├── transcriptions.json  # Banco de transcrições (gerado)
└── videos/             # Vídeos fonte para transcrição
```