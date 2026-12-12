# 🎬 gRPC Distributed Cinematic Render Farm

## 📌 Project Overview
This project models the backend architecture of a high-performance, distributed microservice engine designed for computational-heavy workloads, specifically simulating a cinematic render farm. 

Moving beyond standard HTTP/REST APIs, this pipeline implements **gRPC (Google Remote Procedure Call)** and **Protocol Buffers** to achieve ultra-low latency, binary-serialized communication between a Master Node and a concurrent Worker Node fleet.

## 🛠️ Core Engineering Mechanics

* **Protocol Buffers (Protobuf):** Engineered mathematical network contracts (`.proto` files) to strongly type the data payloads. This ensures the Master and Worker nodes can serialize and deserialize complex visual-effects metadata (like resolution and volumetric profiles) into highly compressed binary streams rather than bloated JSON.
* **gRPC Server Implementation:** Deployed a local gRPC server utilizing a `ThreadPoolExecutor` to handle multiplexed, simultaneous network calls without blocking the main execution thread.
* **Concurrent Workload Distribution:** The Master Node functions as a parallel dispatcher, mapping an array of high-fidelity video chunks across 8 concurrent client threads, simulating a real-world MapReduce network topology used in massive photorealistic rendering pipelines.
* **Fault-Tolerant RPC Calls:** Implemented robust error handling via `grpc.RpcError` intercepts to ensure that if a worker node drops a frame packet, the main distributed thread pool does not crash.

## 🚀 Execution Instructions
1. Open the `.ipynb` file in **Google Colab**.
2. **Cell 1:** Installs the gRPC C++ compilation tools and generates the `render_farm.proto` interface definition file directly onto the Linux filesystem.
3. **Cell 2:** Executes the `protoc` compiler to translate the mathematical `.proto` contract into usable Python client stubs and server servicer classes.
4. **Cell 3:** Boots the backend gRPC Worker server as a daemonic background thread. The Master Node then unleashes 24 concurrent network RPC requests to render individual cinematic frames, aggregating the binary signatures into a final sequenced output.
