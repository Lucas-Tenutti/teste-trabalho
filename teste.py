import requests
from bs4 import BeautifulSoup

def preco_produto_simples():
    url="https://www.amazon.com.br/s?k=iphone+17+pro+max"
    headers = {
'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36',
'Accept-Language': 'pt-BR,pt;q=0.9,en;q=0.8',
'Accept-Encoding': 'gzip, deflate, br',
'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
'Connection': 'keep-alive'
}
    try:
        reponse = requests.get(url, headers=headers)
        soup=BeautifulSoup(response.content, 'html.parser')

        preco=soup.find('span', class_='a-price-whole')

        if preco:
            print(f"🥉 {preco.text.stip()}")
        else:
            print(f"🔎 Produto não encontrado") 

    except Exception as e:
        print(f"❌ Erro: {e}")  
preco_produto_simples()                              