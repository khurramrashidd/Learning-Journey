# ⚙️ Mini-Celery: Distributed Task Queue & Worker Pool

## 📌 Project Overview
This project is a custom-built, asynchronous **Distributed Task Queue and Job Broker**, engineered entirely from scratch using Python's standard library. It simulates the core backend architecture of industry-standard tools like Celery, RabbitMQ, and AWS SQS.

The system demonstrates advanced Software Engineering principles, focusing specifically on OS-level multithreading, thread-safe memory management, concurrent job execution, and backend fault tolerance.

## 🛠️ Core Engineering Concepts Demonstrated
* **Concurrency & Multithreading:** Deployed a scalable pool of `WorkerNode` threads that run asynchronously, constantly polling the broker for background tasks without blocking the main execution thread.
* **Thread Safety & Race Conditions:** Utilized Python's `queue.Queue` and explicit `threading.Lock()` mechanics to prevent race conditions when multiple worker nodes attempt to read tasks or update system metrics simultaneously.
* **Fault Tolerance (Retry Logic):** Engineered a self-healing pipeline where workers randomly simulate network/database timeouts. Failed tasks are dynamically intercepted, their retry count is incremented, and they are re-queued for processing.
* **Dead Letter Queue (DLQ) Architecture:** Designed a fallback mechanism for "poison pill" tasks. If a task exceeds its maximum retry threshold (3 failures), it is safely routed to an isolated DLQ for manual developer inspection, preventing infinite loops and queue clogging.

## 🏗️ System Architecture
1. **The Message Broker:** The central nervous system. It holds the thread-safe queue, the DLQ, and the system metric locks.
2. **The Producer:** A simulation script that injects high-volume payloads (e.g., "Process_User_Data") into the broker, tagging them with unique UUIDs.
3. **The Worker Pool:** A dynamic array of Daemonic threads that consume payloads, execute arbitrary logic, handle random error states, and report status back to the broker using `task_done()` signals.

## 🚀 How to Run the Engine
1. Open the `.ipynb` file in **Google Colab** (or run the script in any local Python environment).
2. Execute the cell.
3. Watch the terminal output as the four concurrent workers immediately boot up, grab tasks from the broker in real-time, handle simulated failures, trigger retries, and eventually perform a graceful thread shutdown once the queue is exhausted.
