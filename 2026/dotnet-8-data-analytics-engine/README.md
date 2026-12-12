# 🔷 C# .NET 8: Real-Time Crypto Analytics Pipeline (Linux/CLI)

## 📌 Project Overview
This project demonstrates the ability to deploy enterprise-grade **C# and .NET 8.0** code within a cloud-based Linux environment (Google Colab). Moving beyond standard Python data science, this project engineers an asynchronous data pipeline using the .NET CLI. 

It programmatically queries live REST APIs, deserializes JSON payloads into immutable Record types, and performs in-memory data analytics using LINQ. By bypassing standard interactive kernels and compiling directly via the CLI, this project mirrors how modern .NET microservices are containerized and deployed in real-world Docker/Linux environments.

## 🛠️ Core Engineering Mechanics

* **Linux SDK Deployment (.NET CLI):** Engineered shell scripts to install the Microsoft package repository, download the .NET 8 SDK, and initialize/compile a console application (`dotnet new`, `dotnet run`) entirely within an Ubuntu Linux cloud instance.
* **Asynchronous Programming (`async/await`):** Utilized `HttpClient` to perform non-blocking asynchronous HTTP GET requests to the CoinGecko REST API, ensuring efficient thread utilization.
* **Modern C# Typing & Serialization:** Leveraged C# 9.0+ `record` types for immutable data modeling and `System.Text.Json` for high-performance, attribute-mapped JSON deserialization.
* **Language Integrated Query (LINQ):** Demonstrated advanced, declarative data transformations and aggregations (filtering, ordering, grouping, and mathematical averaging) entirely in-memory using LINQ extension methods.

## 🚀 Execution Instructions
1. Open the `.ipynb` file in **Google Colab** (Leave the runtime as the default Python/Linux environment).
2. **Cell 1:** Run the bash script to download the Microsoft repository, install the .NET 8.0 SDK, and initialize the `CryptoEngine` workspace.
3. **Cell 2:** Run the `%%writefile` command to generate the `Program.cs` file natively into the Linux file system.
4. **Cell 3:** Execute `!cd CryptoEngine && dotnet run` to compile and launch the C# application. The engine will asynchronously fetch live market data, parse the JSON, and output a formatted, LINQ-analyzed terminal report.
