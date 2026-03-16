import socket
import os

DB_FILE = "ads.txt"

def handle_request(request):
    if request == "LIST":
        if not os.path.exists(DB_FILE):
            return "Доска объявлений пуста."
        with open(DB_FILE, "r", encoding="utf-8") as f:
            lines = [line.strip() for line in f.readlines()]
            return "; ".join(lines)
    else:
        # Сохраняем во внешний файл
        with open(DB_FILE, "a", encoding="utf-8") as f:
            f.write(request + "\n")
        return f'Message added: "{request}"'

def start_server():
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.bind(('', 9091))
    sock.listen(5)
    print("Сервер 'Доска объявлений' запущен на порту 9091...")

    while True:
        conn, addr = sock.accept()
        try:
            while True:
                data = conn.recv(1024)
                if not data:
                    break
                
                message = data.decode("utf-8").strip()
                
                # Если введена пустая строка — разрыв соединения
                if not message:
                    print(f"Клиент {addr} прислал пустую строку. Отключение.")
                    break
                
                response = handle_request(message)
                conn.send(response.encode("utf-8"))
        except ConnectionResetError:
            pass
        finally:
            conn.close()

if __name__ == "__main__":
    start_server()