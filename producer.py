import pika
import json

connection = pika.BlockingConnection(
    pika.ConnectionParameters(
        host="localhost",
        credentials=pika.PlainCredentials("admin", "admin")
    )
)

channel = connection.channel()

channel.queue_declare(queue="pedido_criado")

pedido = {
    "id": 1,
    "cliente": "João",
    "produto": "Notebook",
    "valor": 3500.00
}

channel.basic_publish(
    exchange="",
    routing_key="pedido_criado",
    body=json.dumps(pedido)
)

print("Evento pedido_criado enviado com sucesso!")

connection.close()