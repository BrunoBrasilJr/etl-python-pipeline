import csv
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
ARQUIVO_ENTRADA = BASE_DIR / "data" / "clientes.csv"
ARQUIVO_SAIDA = BASE_DIR / "data" / "clientes_com_mensagem.csv"

def extrair_dados(caminho_arquivo):
    with open(caminho_arquivo, mode="r", encoding="utf-8") as arquivo:
        leitor = csv.DictReader(arquivo)
        return list(leitor)

def gerar_mensagem(nome):
    return f"Olá, {nome}! Temos uma condição especial para você. Aproveite nossas ofertas exclusivas."

def transformar_dados(usuarios):
    for usuario in usuarios:
        usuario["mensagem"] = gerar_mensagem(usuario["nome"])
    return usuarios

def carregar_dados(caminho_arquivo, usuarios):
    if not usuarios:
        return

    campos = usuarios[0].keys()

    with open(caminho_arquivo, mode="w", newline="", encoding="utf-8") as arquivo:
        escritor = csv.DictWriter(arquivo, fieldnames=campos)
        escritor.writeheader()
        escritor.writerows(usuarios)

def main():
    usuarios = extrair_dados(ARQUIVO_ENTRADA)
    usuarios_transformados = transformar_dados(usuarios)
    carregar_dados(ARQUIVO_SAIDA, usuarios_transformados)
    print("ETL executado com sucesso.")

if __name__ == "__main__":
    main()