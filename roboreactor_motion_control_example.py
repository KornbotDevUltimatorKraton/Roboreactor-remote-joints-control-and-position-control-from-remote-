from roboreactor import RoboReactor 
client = RoboReactor( 
    email="kornbot380@hotmail.com", 
    project_name="construction_hexbot", 
    secret_token="secret_rr_lrJCwhEY6bjLmugjXN0f_u2zipUQIXGhlJNlUY9afv6grMw3fRzNiIIw_dCoYBOc0EzS_9-Jdmw39pcZjrHSdA" ) 
joint_feedback = { "R31": { 
        "angle_deg":0 
        },
       "R32":{
        "angle_deg":0
      },
      "L12":{
         "angle_deg":20
      },
      "L22":{
         "angle_deg":30
      },
      "L32":{
       "angle_deg":20
      },
     "Rarm11":{
     "angle_deg":-20
    }
      
    }  
response = client.update_feedback_sensors(joint_feedback) 
print(response)
