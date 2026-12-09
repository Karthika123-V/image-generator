
import torch
import os
from datetime import datetime
import gradio as gr
from diffusers import StableDiffusionPipeline

# Load Stable Diffusion model
model_id = "stable-diffusion-v1-5/stable-diffusion-v1-5"

pipe = StableDiffusionPipeline.from_pretrained(
    model_id,
    torch_dtype=torch.float16,
    use_safetensors=True
)

pipe.enable_attention_slicing()
pipe.enable_model_cpu_offload()

print("Model loaded successfully!")

# Create output folder
os.makedirs("output", exist_ok=True)

# Image generation function

def generate_image(prompt, negative_prompt, steps, guidance):
    image = pipe(
        prompt=prompt,
        negative_prompt=negative_prompt,
        num_inference_steps=steps,
        guidance_scale=guidance
    ).images[0]

    filename = datetime.now().strftime("image_%Y%m%d_%H%M%S.png")
    image_path = os.path.join("output", filename)
    image.save(image_path)

    return image


# Gradio interface

app = gr.Interface(
    fn=generate_image,
    inputs=[
        gr.Textbox(label="Enter your prompt"),
        gr.Textbox(
            label="Negative Prompt",
            placeholder="blurry, low quality, distorted..."
        ),
        gr.Slider(10, 50, value=25, step=5, label="Inference Steps"),
        gr.Slider(1, 15, value=7.5, step=0.5, label="Guidance Scale")
    ],
    outputs=gr.Image(label="Generated Image"),
    title="AI Image Generator",
    description="Create images using Stable Diffusion AI."
)

app.launch()
