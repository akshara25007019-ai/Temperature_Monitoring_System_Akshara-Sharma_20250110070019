# Temperature Monitoring System
# This program simulates an IoT temperature monitoring system

import random      # To generate random temperature values
import time        # To create 2-second delay

# Accept minimum and maximum temperature limits from user
min_limit = float(input("Enter Minimum Temperature Limit: "))
max_limit = float(input("Enter Maximum Temperature Limit: "))

print("\nMonitoring Temperature...\n")

# Run monitoring for 10 readings (you can change range if needed)
for i in range(10):
    
    # Generate random temperature between -10 and 50
    temperature = round(random.uniform(-10, 50), 2)
    
    print("Current Temperature:", temperature, "°C")
    
    # Compare temperature with limits
    if temperature < min_limit:
        print("ALERT! Temperature is BELOW minimum limit!\n")
    elif temperature > max_limit:
        print("ALERT! Temperature is ABOVE maximum limit!\n")
    else:
        print("Temperature is within safe limits.\n")
    
    # Wait for 2 seconds before next reading
    time.sleep(2)