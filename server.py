import grpc
from concurrent import futures
import time

# Import the generated gRPC code
import greet_pb2
import greet_pb2_grpc

class GreeterServicer(greet_pb2_grpc.GreeterServicer):
    """Implementation of the Greeter service."""
    
    def EchoGreeting(self, request, context):
        """Echoes back the greeting message."""
        print(f"Received greeting: {request.message}")
        return greet_pb2.GreetingResponse(
            echoed_message=f"Echo: {request.message}"
        )

def serve():
    """Starts the gRPC server."""
    # Create a gRPC server with a thread pool
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    
    # Add the Greeter service to the server
    greet_pb2_grpc.add_GreeterServicer_to_server(GreeterServicer(), server)
    
    # Listen on port 50051
    listen_addr = '[::]:50051'
    server.add_insecure_port(listen_addr)
    
    print(f"Starting gRPC server on {listen_addr}")
    server.start()
    
    try:
        # Keep the server running
        while True:
            time.sleep(86400)  # Sleep for 24 hours
    except KeyboardInterrupt:
        print("\nShutting down server...")
        server.stop(0)

if __name__ == '__main__':
    serve()
