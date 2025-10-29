import grpc
import time
from concurrent import futures

# Import file yang di-generate
import helloworld_pb2
import helloworld_pb2_grpc

# Buat kelas yang mewarisi dari ...Servicer
class Greeter(helloworld_pb2_grpc.GreeterServicer):

    # Implementasikan fungsi RPC "SayHello"
    def SayHello(self, request, context):
        print(f"Menerima permintaan dari: {request.name}")
        # Kembalikan pesan balasan
        return helloworld_pb2.HelloReply(message=f'Bonjour, {request.name}!')

def server():
    # Buat server
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    
    # Tambahkan implementasi Greeter ke server
    helloworld_pb2_grpc.add_GreeterServicer_to_server(Greeter(), server)
    
    # Jalankan server di port 50051
    server.add_insecure_port('[::]:50051')
    server.start()
    print("Server gRPC berjalan di port 50051...")
    
    try:
        while True:
            time.sleep(86400) # Tetap hidup
    except KeyboardInterrupt:
        server.stop(0)

if __name__ == '__main__':
    server()