# ⚡ PyRedis: Thread-Safe In-Memory Key-Value Store



## 📌 Project Overview
This project is a custom-engineered, in-memory caching system modeled after standard industry tools like Redis and Memcached. Built purely in Python without external frameworks, it demonstrates a deep understanding of low-level data structures, OS-level concurrency, and memory management.

## 🛠️ Core Engineering Mechanics

* **O(1) Time Complexity LRU Eviction:** Implemented a composite data structure merging a Hash Map (Dictionary) with a custom Doubly Linked List. This allows for constant-time `O(1)` insertions, deletions, and LRU (Least Recently Used) tracking, ensuring the cache safely evicts old data when capacity is breached.
* **Thread-Safe Concurrency (`threading.RLock`):** Engineered for highly concurrent backend environments. Read and write operations are safeguarded using Reentrant Locks, preventing critical race conditions when multiple client threads attempt to mutate the linked list pointers simultaneously.
* **Active TTL Garbage Collection:** Deployed an asynchronous background daemon thread that periodically sweeps memory space to identify and permanently delete expired key-value pairs (Time-To-Live logic), preventing memory leaks.
* **Graceful Degradation:** The daemon lifecycle is tied to a `shutdown()` method to ensure threads are safely joined and memory locks are released upon application termination.

## 🚀 Execution
The application includes a multithreaded simulation (`client_worker`) that spawns concurrent users rapidly firing random `GET` and `SET` operations at the server. It actively tests the capacity limits, triggers LRU pointer shifts, and proves the active TTL eviction thread works during runtime.
