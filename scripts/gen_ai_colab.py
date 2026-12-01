# Sinh ảnh AI cho Day 17 trên Google Colab (Runtime → Change runtime type → T4 GPU).
# Dán toàn bộ file này vào MỘT ô Colab rồi chạy. Mất khoảng 10–15 phút cho 40 ảnh.
# Kết quả: ai_raw.zip gồm 40 ảnh (8 ảnh × 5 nhóm) và provenance.json (model, prompt, seed).
#
# Model mặc định: Realistic Vision 5.1, một bản SD 1.5 tinh chỉnh cho ảnh chụp thật
# (giấy phép CreativeML OpenRAIL-M). Nếu không tải được thì đổi MODEL sang SD 1.5 gốc.

import subprocess, sys
subprocess.run([sys.executable, "-m", "pip", "install", "-q", "diffusers", "transformers", "accelerate"], check=True)

import json, os, shutil
import torch
from diffusers import AutoencoderKL, DPMSolverMultistepScheduler, StableDiffusionPipeline

MODEL = "SG161222/Realistic_Vision_V5.1_noVAE"   # hoặc "stable-diffusion-v1-5/stable-diffusion-v1-5"
VAE = "stabilityai/sd-vae-ft-mse"                # VAE cho bản noVAE; SD 1.5 gốc cũng dùng được
N_PER_GROUP = 8                                  # sinh dư để còn loại ảnh hỏng, sau đó giữ 4–6 ảnh/nhóm
W, H, STEPS, CFG = 768, 432, 30, 6.5

STYLE = "dashcam photo, view from car windshield, eye level, realistic, photograph, 35mm, natural colors"
NEGATIVE = ("cartoon, illustration, painting, 3d render, anime, deformed, distorted, disfigured, "
            "extra limbs, extra wheels, melted car, duplicate, blurry, watermark, text, logo, "
            "aerial view, top-down view")

PROMPTS = {
    "g1": "Vietnamese residential street, a parked city bus at the curb, a small child stepping out "
          "from behind the bus into the road, motorbikes parked, daytime",
    "g2": "Hanoi street at night, heavy rain, a pedestrian with umbrella crossing the road in front of the car, "
          "wet road reflections of street lights, cars ahead with tail lights",
    "g3": "narrow Vietnamese alley in daytime, parked cars along the side, people walking, "
          "small shops, electric wires overhead",
    "g4": "Vietnamese road in dense fog, a bus and cars ahead with headlights on, a person standing on the roadside, "
          "low visibility",
    "g5": "crowded Vietnamese city street at rush hour, buses, cars and pedestrians, "
          "Ho Chi Minh City, evening traffic",
}

vae = AutoencoderKL.from_pretrained(VAE, torch_dtype=torch.float16)
pipe = StableDiffusionPipeline.from_pretrained(MODEL, vae=vae, torch_dtype=torch.float16,
                                               safety_checker=None).to("cuda")
# Config gốc của Realistic Vision đặt algorithm_type="deis", không đi được với final_sigmas_type="zero",
# nên ghi đè rõ thành DPM++ 2M Karras.
pipe.scheduler = DPMSolverMultistepScheduler.from_config(
    pipe.scheduler.config, algorithm_type="dpmsolver++", solver_order=2,
    use_karras_sigmas=True, final_sigmas_type="sigma_min")

out = "ai_raw"
os.makedirs(out, exist_ok=True)
records = []
for group, scene in PROMPTS.items():
    prompt = f"{STYLE}, {scene}"
    for i in range(1, N_PER_GROUP + 1):
        seed = 1700 + 100 * int(group[1]) + i
        image = pipe(prompt, negative_prompt=NEGATIVE, width=W, height=H, num_inference_steps=STEPS,
                     guidance_scale=CFG, generator=torch.Generator("cuda").manual_seed(seed)).images[0]
        name = f"{group}_{i:02d}.png"
        image.save(f"{out}/{name}")
        records.append({"file": name, "group": group, "model": MODEL, "vae": VAE, "prompt": prompt,
                        "negative": NEGATIVE, "seed": seed, "steps": STEPS, "guidance_scale": CFG,
                        "size": [W, H], "scheduler": "DPM++ 2M Karras"})
        print(name, "seed", seed)

with open(f"{out}/provenance.json", "w", encoding="utf-8") as f:
    json.dump(records, f, ensure_ascii=False, indent=2)
shutil.make_archive("ai_raw", "zip", out)
print("Xong. Tải ai_raw.zip ở thanh Files bên trái.")
