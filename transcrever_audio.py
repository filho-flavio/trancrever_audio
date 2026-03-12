import whisper
from pathlib import Path

# ===== CONFIGURAÇÃO =====
arquivo_entrada = "audio.mp4"          # nome do seu arquivo
arquivo_saida = "transcricao.txt"      # txt gerado
modelo_nome = "medium"                 # tiny, base, small, medium, large
idioma = "pt"                          # português
# ========================

def main():
    caminho_entrada = Path(arquivo_entrada)
    caminho_saida = Path(arquivo_saida)

    if not caminho_entrada.exists():
        print(f"Arquivo não encontrado: {caminho_entrada}")
        return

    print("Carregando modelo Whisper...")
    modelo = whisper.load_model(modelo_nome)

    print("Transcrevendo áudio...")
    resultado = modelo.transcribe(
        str(caminho_entrada),
        language=idioma,
        fp16=False
    )

    texto = resultado["text"].strip()

    with open(caminho_saida, "w", encoding="utf-8") as f:
        f.write(texto)

    print(f"\nTranscrição concluída com sucesso.")
    print(f"Arquivo gerado: {caminho_saida.resolve()}")

if __name__ == "__main__":
    main()