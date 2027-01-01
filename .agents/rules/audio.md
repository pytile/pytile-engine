---
trigger: glob
globs: "**/audio*.py, **/synth*.py"
---
- Generate SFX/music procedurally as `float32` `numpy` waveforms (sine/square/noise + ADSR envelope).
- Never request external `.wav`/`.mp3` assets.