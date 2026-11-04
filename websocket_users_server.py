import asyncio
import websockets
from websockets import ServerConnection


# Обработчик подключения клиента
async def handle_client(websocket: ServerConnection):
    # Читаем сообщения от клиента в цикле
    async for message in websocket:
        # Логируем полученное сообщение
        print(f"Получено сообщение от пользователя: {message}")

        # Отправляем ровно 5 ответов
        for i in range(1, 6):
            response = f"{i} Сообщение пользователя: {message}"
            await websocket.send(response)
            # Небольшая пауза, чтобы сообщения не слипались
            await  asyncio.sleep(0.1)


# Запуск сервера
async def main():
    # Запускаем сервер на localhost:8765
    server = await websockets.serve(handle_client, "localhost", 8765)
    print("Websocket сервер запущен на ws://localhost:8765")

    # Держим сервер защищенным
    await server.wait_closed()


if __name__ == "__main__":
    asyncio.run(main())
