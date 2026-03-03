"""
Клиент для отправки текста на WebSocket-сервис /text
и вывода результатов (эхо) в консоль.
"""

import argparse
import asyncio
import signal
import sys

import websockets


async def run(
    ws_url: str,
) -> None:
    stop_event = asyncio.Event()

    loop = asyncio.get_running_loop()
    for sig in (signal.SIGINT, signal.SIGTERM):
        loop.add_signal_handler(sig, stop_event.set)

    print(f"📡 Подключение к {ws_url} ...")

    try:
        async with websockets.connect(ws_url) as ws:
            print("✅ Подключено. Введите текст и нажмите Enter для отправки (Ctrl+C для выхода)\n")

            async def sender() -> None:
                """Читает текст из консоли и отправляет по WebSocket."""
                while not stop_event.is_set():
                    try:
                        line = await loop.run_in_executor(None, sys.stdin.readline)
                        if not line:
                            break
                        text = line.strip()
                        if text:
                            await ws.send(text)
                    except Exception:
                        break

            async def receiver() -> None:
                """Получает текст из WebSocket и выводит в консоль."""
                try:
                    async for raw_msg in ws:
                        print(f"↩️ Получено: {raw_msg}")
                except websockets.ConnectionClosed:
                    pass

            send_task = asyncio.create_task(sender())
            recv_task = asyncio.create_task(receiver())

            await stop_event.wait()

            send_task.cancel()
            recv_task.cancel()
            await asyncio.gather(send_task, recv_task, return_exceptions=True)

    finally:
        print("\n🛑 Остановлено.")


def main() -> None:
    parser = argparse.ArgumentParser(description="Текст → WebSocket ASR Эхо")
    parser.add_argument(
        "--url",
        default="ws://localhost:8081/text",
    )
    args = parser.parse_args()
    asyncio.run(run(args.url))


if __name__ == "__main__":
    main()
