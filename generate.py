import torch
from diffusers import StableDiffusionXLPipeline, AutoencoderKL

vae = AutoencoderKL.from_pretrained("madebyollin/sdxl-vae-fp16-fix", torch_dtype=torch.float16)
pipe = StableDiffusionXLPipeline.from_pretrained(
    "stabilityai/stable-diffusion-xl-base-1.0", vae=vae, torch_dtype=torch.float16
).to("cuda")

subjects = ["Saint Michael", "Saint Nicholas", "Nativity"]
seeds = [11, 22, 33]

def gen(prompt, seed, name):
    g = torch.Generator("cuda").manual_seed(seed)
    pipe(prompt, num_inference_steps=30, guidance_scale=7, generator=g).images[0].save(name)

# BEFORE: base model, no LoRA
for i, (s, seed) in enumerate(zip(subjects, seeds)):
    gen(f"byzantine orthodox icon painting, {s}, gold leaf background, egg tempera on wood", seed, f"before_{i}.png")

# AFTER: with LoRA and trigger word
pipe.load_lora_weights("Mariusescul/byzantine-icon-style-sdxl-lora")
for i, (s, seed) in enumerate(zip(subjects, seeds)):
    gen(f"bzicon, byzantine orthodox icon painting, {s}, gold leaf background, egg tempera on wood", seed, f"after_{i}.png")
