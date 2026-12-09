---
title: AI Image Generator
emoji: 🎨
colorFrom: blue
colorTo: purple
sdk: gradio
app_file: main.py
pinned: false
---

# 🎨 AI Image Generator using Stable Diffusion

An AI-powered text-to-image generation application built using **Stable Diffusion 1.5**, Hugging Face Diffusers, and Gradio. This application transforms text descriptions into visually appealing images using deep learning.

## 🚀 Features

- **Text-to-Image Generation:** Generate images from natural language prompts.
- **Negative Prompts:** Specify unwanted elements to improve image output.
- **Customizable Inference Steps:** Control the number of denoising steps.
- **Guidance Scale:** Adjust how closely the generated image follows the prompt.
- **Custom Image Dimensions:** Choose image width and height.
- **Automatic Image Saving:** Save generated images in the `output` directory.
- **Interactive Web Interface:** Generate images through a simple Gradio interface.

## 🛠️ Technologies Used

- Python
- Stable Diffusion 1.5
- Hugging Face Diffusers
- PyTorch
- Transformers
- Gradio
- Pillow

## 🏗️ Project Structure

```text
image_generation_app/
│
├── main.py
├── requirements.txt
├── README.md
├── .gitignore
└── output/
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the project directory

```bash
cd image_generation_app
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

Windows:

```bash
.venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
python main.py
```

Open the local Gradio URL displayed in your terminal.

## 🧠 Model Information

**Model:** Stable Diffusion 1.5

**Model Repository:** [stable-diffusion-v1-5](https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5)

Stable Diffusion is a latent diffusion model that generates images from textual descriptions through an iterative denoising process.

## 📸 How to Use

1. Open the AI Image Generator application.
2. Enter a descriptive text prompt.
3. Add a negative prompt to exclude unwanted elements.
4. Adjust inference steps and guidance scale.
5. Select your preferred image dimensions.
6. Click the Generate button.
7. View and save your generated image.

## 📂 Output

Generated images are automatically stored in the `output/` directory in PNG format.

## ☁️ Deployment

This application is designed for deployment using [Hugging Face Spaces](https://huggingface.co/spaces) with the Gradio SDK.

## 🔮 Future Enhancements

- Multiple image generation.
- Image download functionality.
- Prompt history.
- Image style selection.
- Improved user interface.
- Additional pretrained diffusion models.

## 👩‍💻 Author

**Karthika V**

B.Tech – Artificial Intelligence and Data Science

## 📜 License

This project is developed for educational and learning purposes. Refer to the Stable Diffusion model repository for its model license and usage conditions.