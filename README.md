# NEON RUSH 3D — Streamlit Car Racing Game

A browser-based 3D-style arcade racing game embedded in Streamlit. It includes:
- Three.js WebGL 3D scene, night city, neon roadside lights and traffic
- Keyboard controls: Arrow keys or WASD; Space for nitro
- Mobile touch controls: left, right, accelerate, brake and nitro
- Speed, score and locally saved best score
- Pause, restart and how-to-play menu

## Run locally

```bash
python -m venv .venv
```

Windows:
```bash
.venv\Scripts\activate
```

macOS/Linux:
```bash
source .venv/bin/activate
```

Install and run:
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Deploy on Streamlit Community Cloud

1. Create a GitHub repository, e.g. `neon-rush-3d`.
2. Upload `app.py`, `game.html`, `requirements.txt`, `README.md`, and `.gitignore`.
3. Open https://share.streamlit.io/ and sign in with GitHub.
4. Select your repository and branch (`main`).
5. Set **Main file path** to `app.py`.
6. Click **Deploy**.

## Controls

- Steer: Left/Right arrows or A/D
- Accelerate: Up arrow or W
- Brake: Down arrow or S
- Nitro: Space
- Pause/resume: Pause button or Escape
- Mobile: press and hold the on-screen controls

## Notes

- The 3D scene uses Three.js from jsDelivr CDN, so the browser needs internet access to load the 3D engine.
- The best score is stored in the browser's local storage, on that device/browser only.
- This is an arcade-style prototype, not a full commercial racing simulator. Performance depends on the device and browser.
