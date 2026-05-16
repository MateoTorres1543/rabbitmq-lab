import pika
import json
import sys
import os

def callback(ch, method, properties, body):
    try:
        mensaje = json.loads(body.decode('utf-8'))
        
        print(f"\n[v] Evento recibido: {mensaje['id']}")
        print(json.dumps(mensaje, indent=2))
        
        # Confirmar a RabbitMQ que el mensaje fue procesado correctamente
        ch.basic_ack(delivery_tag=method.delivery_tag)

    except Exception as e:
        print(f"[!] Error al procesar el mensaje: {e}")

def consume_messages():
    try:
        connection = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
        channel = connection.channel()
        
        channel.exchange_declare(exchange='microservices.events', exchange_type='direct', durable=True)
        channel.queue_declare(queue='payment.created.queue', durable=True)
        channel.queue_bind(
            exchange='microservices.events',
            queue='payment.created.queue',
            routing_key='payment.created'
        )

        print(' [*] Esperando mensajes. Para salir presiona CTRL+C')

        channel.basic_consume(
            queue='payment.created.queue', 
            on_message_callback=callback, 
            auto_ack=False
        )
        
        channel.start_consuming()

    except Exception as e:
        print(f"[!] Error de conexión: {e}")
    except KeyboardInterrupt:
        print("\n[*] Consumidor detenido por el usuario.")
        try:
            sys.exit(0)
        except SystemExit:
            os._exit(0)

if __name__ == '__main__':
    consume_messages()
