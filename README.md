## 📌 Problem Statement

1. Build a Python program to display messages according to the temperature received from an assumed IoT system.
2. Accept maximum and minimum temperature limits from the user.
3. Generate random temperature values at every 2-second interval.
4. Compare the generated temperature with the limits and display appropriate messages.

---

## 💡 Approach

- The program takes minimum and maximum temperature limits as input from the user.
- It generates random temperature values using the `random` module.
- A loop runs 10 times to simulate continuous monitoring.
- The program compares each temperature reading with the given limits.
- It displays:
- ⚠ Alert if temperature is below minimum limit
- ⚠ Alert if temperature is above maximum limit
- ✅ Safe message if temperature is within range
- `time.sleep(2)` is used to create a 2-second delay between readings.

---

## 🛠 Technologies Used

- Python
- random module
- time module

---

## ▶ Sample Output

Enter Minimum Temperature Limit: 20
Enter Maximum Temperature Limit: 40

Temperature Monitoring System Started...

Current Temperature: 18.45 °C
⚠ ALERT: Temperature is BELOW minimum limit!

Current Temperature: 32.67 °C
✅ Temperature is within safe range.

Current Temperature: 45.12 °C
⚠ ALERT: Temperature is ABOVE maximum limit!

Monitoring Stopped.
