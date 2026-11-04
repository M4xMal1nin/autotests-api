import socket


def server():
    # Создаем TCP-сокет
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    # Привязываем к адресу и порту
    server_address = ('localhost', 12345)
    server_socket.bind(server_address)

    # Слушаем до 10 подключений
    server_socket.listen(10)
    print("Сервер запущен и ждет подключений...")

    # Список для хранения истории всех сообщений
    messages = []

    while True:
        # Принимаем подключение
        client_socket, client_address = server_socket.accept()
        print(f"Пользователь с адресом: {client_address} подключился к серверу")

        # Получаем сообщение от клиента
        data = client_socket.recv(1024).decode('utf-8')

        if data:
            print(f"Пользователь с адресом: {client_address} отправил сообщение: {data}")

            # Добавляем сообщение в историю
            messages.append(data)

            # Формируем ответ: склеиваем все сообщения через перенос строки
            history_text = '\n'.join(messages)

            # Отправляем клиенту всю историю (кодируем в байты)
            client_socket.send(history_text.encode('utf-8'))

        # Закрываем соединение с этим клиентом
        client_socket.close()


if __name__ == '__main__':
    server()



