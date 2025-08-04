# 파이썬의 기본 라이브러리인 socket을 가져옵니다.
import socket

# 서버의 IP 주소와 사용할 포트 번호를 정의합니다.
# '0.0.0.0'은 모든 네트워크 인터페이스로부터의 연결을 허용한다는 의미입니다.
HOST = '0.0.0.0'
PORT = 9009

# 1. 소켓 객체 생성
# AF_INET은 IPv4 주소 체계를, SOCK_STREAM은 TCP 통신을 의미합니다.
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# 2. IP 주소와 포트 바인딩
server_socket.bind((HOST, PORT))

# 3. 클라이언트 연결 대기 시작
server_socket.listen()
print(f"서버가 {PORT} 포트에서 연결을 기다리는 중...")

# 4. 클라이언트 연결 수락
# accept() 함수는 클라이언트가 접속할 때까지 계속 대기합니다.
client_socket, addr = server_socket.accept()
print(f"{addr} 에서 클라이언트가 접속했습니다.")

# 5. 무한 루프를 돌며 메시지 수신 및 발신
while True:
    # 클라이언트로부터 메시지 수신
    # 1024는 한 번에 받을 데이터의 최대 크기(바이트)입니다.
    # .decode()는 수신한 바이트 데이터를 문자열로 변환하는 과정입니다.
    data = client_socket.recv(1024).decode('utf-8')
    if not data: # 클라이언트가 연결을 끊으면 빈 데이터가 수신됩니다.
        break
    print(f"클라이언트로부터 받은 메시지: {data}")

    # 클라이언트로 다시 메시지 발신
    # .encode()는 보낼 문자열을 바이트 데이터로 변환하는 과정입니다.
    client_socket.sendall(data.encode('utf-8'))

# 6. 소켓 닫기
client_socket.close()
server_socket.close()
print("서버를 종료합니다.")