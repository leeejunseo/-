import mujoco
import mujoco.viewer

model = mujoco.MjModel.from_xml_path('C:/ROKAFA/Spirob-Public/extensions/multi-robot-array/output/_preview_robot_array.xml')
data = mujoco.MjData(model)

# 1. 텐던 그룹화 제어 (이건 잘 작동하니까 유지합니다)
m1_id = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_ACTUATOR, 'r1_act1')
m2_id = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_ACTUATOR, 'r1_act2')

group1_ids = []
group2_ids = []
for i in range(1, 7):
    group1_ids.append(mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_ACTUATOR, 'r' + str(i) + '_act1'))
    group2_ids.append(mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_ACTUATOR, 'r' + str(i) + '_act2'))
    group2_ids.append(mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_ACTUATOR, 'r' + str(i) + '_act3'))

def grouped_control_cb(m, d):
    val1 = d.ctrl[m1_id]
    val2 = d.ctrl[m2_id]
    for gid in group1_ids: d.ctrl[gid] = val1
    for gid in group2_ids: d.ctrl[gid] = val2

mujoco.set_mjcb_control(grouped_control_cb)
mujoco.viewer.launch(model, data)
