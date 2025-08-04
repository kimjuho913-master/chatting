import socket

# 접속할 서버의 IP 주소와 포트 번호를 정의합니다.
# 서버와 같은 컴퓨터에서 실행한다면 '127.0.0.1' (localhost)을 사용합니다.
HOST = '127.0.0.1'
PORT = 9009

# 1. 소켓 객체 생성
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# 2. 서버에 연결
try:
    client_socket.connect((HOST, PORT))
    print("서버에 성공적으로 연결되었습니다.")
except ConnectionRefusedError:
    print("서버에 연결할 수 없습니다. 서버가 실행 중인지 확인하세요.")
    exit()

# 3. 무한 루프를 돌며 메시지 발신 및 수신
while True:
    # 사용자로부터 보낼 메시지 입력받기
    message = input("서버로 보낼 메시지: ")
    if message == 'exit':
        break

    # 서버로 메시지 발신
    client_socket.sendall(message.encode('utf-8'))
    
    # 서버로부터 메시지 수신
    data = client_socket.recv(1024).decode('utf-8')
    print(f"서버로부터 받은 메시지: {data}")

# 4. 소켓 닫기
client_socket.close()
print("클라이언트를 종료합니다.")