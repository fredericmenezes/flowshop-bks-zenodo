# Flow Shop Best Known Solutions (BKS) Downloader

Este projeto fornece uma ferramenta automatizada para baixar o conjunto de **Melhores Soluções Conhecidas (Best Known Solutions - BKS)** para os benchmarks de *Permutation Flow-Shop*, compilados originalmente por Jan Gmys em 2021.

Os dados originais estão hospedados no Zenodo: [10.5281/zenodo.4542886](https://doi.org/10.5281/zenodo.4542886).

## 📚 Sobre o Dataset

Saber a melhor solução teórica ou a melhor encontrada até hoje é essencial para avaliar a qualidade e a eficiência de novas heurísticas e algoritmos de otimização. Este conjunto de dados complementa instâncias clássicas da literatura (como as de Taillard e VFR), fornecendo o tempo total de execução (*makespan*) ótimo ou subótimo de referência para cada configuração de trabalhos e máquinas.

## 🚀 Instalação e Execução

O gerenciamento de dependências é feito com o **uv**.

### 1. Instalar o `uv`
Se ainda não possui, instale:

* **Windows (PowerShell):**
    ```powershell
    powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
    ```
* **macOS / Linux:**
    ```bash
    curl -LsSf https://astral.sh/uv/install.sh | sh
    ```

### 2. Clonar o Repositório
```bash
git clone https://github.com/fredericmenezes/flowshop-bks-zenodo.git
cd flowshop-bks-zenodo

# Adiciona as dependências de download e de análise de dados
uv add requests pandas jupyter ipykernel
```

### 3. Baixar os Arquivos do Zenodo
Execute o script principal que irá se comunicar com a API do Zenodo e baixar os arquivos localmente:

```bash
uv run main.py
```

Os arquivos contendo as soluções de referência serão salvos na pasta `melhores_solucoes/`.

## Referências
* GMYS, Jan. (2021). *Permutation Flow-shop: Taillard and VFR benchmarks best known solutions*. Zenodo. DOI: 10.5281/zenodo.4542886

