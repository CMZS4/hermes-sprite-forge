"""
Art Director ajani: Kimi K2.6 vision ile sprite degerlendirir.
"""
import os
import base64
import json
from pathlib import Path
from openai import OpenAI


def _encode_image(image_path: str) -> str:
    with open(image_path, "rb") as f:
        return base64.b64encode(f.read()).decode("utf-8")


def _get_client() -> OpenAI:
    api_key = os.getenv("KIMI_API_KEY")
    if not api_key:
        raise RuntimeError("KIMI_API_KEY bulunamadi! .env'i kontrol edin.")
    return OpenAI(
        api_key=api_key,
        base_url="https://api.moonshot.ai/v1"
    )


ART_DIRECTOR_SYSTEM = """You are a strict art director for a pixel art game project.
You evaluate sprites against a style sheet and give honest, specific feedback.
You always respond in valid JSON format with: score (1-10), passes (boolean), feedback (string), specific_issues (list).
Be concise. Output ONLY the JSON object, no other text or reasoning before or after."""


def evaluate_sprite(image_path: str, style_sheet: str, sprite_name: str = "unknown") -> dict:
    client = _get_client()

    image_b64 = _encode_image(image_path)
    image_url = f"data:image/png;base64,{image_b64}"

    user_message = f"""Evaluate this pixel art sprite (name: "{sprite_name}") against the style sheet.

STYLE SHEET:
{style_sheet}

Score 1-10 (10 = perfect). Passes if score >= 7.

Output ONLY this JSON, nothing else:
{{
  "score": <1-10>,
  "passes": <true|false>,
  "feedback": "<one sentence>",
  "specific_issues": ["<issue>", "<issue>"]
}}"""

    response = client.chat.completions.create(
        model="kimi-k2.6",
        messages=[
            {"role": "system", "content": ART_DIRECTOR_SYSTEM},
            {"role": "user", "content": [
                {"type": "image_url", "image_url": {"url": image_url}},
                {"type": "text", "text": user_message}
            ]}
        ],
        temperature=1,
        max_tokens=4000
    )

    msg = response.choices[0].message
    content = (msg.content or "").strip()

    # K2.6 cevabi reasoning_content'te de olabilir
    if not content and hasattr(msg, "reasoning_content"):
        reasoning = (msg.reasoning_content or "").strip()
        if "{" in reasoning:
            start = reasoning.find("{")
            end = reasoning.rfind("}")
            if end > start:
                content = reasoning[start:end+1]

    # ```json ... ``` sarmasi varsa temizle
    if content.startswith("```"):
        lines = content.split("\n")
        if lines[-1].startswith("```"):
            content = "\n".join(lines[1:-1])
        else:
            content = "\n".join(lines[1:])

    try:
        result = json.loads(content)
    except json.JSONDecodeError as e:
        return {
            "score": 0,
            "passes": False,
            "feedback": f"JSON parse hatasi: {e}",
            "specific_issues": [f"Ham cevap: {content[:300]}"]
        }

    return result


if __name__ == "__main__":
    from dotenv import load_dotenv
    load_dotenv(os.path.expanduser("~/.hermes/.env"))

    test_style_sheet = """
STYLE: Dark fantasy dungeon crawler enemies
CANVAS: 64x64 pixels
PALETTE (6 colors max):
- Dark green (skin/flesh)
- Light green (highlights)
- Black (1-pixel outline only)
- Red (blood/eyes)
- White (bone/teeth)
- Brown (tattered cloth)
RULES:
- Strong 1-pixel black outline
- Flat shading, no gradients
- Hunched/decaying postures preferred
- No background colors (white or transparent only)
"""

    sprite_path = "output/test_zombie.png"
    if not Path(sprite_path).exists():
        print(f"Test sprite bulunamadi: {sprite_path}")
        exit(1)

    print(f"Sprite degerlendiriliyor: {sprite_path}")
    print("Bekleyin (~30-60 saniye)...\n")

    result = evaluate_sprite(sprite_path, test_style_sheet, sprite_name="zombie")

    print("=" * 60)
    print(f"PUAN: {result['score']}/10")
    print(f"GECTI MI: {result['passes']}")
    print(f"YORUM: {result['feedback']}")
    print(f"SPESIFIK SORUNLAR:")
    for issue in result.get('specific_issues', []):
        print(f"  - {issue}")
    print("=" * 60)
