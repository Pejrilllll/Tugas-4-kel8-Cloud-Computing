import grpc

# Import file yang di-generate
import helloworld_pb2
import helloworld_pb2_grpc

def client():
    # Buat koneksi ke server
    with grpc.insecure_channel('localhost:50051') as channel:
        # Buat "stub" (objek klien)
        stub = helloworld_pb2_grpc.GreeterStub(channel)
        
        # Panggil fungsi RPC "SayHello"
        response = stub.SayHello(helloworld_pb2.HelloRequest(name='Kelompok 8'))
        
        # Cetak balasan dari server
        print(f"Server membalas: {response.message}")

if __name__ == '__main__':
    client()