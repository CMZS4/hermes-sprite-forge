"""
Replicate API ile pixel art sprite uretimi.
"""
import os
import urllib.request
from pathlib import Path
import replicate


def generate_sprite(prompt: str, style: str = "character_turnaround",
                    width: int = 64, height: int = 64,
                    output_path: str = None) -> str:
    """
    Verilen prompt ile bir pixel art sprite uretir.

    Args:
        prompt: Sprite icin metin prompt
        style: rd-plus model stili (character_turnaround, topdown_item, vs.)
        width: Pixel genisligi (16-384)
        height: Pixel yuksekligi (16-384)
        output_path: PNG kaydedilecek yol. None ise output/sprite.png

    Returns:
        Kaydedilen dosyanin tam yolu
    """
    output = replicate.run(
        "retro-diffusion/rd-plus",
        input={
            "prompt": prompt,
            "style": style,
            "width": width,
            "height": height,
            "num_images": 1
        }
    )

    if isinstance(output, list):
        image_url = str(output[0])
    else:
        image_url = str(output)

    if output_path is None:
        output_path = "output/sprite.png"

    output_dir = Path(output_path).parent
    output_dir.mkdir(parents=True, exist_ok=True)

    urllib.request.urlretrieve(image_url, output_path)
    return str(Path(output_path).absolute())


if __name__ == "__main__":
    # Modul direkt calistirilirsa basit test yap
    from dotenv import load_dotenv
    load_dotenv(os.path.expanduser("~/.hermes/.env"))
    os.environ["REPLICATE_API_TOKEN"] = os.getenv("REPLICATE_API_TOKEN")

    test_prompt = (
        "A pixel art skeleton warrior, dark fantasy, "
        "limited palette: bone white, dark gray armor, red eyes, "
        "1-pixel black outline. Holding rusted sword. Game enemy sprite."
    )

    print("Test sprite uretiliyor...")
    path = generate_sprite(test_prompt, output_path="output/test_skeleton.png")
    print(f"Kaydedildi: {path}")
