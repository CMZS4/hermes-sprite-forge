import os
import replicate
from dotenv import load_dotenv
from pathlib import Path
import urllib.request

load_dotenv(os.path.expanduser("~/.hermes/.env"))

token = os.getenv("REPLICATE_API_TOKEN")
if not token:
    print("HATA: REPLICATE_API_TOKEN bulunamadi!")
    exit(1)

print(f"Token bulundu: {token[:6]}...{token[-4:]}")

os.environ["REPLICATE_API_TOKEN"] = token

prompt = "A pixel art zombie creature, dark fantasy style, 6 color limited palette: dark green skin, light green highlights, black 1-pixel outline, red blood details, white bone, tattered brown cloth. Hunched posture, decaying flesh, single visible eye. Game-ready enemy sprite for dungeon crawler."

print("\nSprite uretiliyor, lutfen bekleyin...")

output = replicate.run(
    "retro-diffusion/rd-plus",
    input={
        "prompt": prompt,
        "style": "character_turnaround",
        "width": 64,
        "height": 64,
        "num_images": 1
    }
)

if isinstance(output, list):
    image_url = str(output[0])
else:
    image_url = str(output)

print(f"Sprite URL: {image_url}")

output_dir = Path("output")
output_dir.mkdir(exist_ok=True)
output_path = output_dir / "test_zombie.png"

urllib.request.urlretrieve(image_url, output_path)
print(f"\nSprite kaydedildi: {output_path.absolute()}")
