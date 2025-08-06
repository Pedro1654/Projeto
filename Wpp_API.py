# Simulando um chatbot de salão
from flask import Flask, request
from twilio.twiml.messaging_response import MessagingResponse

app = Flask(__name__)


# "Banco de dados" simples (pode virar um Firebase depois)
users = {}

@app.route("/webhook", methods=['POST'])
def chatbot():
    phone = request.form.get('From')
    msg = request.form.get('Body').strip().lower()
    resp = MessagingResponse()

    # Verifica se o cliente já tem um estado salvo
    state = users.get(phone, {"step": "inicio"})

    if state["step"] == "inicio":
        users[phone] = {"step": "esperando_servico"}
        resp.message("Oi! 👋 Bem-vindo ao Salão Bela Forma! Qual serviço você deseja?\n1 - Corte\n2 - Escova\n3 - Manicure")
    
    elif state["step"] == "esperando_servico":
        if msg in ["1", "2", "3"]:
            servicos = {"1": "Corte", "2": "Escova", "3": "Manicure"}
            state["servico"] = servicos[msg]
            state["step"] = "esperando_data"
            users[phone] = state
            resp.message(f"Legal! Você escolheu {servicos[msg]}. Qual dia você quer agendar?")
        else:
            resp.message("Escolha um número válido: 1, 2 ou 3.")

    elif state["step"] == "esperando_data":
        state["data"] = msg
        state["step"] = "esperando_horario"
        users[phone] = state
        resp.message("Anotado! Agora me diga o horário que você deseja.")

    elif state["step"] == "esperando_horario":
        state["horario"] = msg
        state["step"] = "confirmado"
        users[phone] = state
        servico = state["servico"]
        data = state["data"]
        horario = state["horario"]
        resp.message(f"Perfeito! Seu {servico} foi agendado para {data} às {horario}. Até lá! ✂️💅")

    else:
        users[phone] = {"step": "inicio"}
        resp.message("Recomeçando o atendimento. Qual serviço você deseja?")

    return str(resp)

if __name__ == "__main__":
    app.run(port=3000)
