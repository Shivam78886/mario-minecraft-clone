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

## Controls
- Left / Right arrow keys: move Mario
- Space or Up arrow: jump
- R: restart when game over
- N: skip to next level (debug)

## Run shortcuts
- Use the included helper script (it will activate venv if present):

```bash
./run.sh
```

## Contributing
If you want to expand the project locally:

1. Add art to `assets/sprites/` (PNG files)
2. Add sounds to `assets/sounds/` (.wav or .ogg)
3. Update sprite loaders in `sprites/*` to use images instead of procedural surfaces
4. Run the game and test: `./run.sh` or `./.venv/bin/python main.py`

If you want, I can:
- Replace placeholder shapes with proper sprite sheets and animations
- Implement coins and scoring
- Add a small test suite for core logic

---

Minimal completion: repo initialized, runnable, and documented.
