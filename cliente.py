import requests

url = "http://127.0.0.1:5000/sucos"

print("--- CASA DE SUCOS DA TAINÁ ---")
nome_suco = input("Qual o nome do suco que você quer criar? ")

frutas = []
print("Quais frutas você deseja no seu suco? (digite 'sair' para finalizar a lista):")

while True:
    fruta = input("Nome da fruta: ").strip().lower()
    if fruta == 'sair':
        break
    elif fruta:
        frutas.append(fruta)

dados_envio = {
    "nome": nome_suco,
    "frutas": frutas
}

resposta = requests.post(url, json=dados_envio)

print("\n--- Resposta do Servidor ---")
print("Status Code:", resposta.status_code)
print(resposta.json())
