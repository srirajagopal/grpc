# Simple gRPC Client-Server Example

This is a simple gRPC example where a client sends a greeting message to a server, and the server echoes it back.

## Project Structure

- `greet.proto` - Protocol buffer definition file
- `server.py` - gRPC server implementation
- `client.py` - gRPC client implementation
- `requirements.txt` - Python dependencies
- `Makefile` - Build and run commands

## Setup

1. **Install dependencies:**
   ```bash
   make install
   ```

2. **Generate Python code from protobuf:**
   ```bash
   make generate
   ```

   Or run the complete setup:
   ```bash
   make setup
   ```

## Running the Example

1. **Start the server** (in one terminal):
   ```bash
   make run-server
   ```

2. **Run the client** (in another terminal):
   ```bash
   make run-client
   ```

## Manual Commands

If you prefer not to use the Makefile:

```bash
# Install packages
pip install -r requirements.txt

# Generate protobuf code
python -m grpc_tools.protoc \
    --python_out=. \
    --grpc_python_out=. \
    --proto_path=. \
    greet.proto

# Run server
python server.py

# Run client (in another terminal)
python client.py
```

## What Happens

1. The server starts and listens on port 50051
2. The client connects to the server and sends "Hello, gRPC World!"
3. The server receives the message and echoes it back with "Echo: " prefix
4. The client displays the echoed response

## Dependencies

- `grpcio` - gRPC Python implementation
- `grpcio-tools` - Protocol buffer compiler for gRPC
- `protobuf` - Protocol buffer runtime

## Cleanup

To remove generated files:
```bash
make clean
```


