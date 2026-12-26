import mujoco
import numpy as np

model = mujoco.MjModel.from_xml_path("mujoco_menagerie/robotstudio_so101/scene.xml")
data = mujoco.MjData(model)
hand = model.site("gripperframe").id

target = np.array([0.25, 0.10, 0.15])   # meters: forward, left, up
jac = np.zeros((3, model.nv))
goal = data.qpos.copy()

while data.time < 5.0:
    mujoco.mj_forward(model, data)
    error = target - data.site_xpos[hand]
    mujoco.mj_jacSite(model, data, jac, None, hand)
    J = jac[:, :5]                       # leave the gripper alone
    step = J.T @ np.linalg.solve(J @ J.T + 1e-3 * np.eye(3), error)
    goal[:5] += 0.05 * step
    goal[:] = np.clip(goal, *model.actuator_ctrlrange.T)
    data.ctrl[:] = goal
    mujoco.mj_step(model, data)

print("distance to target:", round(float(np.linalg.norm(error)) * 1000, 2), "mm")
