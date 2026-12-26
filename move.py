import mujoco

model = mujoco.MjModel.from_xml_path("mujoco_menagerie/robotstudio_so101/scene.xml")
data = mujoco.MjData(model)

# six motors: pan, lift, elbow, wrist flex, wrist roll, gripper
data.ctrl[:] = [0.6, -0.5, 0.5, 0.4, 0.0, 1.0]

while data.time < 2.0:
    mujoco.mj_step(model, data)

for i in range(model.nu):
    print(model.actuator(i).name, "target", data.ctrl[i], "actual", round(data.qpos[i], 3))
