# 🎨 AI Canvas: Text-to-Image Synthesizer

A lightning-fast web application that transforms natural language text prompts into high-quality images in seconds. Built using state-of-the-art Latent Diffusion models and wrapped in an interactive Gradio dashboard.

## 🌟 Features

* **Real-Time Generation:** Utilizes the highly optimized `sd-turbo` model to generate images in just 4 inference steps (compared to the standard 50 steps of traditional models).
* **Interactive Web Interface:** A clean, accessible Gradio UI that allows users to type prompts and view outputs without touching any code.
* **Compute Optimized:** Configured to run flawlessly on free-tier consumer GPUs (like the NVIDIA T4) utilizing `float16` precision memory management.

## 🛠️ Tech Stack

* **Language:** Python
* **Web Framework:** Gradio
* **Deep Learning Framework:** PyTorch
* **AI/ML Libraries:** Hugging Face `diffusers`, `transformers`, `accelerate`
* **Core Model:** Stability AI's `sd-turbo` (Stable Diffusion Turbo)

## 📸 Generated Art Gallery & UI Preview

<img width="1585" height="609" alt="image" src="https://github.com/user-attachments/assets/592d942e-1ec0-4409-a459-030379c235bf" />



## 🚀 How It Works (Latent Diffusion)

This application does not search the internet for images. It mathematically "paints" them from scratch using a process called **Latent Diffusion**:
1. The AI starts with a canvas of 100% pure visual static (Gaussian noise).
2. It processes the user's text prompt to understand the spatial and contextual meaning of the words.
3. Over a series of extremely rapid mathematical steps, it systematically removes the noise, guiding the static into a cohesive image that matches the prompt.

## 💻 Run it Yourself (Google Colab)

This project is designed to run in a Jupyter Notebook environment with GPU acceleration.

1. Open the `.ipynb` notebook in Google Colab.
2. Go to **Runtime > Change runtime type** and select **T4 GPU**.
3. Run the first cell to install the required dependencies.
4. Run the main application cell. Click the generated `gradio.live` public URL at the bottom to open your AI Canvas in a full browser window!
