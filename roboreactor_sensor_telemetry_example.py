from roboreactor import RoboReactor


client = RoboReactor( 
    email="kornbot380@hotmail.com", 
    project_name="construction_hexbot", 
    secret_token="secret_rr_lrJCwhEY6bjLmugjXN0f_u2zipUQIXGhlJNlUY9afv6grMw3fRzNiIIw_dCoYBOc0EzS_9-Jdmw39pcZjrHSdA" )

# 2. Prepare your sensor data
# The structure should match what the API expects for the 'sensor_payload'
my_sensor_data = {
    "BMS_sensor": {
        "main_pack": 100,
        "temp_sensor_5": 35.5
    },
    "Motion_sensor": {
        "imu_1": {"x": 6.05, "y": -0.02, "z": 1.0}
    }
}

# 3. Post the data
response = client.post_sensor_data(my_sensor_data)

# 4. Handle the response
if response:
    print("Data sent successfully:", response)
else:
    print("Failed to send sensor data.")
