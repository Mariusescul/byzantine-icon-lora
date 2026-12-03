#!/bin/bash
# Requires: diffusers (cloned), accelerate, peft, datasets
# Dataset folder: images + metadata.jsonl (column "text")
cd diffusers/examples/dreambooth
DATA=/workspace/data/dataset
accelerate launch train_dreambooth_lora_sdxl.py \
  --pretrained_model_name_or_path=stabilityai/stable-diffusion-xl-base-1.0 \
  --pretrained_vae_model_name_or_path=madebyollin/sdxl-vae-fp16-fix \
  --dataset_name=$DATA --caption_column=text --instance_prompt="bzicon" \
  --output_dir=/workspace/lora_out --mixed_precision=fp16 \
  --resolution=1024 --center_crop --train_batch_size=1 --gradient_checkpointing \
  --learning_rate=1e-4 --lr_scheduler=constant --lr_warmup_steps=0 \
  --rank=16 --max_train_steps=1500 --checkpointing_steps=500 --seed=42
