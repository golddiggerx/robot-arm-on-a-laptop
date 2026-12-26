# Robot arm on a laptop

Move a simulated SO-101 robot arm with Python. No hardware and no GPU needed.

Want a look before installing anything? [Open the arm in your browser](https://live.mujoco.org/?model=github:google-deepmind/mujoco_menagerie/main/robotstudio_so101/scene.xml) and drag the sliders.

## Setup

You need Python 3.11 or newer and git. Run this from the repo folder:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
git clone --depth 1 --filter=blob:none --sparse https://github.com/google-deepmind/mujoco_menagerie
git -C mujoco_menagerie sparse-checkout set robotstudio_so101
```

On Windows, activate with `.venv\Scripts\activate` instead.

The last two lines download only the SO-101 model, not the whole model collection.

## 1. Move the joints

```bash
python move.py
```

Sends a target angle to all six motors, runs two seconds of physics, and prints where each joint ended up:

```text
shoulder_pan target 0.6 actual 0.6
shoulder_lift target -0.5 actual -0.5
...
```

Angles are in radians. Change the `data.ctrl[:]` line to try your own pose.

## 2. Reach a point

```bash
python reach.py
```

Moves the hand to an x, y, z point in meters (forward, left, up), using the arm's Jacobian to work out the joint angles:

```text
distance to target: 0.0 mm
```

Now set `target` to `[0.6, 0.0, 0.2]` and run it again:

```text
distance to target: 205.06 mm
```

That point is outside the arm's reach. The script doesn't crash or warn you, so check the final distance before you trust a motion.

## See it move

```bash
python -m mujoco.viewer --mjcf=mujoco_menagerie/robotstudio_so101/scene.xml
```

This opens the arm in a window with a slider for each motor. It needs a display, so it won't work over plain SSH.

## Try next

- Make the hand draw a square and plot the error
- Map every point the arm can reach
- Train the arm to pick up a cube with [MuJoCo Playground](https://github.com/google-deepmind/mujoco_playground)
- Train on recorded demonstrations with [LeRobot](https://github.com/huggingface/lerobot)
- Build the real arm from the [SO-ARM100 repo](https://github.com/TheRobotStudio/SO-ARM100)

## Credits

- Simulator: [MuJoCo](https://github.com/google-deepmind/mujoco)
- Arm model: [MuJoCo Menagerie](https://github.com/google-deepmind/mujoco_menagerie), under its own license
- Arm design: [TheRobotStudio](https://github.com/TheRobotStudio/SO-ARM100)

The code in this repo is MIT licensed. Tested with Python 3.12 and MuJoCo 4.2.0 on Linux.
