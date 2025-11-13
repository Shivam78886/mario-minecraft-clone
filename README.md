# Super Mario Clone (Pygame)

Minimal Super Mario-style prototype using Python and Pygame.

## Requirements
- macOS with Homebrew (for SDL2 dependencies)
- Python 3.10+ (virtualenv provided in project)

## Quick run
Activate the project's virtual environment and run:

```bash
source .venv/bin/activate
python main.py
```

Or run directly with the venv Python:

```bash
./.venv/bin/python main.py
```

## Troubleshooting
- If `pygame` fails to install with missing `SDL.h`, install dependencies with Homebrew:

```bash
brew install sdl2 sdl2_gfx sdl2_image sdl2_mixer sdl2_net sdl2_ttf
```

- If audio/music fails to play, ensure sound files exist or allow the game to synthesize a small sample theme.

## Next improvements
- Add sprite graphics for Mario, enemies, blocks, coins
- Implement coins, score, and HUD
- Add power-ups (mushroom, fire flower)
- Add sound effects and improved physics

Enjoy!
