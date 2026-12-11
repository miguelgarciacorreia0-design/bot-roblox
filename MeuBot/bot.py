import time
import requests

# --- PREENCHA APENAS AS DUAS LINHAS ABAIXO ---
API_KEY = "API_KEY =os.environ.get("ROBLOX_API_KEY")"
GROUP_ID = "292961119"
ROLE_ID = "928412145"

HEADERS = {"x-api-key": API_KEY, "Content-Type": "application/json"}
DOMINIO = "https://apis.roblox." + "com/cloud/v2"
BASE_URL = f"{DOMINIO}/groups/{GROUP_ID}"


def processar_pedidos():
  url_pedidos = f"{BASE_URL}/join-requests"
  resposta = requests.get(url_pedidos, headers=HEADERS)
  if resposta.status_code != 200:
    print(f"Erro ao buscar: {resposta.status_code} - {resposta.text}")
    return

  pedidos = resposta.json().get("groupJoinRequests", [])
  for pedido in pedidos:
    user_id = pedido.get("user").split("/")[-1]
    request_path = pedido.get("path")
    url_aceitar = f"{DOMINIO}/{request_path}:accept"

    if requests.post(url_aceitar, headers=HEADERS, json={}).status_code == 200:
      print(f"Usuário {user_id} aceito!")
      time.sleep(2)
      url_cargo = f"{BASE_URL}/memberships/{user_id}"
      payload = {"role": f"groups/{GROUP_ID}/roles/{ROLE_ID}"}
      res_cargo = requests.patch(url_cargo, headers=HEADERS, json=payload)
      if res_cargo.status_code == 200:
        print(f"Cargo {ROLE_ID} entregue para {user_id}!")


tempo_final = time.time() + 280
print("Iniciando ciclo de monitoramento (a cada 20s)...")

while time.time() < tempo_final:
  try:
    processar_pedidos()
  except Exception as e:
    print(f"Erro: {e}")
  time.sleep(20)

print("Ciclo concluído!")
