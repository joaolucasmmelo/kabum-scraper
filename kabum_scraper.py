from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from bs4 import BeautifulSoup
import time
import json

lista_produtos = []

options = webdriver.ChromeOptions()
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
url = 'https://www.kabum.com.br/'

driver.get(url)
time.sleep(3)
for i in range(10):
    driver.execute_script(f'window.scrollBy(0,400);')
    time.sleep(0.5)
time.sleep(2)
soup = BeautifulSoup(driver.page_source, 'html.parser')

sections = soup.find_all('section')

for section in sections:
    label = section.get('aria-label')
    if label == 'DESTAQUES NINJA':
        destaques_ninja = section
    if label == 'Mais procurados':
        mais_procurados = section

lista_destaques = destaques_ninja.find('div', attrs = {'aria-label': 'Carrossel de produtos em oferta'}).find('div').find_all('article')

for article in lista_destaques:
    try:
        imagem = article.find('a').find('img')['src']
        titulo = article.find('span', class_='nameCard').text
        preco = article.find('span', class_='priceCard').text
    except:
        print("Pulando objeto nulo no Destaques Ninja")
        continue

    if(imagem != None and titulo != None and preco != None):
        produto_atual = {
            'Categoria': 'Destaques Ninja',
            'Titulo': titulo,
            'Preco': preco,
            'Imagem': imagem
        }
        lista_produtos.append(produto_atual)

lista_procurados = mais_procurados.find('div', attrs = {'aria-label': 'Carrossel de produtos em oferta'}).find('div').find_all('article')

for article in lista_procurados:
    try:
        imagem = article.find('a').find('img')['src']
        titulo = article.find('span', class_='nameCard').text
        preco = article.find('span', class_='priceCard').text
    except:
        print("Pulando objeto nulo no Mais Procurados")
        continue

    if(imagem != None and titulo != None and preco != None):
        produto_atual = {
            'Categoria': 'Mais Procurados',
            'Titulo': titulo,
            'Preco': preco,
            'Imagem': imagem
        }
        lista_produtos.append(produto_atual)

with open('produtos.json', 'w', encoding='utf-8') as arquivo:
    json.dump(lista_produtos, arquivo, indent=4, ensure_ascii=False)