import requests
from bs4 import BeautifulSoup

def construir_url(busca):
    """Constrói a URL de busca com base no termo fornecido."""
    busca_ifem = busca.replace(" ", "-")
    busca_perct = busca.replace(" ", "%20")
    return f"https://lista.mercadolivre.com.br/{busca_ifem}#D[A:{busca_perct}]"

def realizar_requisicao(url, headers):
    """Realiza a requisição HTTP e retorna o conteúdo da página."""
    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        return response.content
    except requests.exceptions.RequestException as e:
        print(f"Erro ao realizar a requisição: {e}")
        return None

def extrair_dados(html):
    """Extrai os dados dos produtos da página HTML usando BeautifulSoup."""
    try:
        soup = BeautifulSoup(html, "html.parser")
        produtos_nome = soup.find_all("a", class_="poly-component__title")
        produtos_precos = soup.find_all("span", class_="andes-money-amount andes-money-amount--cents-superscript")
        links = soup.find_all("a", class_="poly-component__title")
        return produtos_nome, produtos_precos, links
    except Exception as e:
        print(f"Erro ao extrair os dados: {e}")
        return None, None, None

def processar_produtos(produtos_nome, produtos_precos, links):
    """Processa os produtos extraídos e retorna uma lista de dicionários."""
    produtos = []
    for prod, prec, li in zip(produtos_nome, produtos_precos, links):
        try:
            produto = {
                "nome": prod.text.strip(),
                "preco": prec.text.strip(),
                "link": li["href"]
            }
            produtos.append(produto)
        except KeyError as e:
            print(f"Erro ao processar produto: chave faltando {e}")
        except Exception as e:
            print(f"Erro inesperado ao processar produto: {e}")
    return produtos

def buscar_produtos(busca):
    """Função principal para buscar produtos com base no termo fornecido."""
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
    }
    
    url = construir_url(busca)
    html = realizar_requisicao(url, headers)
    
    if html is None:
        return []

    produtos_nome, produtos_precos, links = extrair_dados(html)

    if not produtos_nome or not produtos_precos or not links:
        print("Dados incompletos ou ausentes na página.")
        return []

    return processar_produtos(produtos_nome, produtos_precos, links)

# Exemplo de uso
if __name__ == "__main__":
    busca = "tapete de pano para banheiro"
    produtos = buscar_produtos(busca)
    for produto in produtos:
        print(produto)
