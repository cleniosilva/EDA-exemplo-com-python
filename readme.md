# RabbitMQ com Docker e Python

Este projeto demonstra, de forma simples e didática, como usar o **RabbitMQ** com **Docker** e **Python** para apresentar o conceito de **arquitetura orientada a eventos**.

A ideia principal é mostrar como uma aplicação pode publicar eventos em uma fila e outra aplicação pode consumir esses eventos de forma assíncrona.

---

## Objetivo

Demonstrar o funcionamento básico de uma arquitetura orientada a eventos usando:

- RabbitMQ como broker de mensagens;
- Docker Compose para subir o RabbitMQ;
- Python para criar um produtor de eventos;
- Python para criar um consumidor de eventos.

---

## Arquitetura do exemplo

```text
+-------------------+       envia mensagem       +-------------------+
|    producer.py    | -------------------------> |     RabbitMQ      |
| Sistema Produtor  |                            | Broker de Eventos |
+-------------------+                            +-------------------+
                                                           |
                                                           | entrega mensagem
                                                           v
                                                +-------------------+
                                                |    consumer.py    |
                                                | Sistema Consumidor|
                                                +-------------------+

```

Criando ambiente virtual python:

```shell
python3 -m venv venv_name
```

Instalando as bibliotecas necessárias:

```shell
pip install -r requiriments.txt
```

Sudindo o container rabitmq

```shell
docker-compose up -d
```

Acessar o painel do rabitmq:

```shell
http://localhost:15672
```

Executando o consumidor de eventos: 
```shell
python consumer.py
```

Executando o produtor de eventos:

```shell
python producer.py
```

