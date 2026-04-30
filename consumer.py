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

def processar_pedido(ch, method, properties, body):
    pedido = json.loads(body)

    print("Novo evento recebido:")
    print(f"ID do pedido: {pedido['id']}")
    print(f"Cliente: {pedido['cliente']}")
    print(f"Produto: {pedido['produto']}")
    print(f"Valor: R$ {pedido['valor']}")

channel.basic_consume(
    queue="pedido_criado",
    on_message_callback=processar_pedido,
    auto_ack=True
)

print("Aguardando eventos de pedido...")
channel.start_consuming()