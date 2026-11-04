import asyncio
import websockets


# Основная функция клиента
async def main():
    # Адрес сервера
    uri = "ws://localhost:8765"

    # Подключаемся
    async with websockets.connect(uri) as websocket:
        message = "Привет, сервер!"
        print(f"Отправка: {message}")

        # Отправляем сообщение серверу
        await websocket.send(message)

        # Получаем пять ответных сообщений
        for _ in range(5):
            response = await websocket.recv()
            print(response)


if __name__ == "__main__":
    asyncio.run(main())
