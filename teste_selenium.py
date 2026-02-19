# -*- coding: utf-8 -*-
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import time

# Caminho absoluto do chromedriver
CHROMEDRIVER_PATH = "/usr/local/bin/chromedriver"

# Configuração do WebDriver
service = Service(CHROMEDRIVER_PATH)
options = webdriver.ChromeOptions()
options.add_argument("--start-maximized")  # abre maximizado
driver = webdriver.Chrome(service=service, options=options)

# URL da Calculadora
url = "https://jaaajunior.github.io/calculadora/"
driver.get(url)
time.sleep(1)  # aguarda carregar a página

# Casos de teste
test_cases = [
    {"valor1": "10", "valor2": "5", "esperado": "Resultado: 15"},
    {"valor1": "0", "valor2": "0", "esperado": "Resultado: 0"},
    {"valor1": "-5", "valor2": "5", "esperado": "Resultado: 0"},
    {"valor1": "1,5", "valor2": "2,5", "esperado": "Resultado: 4"},
    {"valor1": "abc", "valor2": "5", "esperado": "Erro: Entradas inválidas"},
    {"valor1": "1000", "valor2": "2000", "esperado": "Resultado: 3000"},
    {"valor1": "3.5", "valor2": "2.5", "esperado": "Resultado: 6"},
    {"valor1": "12,,5", "valor2": "7,,5", "esperado": "Resultado: 20"},
]

# Função para testar cada caso
resultados = []

for caso in test_cases:
    # Limpar campos
    campo1 = driver.find_element(By.ID, "valor1")
    campo2 = driver.find_element(By.ID, "valor2")
    campo1.clear()
    campo2.clear()
    time.sleep(0.2)
    
    # Inserir valores
    campo1.send_keys(caso["valor1"])
    campo2.send_keys(caso["valor2"])
    time.sleep(0.2)
    
    # Clicar no botão "Somar"
    botao = driver.find_element(By.ID, "somar")
    botao.click()
    time.sleep(0.5)
    
    # Capturar resultado
    resultado_texto = driver.find_element(By.ID, "resultado").text
    
    # Comparar com esperado
    status = "Passou" if resultado_texto == caso["esperado"] else "Falhou"
    
    # Guardar resultado
    resultados.append({
        "Valor 1": caso["valor1"],
        "Valor 2": caso["valor2"],
        "Esperado": caso["esperado"],
        "Obtido": resultado_texto,
        "Status": status
    })

# Imprimir resultados em tabela
print("\nResultados dos Testes:")
print(f"{'Valor 1':<10} {'Valor 2':<10} {'Esperado':<25} {'Obtido':<25} {'Status'}")
print("-"*90)
for r in resultados:
    print(f"{r['Valor 1']:<10} {r['Valor 2']:<10} {r['Esperado']:<25} {r['Obtido']:<25} {r['Status']}")

# Fechar navegador
driver.quit()
