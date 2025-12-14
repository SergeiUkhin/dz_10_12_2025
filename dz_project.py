import asyncio
import os


BASE_DIR = os.path.dirname(os.path.abspath(__file__))


async def handle_client(reader: asyncio.StreamReader,
                        writer: asyncio.StreamWriter):
    try:
        request = await reader.read(1024)
        request_text = request.decode("utf-8")

        request_line = request_text.splitlines()[0]
        method, path, _ = request_line.split()

        if path == "/page1":
            filename = "page1.html"
            status = "200 OK"

        elif path == "/page2":
            filename = "page2.html"
            status = "200 OK"

        else:
            body = "<h1>404 Not Found</h1>"
            response = (
                "HTTP/1.1 404 Not Found\r\n"
                "Content-Type: text/html; charset=utf-8\r\n"
                f"Content-Length: {len(body)}\r\n"
                "\r\n"
                f"{body}"
            )
            writer.write(response.encode())
            await writer.drain()
            return

        # ✅ Абсолютний шлях до файлу
        file_path = os.path.join(BASE_DIR, filename)

        with open(file_path, "r", encoding="utf-8") as file:
            body = file.read()

        response = (
            f"HTTP/1.1 {status}\r\n"
            "Content-Type: text/html; charset=utf-8\r\n"
            f"Content-Length: {len(body.encode())}\r\n"
            "\r\n"
            f"{body}"
        )

        writer.write(response.encode())
        await writer.drain()

    finally:
        writer.close()
        await writer.wait_closed()


async def main():
    server = await asyncio.start_server(handle_client, "127.0.0.1", 9000)
    print("Serving on http://127.0.0.1:9000")

    async with server:
        await server.serve_forever()


if __name__ == "__main__":
    asyncio.run(main())
