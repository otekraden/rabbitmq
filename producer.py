# docker run -d --name rabbitmq -p 5672:5672 -p 15672:15672 rabbitmq:management
from pika import ConnectionParameters, BlockingConnection
from datetime import datetime


connection_params = ConnectionParameters(
    # host='89.104.66.154',
    host='localhost',
    port=5672,
    )


def main():
    with BlockingConnection(connection_params) as conn:
        with conn.channel() as ch:
            ch.queue_declare(queue='messages')

            ch.basic_publish(
                exchange='',
                routing_key='messages',
                body=f'[{datetime.now()}] Hello RabbitMQ!',
                )
            print(" [x] Sent 'Hello RabbitMQ!'")


if __name__ == "__main__":
    main()