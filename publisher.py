import pika
import json
import time
from datetime import datetime

MESSAGE_COUNT = 5  # Cantidad de mensajes a enviar

def publish_messages():
    try:
        connection = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
        channel = connection.channel()
        
        channel.exchange_declare(exchange='microservices.events', exchange_type='direct', durable=True)

        print(f"[*] Iniciando la publicación de {MESSAGE_COUNT} mensajes...")

        for i in range(1, MESSAGE_COUNT + 1):
            payment_event = {
                "eventType": "PaymentCreated",
                "id": f"PAY-{i:03d}",
                "amount": 150000 + (i * 10000),
                "status": "APPROVED",
                "createdAt": datetime.now().isoformat()
            }

            channel.basic_publish(
                exchange='microservices.events',
                routing_key='payment.created',
                body=json.dumps(payment_event),
                properties=pika.BasicProperties(content_type='application/json')
            )
            
            print(f" [x] Enviado evento para pago: {payment_event['id']}")
            time.sleep(1) 

        connection.close()
        print("[*] Proceso de publicación finalizado.")

    except Exception as e:
        print(f"[!] Error durante la ejecución: {e}")

if __name__ == '__main__':
    publish_messages()