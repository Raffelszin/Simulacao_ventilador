from flask import Flask, render_template, jsonify, request

# Inicializa o aplicativo Flask
app = Flask(__name__)

# --- Lógica de controle (transferida do código Tkinter) ---
def get_status_by_temp(temperatura):
    """
    Função que calcula o status do ventilador e a cor do LED
    com base na temperatura.
    """
    # Lógica do ventilador
    limite_ventilador = 28
    if temperatura > limite_ventilador:
        status_ventilador = "Ligado"
        cor_ventilador = "red"
    else:
        status_ventilador = "Desligado"
        cor_ventilador = "green"

    # Lógica do LED
    if temperatura > 30:
        cor_led = "red"  # Muito quente
    elif temperatura > 25:
        cor_led = "yellow" # Atenção
    else:
        cor_led = "green"  # Normal

    return {
        "status_ventilador": status_ventilador,
        "cor_ventilador": cor_ventilador,
        "cor_led": cor_led
    }

# --- Rotas da aplicação ---
# Rota para a página principal
@app.route('/')
def index():
    """
    Renderiza a página HTML principal (index.html).
    """
    # Calcula o estado inicial para a temperatura padrão (25ºC)
    status_inicial = get_status_by_temp(25)
    return render_template('index.html', initial_status=status_inicial)

# Rota para a API que recebe a temperatura e retorna os status
@app.route('/update_status', methods=['POST'])
def update_status():
    """
    Endpoint (ponto de acesso) para o JavaScript enviar a temperatura.
    Ele recebe os dados via POST, processa e envia uma resposta em JSON.
    """
    data = request.get_json()
    temperatura = float(data.get('temperatura'))
    
    # Chama a função de lógica para obter os status
    status = get_status_by_temp(temperatura)
    
    # Retorna um JSON com os resultados
    return jsonify(status)

# --- Inicia o servidor ---
if __name__ == '__main__':
    app.run(debug=True)