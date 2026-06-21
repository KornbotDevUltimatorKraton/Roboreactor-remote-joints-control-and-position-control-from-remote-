import math
from roboreactor import RoboReactor

client = RoboReactor( 
    email="kornbot380@hotmail.com", 
    project_name="construction_hexbot", 
    secret_token="secret_rr_lrJCwhEY6bjLmugjXN0f_u2zipUQIXGhlJNlUY9afv6grMw3fRzNiIIw_dCoYBOc0EzS_9-Jdmw39pcZjrHSdA" )

# 2. Define your joint targets in DEGREES
# The client will automatically convert these to radians before sending
my_joint_targets = {
    "R11": 0.0,    # Was 1.57 rad
    "R21": 0.0,    # Was 0.785 rad
    "R31": 0.0,    # Was -0.523 rad
    "L32":60.0,
    "Rarm1":90.0 
}

# 3. Send the navigation control
# Orientation (roll, pitch, yaw) is also expected in degrees
response = client.send_navigation_control(
    x=0.8, 
    y=0.0, 
    z=0.0, 
    roll_deg=0.0, 
    pitch_deg=0.0, 
    yaw_deg=0.0, 
    joint_targets_deg=my_joint_targets, # Pass degrees here
    robot_name="Hexbot_construction"
)

# 4. Handle the response
if response:
    print("Navigation command sent successfully!")
else:
    print("Failed to send navigation command.")
