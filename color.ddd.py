import cv2
import numpy as np
import serial
import  time

ser = serial.Serial('COM5', baudrate=115200, timeout=1)
time.sleep(2)



camera = cv2.VideoCapture(0, cv2.CAP_DSHOW)

while True:
    _, img = camera.read()


    if ser.in_waiting > 0:
        sensor_value = ser.readline().decode('utf-8').strip()
    else:
        sensor_value = "N/A"

    cv2.putText(img, f"{sensor_value}", (30, 50),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

    cv2.imshow('img', img)


    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

camera.release()
cv2.destroyAllWindows()