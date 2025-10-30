from pika import ConnectionParameters, BlockingConnection


connection_params = ConnectionParameters(
    # host='89.104.66.154',
    host='localhost',
    port=5672,
    )

def process_message(ch, method, properties, body):
    print(" [x] Received %r" % body.decode('utf-8'))
    try:
        x = 1/0
    except:
        pass

    ch.basic_ack(delivery_tag=method.delivery_tag)


def main():
    with BlockingConnection(connection_params) as conn:
        with conn.channel() as ch:
            ch.queue_declare(queue='messages')

            ch.basic_consume(
                queue='messages',
                on_message_callback=process_message,
                # auto_ack=True,
                )

            print(' [*] Waiting for messages. To exit press CTRL+C')
            ch.start_consuming()


if __name__ == "__main__":
    main()