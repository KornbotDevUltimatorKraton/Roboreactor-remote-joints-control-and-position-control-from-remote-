import math
import time

from roboreactor import RoboReactor

client = RoboReactor(
    email="kornbot380@hotmail.com",
    project_name="Hexbot_construction",
    secret_token="secret_rr_lrJCwhEY6bjLmugjXN0f_u2zipUQIXGhlJNlUY9afv6grMw3fRzNiIIw_dCoYBOc0EzS_9-Jdmw39pcZjrHSdA"
)

# =========================
# WALKING PARAMETERS
# =========================

GAIT_FREQUENCY = 0.8

HIP_SWING_AMPLITUDE = 35.0
KNEE_AMPLITUDE = 25.0
BODY_SWAY_AMPLITUDE = 8.0

UPDATE_RATE = 0.02

# =========================
# MAIN PROCEDURAL WALK LOOP
# =========================

while True:

    t = time.time()

    # Master walking phase
    phase = 2 * math.pi * GAIT_FREQUENCY * t

    # =========================
    # RIGHT LEG
    # =========================

    R11 = BODY_SWAY_AMPLITUDE * math.sin(
        phase + math.pi / 2
    )

    R12 = HIP_SWING_AMPLITUDE * math.sin(
        phase
    )

    R13 = KNEE_AMPLITUDE * max(
        0,
        math.sin(phase)
    )

    R14 = -0.5 * R13

    # =========================
    # LEFT LEG
    # Opposite phase for walking
    # =========================

    left_phase = phase + math.pi

    L11 = BODY_SWAY_AMPLITUDE * math.sin(
        left_phase + math.pi / 2
    )

    L12 = HIP_SWING_AMPLITUDE * math.sin(
        left_phase
    )

    L13 = KNEE_AMPLITUDE * max(
        0,
        math.sin(left_phase)
    )

    L14 = -0.5 * L13

    # =========================
    # WHOLE ROBOT TARGETS
    # =========================

    my_joint_targets = {

        # RIGHT LEG
        "R11": R11,
        "R12": R12,
        "R13": R13,
        "R14": R14,

        # LEFT LEG
        "L11": L11,
        "L12": L12,
        "L13": L13,
        "L14": L14,

        # Arm stabilization
        "Rarm1": 90.0
    }

    # =========================
    # SEND MOTION
    # =========================

    client.send_navigation_control(

        x=0.8,
        y=0.0,
        z=0.0,

        roll_deg=0.0,
        pitch_deg=0.0,
        yaw_deg=0.0,

        joint_targets_deg=my_joint_targets,

        robot_name="Hexbot_construction"
    )

    # Stable update rate
    time.sleep(UPDATE_RATE)

