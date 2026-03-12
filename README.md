# Transcrever Áudio com Whisper

Este projeto permite transcrever arquivos de áudio (em vídeo ou áudio) utilizando o modelo Whisper da OpenAI.

## Funcionalidade
- Transcreve o conteúdo de um arquivo `audio.mp4` para um arquivo de texto `transcricao.txt`.
- Suporte ao idioma português (pt).
- Permite escolher o modelo Whisper: tiny, base, small, medium, large.

## Requisitos
- Python 3.8+
- [Whisper](https://github.com/openai/whisper)
- Ambiente virtual (recomendado)

## Instalação
1. Crie e ative um ambiente virtual:
   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate
   ```
2. Instale o Whisper:
   ```powershell
   pip install git+https://github.com/openai/whisper.git
   ```

## Como usar
1. Coloque o arquivo de áudio/vídeo (ex: `audio.mp4`) na pasta do projeto.
2. Execute o script:
   ```powershell
   python transcrever_audio.py
   ```
3. O resultado será salvo em `transcricao.txt`.

## Configuração
No início do arquivo `transcrever_audio.py`, você pode alterar:
- `arquivo_entrada`: nome do arquivo de áudio/vídeo
- `arquivo_saida`: nome do arquivo de saída
- `modelo_nome`: modelo Whisper a ser usado
- `idioma`: idioma do áudio

## Observações
- Os arquivos `audio.mp4` e `transcricao.txt` estão no `.gitignore`.
- O modelo Whisper pode demorar para baixar na primeira execução.

## Referências
- [Whisper GitHub](https://github.com/openai/whisper)
- [Documentação Whisper](https://openai.com/research/whisper)

---

Projeto simples para facilitar a transcrição de áudios em português usando IA.