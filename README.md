# Byzantine Icon Style – SDXL LoRA

Fine-tuning Stable Diffusion XL with LoRA on public-domain Byzantine / Orthodox icons.
Personal portfolio project: dataset curation, captioning, training on a rented GPU, evaluation.

Model: https://huggingface.co/Mariusescul/byzantine-icon-style-sdxl-lora

![before/after](before_after_grid.jpg)

## Pipeline
1. Dataset: 18 public-domain museum images (licenses in `sources.csv`)
2. `prepare.py`: trim borders, resize to max 1024 px
3. `captions.py`: one caption per image, prefix "bzicon, byzantine orthodox icon painting, ..."
4. `train.sh`: SDXL LoRA (rank 16, lr 1e-4, 1500 steps, batch 1, fp16) on 1x RTX 4090
5. `generate.py`: before/after comparison (same seed, with and without LoRA)

Training cost: under 1 USD of GPU time (about 1 hour).

## Results and limitations
The style transfers clearly (gold leaf, tempera texture, flat figures). Known issues:
- tight crops because of center-crop during training
- anatomy glitches and illegible text
- skin tones skew dark (dataset bias)

Planned v2: aspect-ratio bucketing, larger and more balanced dataset.

## License
Code: MIT. Model: CreativeML OpenRAIL++-M (inherited from SDXL).
Images are not redistributed; sources are listed in `sources.csv`.
