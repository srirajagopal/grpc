import grpc

# Import the generated gRPC code
import greet_pb2
import greet_pb2_grpc

def run():
    """Runs the gRPC client."""
    # Create a gRPC channel to the server
    with grpc.insecure_channel('localhost:50051') as channel:
        # Create a stub (client)
        stub = greet_pb2_grpc.GreeterStub(channel)
        
        # Send a greeting message
        message = "Hello, gRPC World!"
        print(f"Sending greeting: {message}")
        
        try:
            # Make the gRPC call
            response = stub.EchoGreeting(greet_pb2.GreetingRequest(message=message))
            print(f"Received response: {response.echoed_message}")
        except grpc.RpcError as e:
            print(f"RPC failed: {e.code()}: {e.details()}")

if __name__ == '__main__':
    run()


