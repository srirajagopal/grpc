.PHONY: install generate run-server run-client clean

# Install required packages
install:
	pip install -r requirements.txt

# Generate Python code from protobuf
generate:
	python -m grpc_tools.protoc \
		--python_out=. \
		--grpc_python_out=. \
		--proto_path=. \
		greet.proto

# Run the server
run-server:
	python server.py

# Run the client
run-client:
	python client.py

# Clean generated files
clean:
	rm -f greet_pb2.py greet_pb2_grpc.py

# Setup everything (install + generate)
setup: install generate
