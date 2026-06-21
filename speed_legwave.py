import math 
import time 
from roboreactor import RoboReactor 
client = RoboReactor(
    email="roboreactorlimitedpartner1@gmail.com", 
    project_name="Hexpod_robot", 
    secret_token="secret_rr_YLTn1uDKN6le1v-ke_P7P2-ZMILoa_ssKnmyZFTkwy9QfJW87xOsfwu-LVQw2s3jpnubSlDzerb7Q04ck4W8Ag")    #"secret_rr_lrJCwhEY6bjLmugjXN0f_u2zipUQIXGhlJNlUY9afv6grMw3fRzNiIIw_dCoYBOc0EzS_9-Jdmw39pcZjrHSdA" )

frequency = 2
amplitude = 45.0
pi = math.pi  #Pi constant for calculations

while True:

    t = time.time()
    #Logic of gait selection based on the requirement of the brain module task processing with the local AI 
    leg_wave = amplitude * math.sin(
        2 * math.pi * frequency * t
    )
    distance  = (2*pi*0.4*leg_wave)/360
    print(f"Leg wave angle: {leg_wave:.2f} degrees, Distance: {distance:.4f} meters")
    
    my_joint_targets = {
        "Batterypackage":leg_wave if leg_wave > 0 and leg_wave < 20 else 0,
        "R12": leg_wave,
        "R13":  leg_wave if leg_wave < 0 and leg_wave > -30 else 0 ,
        "R14":-leg_wave if leg_wave > 0 and leg_wave < 0 else 0,
        "L12": leg_wave,
        "L13": leg_wave if leg_wave < 0 and leg_wave > -30 else 0,
        "L14":-leg_wave if leg_wave > 0 and leg_wave < 30 else 0,
        "R22":leg_wave if leg_wave > 4 and leg_wave < 30 else 0,
        "R23":leg_wave if leg_wave < 0 and leg_wave > -30 else 0,
        "R24":-leg_wave if leg_wave > 0 and leg_wave < 30 else 0,
        "R32":leg_wave,
        "R33":leg_wave if leg_wave < 0 and leg_wave > -30 else 0 ,
        "L22":leg_wave if leg_wave > 4 and leg_wave < 30 else 0,
        "L23":leg_wave if leg_wave < 0 and leg_wave > -30 else 0,
        "L24":-leg_wave if leg_wave > 0 and leg_wave < 30 else 0,
        "L32":leg_wave,
        "L33":leg_wave if leg_wave < 0 and leg_wave > -30 else 0,
        "L34":leg_wave if leg_wave > 0 and leg_wave < 30 else 0,
        #"Larm11":leg_wave,
        "Rarm1": 90.0

    }
    #for i in range(0,3):
    client.send_navigation_control(
        x=0.0,
        y=0.0,
        z=0.0,   #distance,

        roll_deg=0.0,
        pitch_deg=0.0,
        yaw_deg=0.0,

        joint_targets_deg=my_joint_targets,

        robot_name="Hexbot_construction"
      )
      #time.sleep(0.2)
