import os
import requests
from dotenv import load_dotenv

# Carrega as variáveis de ambiente do arquivo .env
load_dotenv()

# Obtém a chave da API da variável de ambiente
API_KEY = os.environ.get('API_KEY')

# Verifica se a chave da API foi carregada corretamente
if not API_KEY:
    print("Erro: A chave da API não foi encontrada. Certifique-se de que o arquivo .env está configurado corretamente.")
else:
    # URL da API para obter as últimas taxas de câmbio com base no USD
    url = f"https://v6.exchangerate-api.com/v6/{API_KEY}/latest/USD"

    try:
        # Faz a requisição HTTP para a API
        response = requests.get(url)
        response.raise_for_status()  # Lança uma exceção para erros HTTP (4xx ou 5xx)
        data = response.json()

        # Verifica se a requisição foi bem-sucedida
        if data["result"] == "success":
            print("Cotação do Dólar (USD) para outras moedas:")
            print("---")
            
            # Mostra a cotação do dólar para o real (BRL)
            if "BRL" in data["conversion_rates"]:
                print(f"1 USD = {data['conversion_rates']['BRL']:.2f} BRL (Real Brasileiro)")
            else:
                print("Cotação para BRL não encontrada.")

            # Mostra a cotação para algumas outras moedas comuns (exemplo)
            print("\nOutras cotações:")
            moedas_exemplo = ["EUR", "GBP", "JPY", "CAD", "AUD"]
            for moeda in moedas_exemplo:
                if moeda in data["conversion_rates"]:
                    print(f"1 USD = {data['conversion_rates'][moeda]:.2f} {moeda}")
                else:
                    print(f"Cotação para {moeda} não encontrada.")
            print("---\n")

        else:
            print(f"Erro na requisição à API: {data['error-type']}")

    except requests.exceptions.RequestException as e:
        print(f"Erro ao fazer a requisição HTTP: {e}")
    except KeyError as e:
        print(f"Erro ao processar os dados da API (chave ausente): {e}. Verifique o formato da resposta da API.")
    except Exception as e:
        print(f"Ocorreu um erro inesperado: {e}")