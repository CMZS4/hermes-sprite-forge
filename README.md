# ChainSprite Forge

> Style-locked pixel art sprite generation through agent-on-agent critique.

Two AI agents collaborate to produce visually consistent game sprite packs:

- **Artist Agent** (Kimi K2.6): writes prompts, calls image generation via Replicate
- **Art Director Agent** (Kimi K2.6 vision): evaluates output against a style sheet, returns score and specific issues

When the artist falls short of the style, the director sends back issues. The artist revises. Loop until the sprite passes (score >= 7) then move to the next sprite.

The result: a coherent sprite pack where every asset shares the same palette, outline rules, proportions, and silhouette language.

## Built for HackHermes 2026 - Nous Research Creative Hackathon

- Track: Creative + Kimi Track
- LLM: Kimi K2.6 (text + vision)
- Image generation: retro-diffusion/rd-plus on Replicate

## Status

Work in progress.

- [x] Sprite generation (Replicate integration)
- [x] Art Director evaluation (Kimi K2.6 vision)
- [ ] Artist revision loop (feedback to improved prompt)
- [ ] Main orchestration loop (15 sprites x up to 5 attempts)
- [ ] HTML viewer for results
