import os
import requests

def baixar_dataset_zenodo(record_id, pasta_destino):
    """
    Acessa a API do Zenodo e baixa todos os arquivos do registro especificado.
    """
    url_api = f"https://zenodo.org/api/records/{record_id}"
    
    os.makedirs(pasta_destino, exist_ok=True)
    print(f"Consultando o registro Zenodo ID: {record_id}...")

    try:
        resposta = requests.get(url_api)
        resposta.raise_for_status()
        dados = resposta.json()
    except requests.exceptions.RequestException as e:
        print(f"[ERRO] Falha ao acessar a API do Zenodo: {e}")
        return

    arquivos = dados.get('files', [])
    if not arquivos:
        print("Nenhum arquivo encontrado neste registro.")
        return

    print(f"Encontrado(s) {len(arquivos)} arquivo(s). Iniciando download...\n")

    for info_arquivo in arquivos:
        nome_arquivo = info_arquivo.get('key')
        # A URL de download seguro fica dentro de links -> self
        url_download = info_arquivo.get('links', {}).get('self')
        
        caminho_local = os.path.join(pasta_destino, nome_arquivo)
        print(f"Baixando: {nome_arquivo}...", end=" ")

        try:
            r = requests.get(url_download)
            r.raise_for_status()
            
            with open(caminho_local, 'wb') as f:
                f.write(r.content)
            print("OK!")
            
        except requests.exceptions.RequestException as e:
            print(f"Erro! ({e})")

    print("\nTodos os downloads foram concluídos com sucesso!")

if __name__ == "__main__":
    # ID 4542886 corresponde ao repositório do Jan Gmys (2021)
    baixar_dataset_zenodo("4542886", "melhores_solucoes")