# Autonomous Disaster Rescue Robot

<table>
  <tr><th colspan="2">Project Leaders</th></tr>
  <tr><th>Name</th><th>Roll No.</th></tr>
  <tr><td>Abdul Rafay Zia</td><td>F23BARIN1E02091</td></tr>
  <tr><td>Uzair Younas</td><td>F23BARIN1E02056</td></tr>
  <tr><td colspan="2">&nbsp;</td></tr>
  <tr><th colspan="2">Participants</th></tr>
  <tr><th>Name</th><th>Roll No.</th></tr>
  <tr><td>Absham</td><td>F23BARIN1E0283</td></tr>
  <tr><td>Syed Zain</td><td>F23BARIN1E0287</td></tr>
  <tr><td>Hassan Nisar Rao</td><td>F23BARIN1E0297</td></tr>
</table>

A semester-project PyBullet simulation of a differential-drive robot that maps a damaged site, plans with A*, identifies simulated victims, and returns to base.

## Trained victim model

The detector proposes magenta regions from the camera image, then scores each region using a trained multilayer perceptron (MLP) on its normalized silhouette. Depth is used to estimate the accepted region's position. The model weights are included in `assets/models/victim_shape_mlp.npz`.

This is a **simulation-only, colour-assisted shape classifier**. It is not a general human detector. It needs the simulator's magenta victim marker and can miss unmarked people. It has not been validated on real camera images. See `docs/MODEL_GUIDE.md` and `docs/MODEL_TRAINING_RESULTS.json`.

![Rendered model preview](docs/model_preview.png)

## Run on Windows 10/11 (64-bit)

Clone the repository or extract the ZIP to a short local folder. Open the project folder containing `setup_windows.bat` and run:

    setup_windows.bat
    run_sensor_test.bat
    run_demo.bat
    run_tests.bat

Setup needs an internet connection. The included Windows setup uses micromamba and conda-forge. The GUI may depend on your graphics driver. Use `run_headless.bat` if the GUI does not open.

After setup, from Command Prompt:

    call _env.bat
    .venv\python.exe main.py --mode demo
    .venv\python.exe main.py --mode random --seed 42 --headless
    .venv\python.exe main.py --sensor-test
    .venv\python.exe -m pytest

Keys are P to pause, C for camera, L for LiDAR rays, M for map, and Esc to exit. Results are saved in `results/` and logs in `logs/`.

**Roman Urdu** — Project folder kholein aur pehle `setup_windows.bat` chalayein. Setup ke baad `run_demo.bat` se simulation aur `run_tests.bat` se tests chalenge. Pehli setup ke liye internet chahiye.

## Repository layout

| Path | Contents |
|---|---|
| `rescue_robot/` | Simulation, sensors, navigation and mission control |
| `assets/` | Robot URDF, trained model and synthetic features |
| `tools/` | Model training and preview scripts |
| `tests/` | Automated tests |
| `docs/` | Project report, setup, model guide and viva notes |
| `results/` | Example mission and sensor outputs |

## Validation

See `docs/VALIDATION.md` for the included validation record. The recorded model metrics use synthetic candidates and do not measure real-world human detection. The earlier colour-only report is identified in `docs/PROJECT_REPORT.md`.

The Windows headless verification passed 24 automated tests and all four sensor checks. The interactive GUI and double-click setup were not verified in that check.

## Scope

The map is built from simulated LiDAR. Robot pose is supplied by the simulator, the world is mostly flat, hazards are simulated, and the expected victim count is supplied in configuration. A rescue is a simulated event. There is no physical hardware or SLAM localisation. The original project report in `docs/PROJECT_REPORT.md` describes the earlier colour-only version and its reported tests. The new model's measured results are in the model training report.
