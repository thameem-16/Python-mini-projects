import time

print(time.strftime("%H:%M"))
alram_time=input("Enter your alarm Time (HH/MM): ")
while alram_time!=time.strftime("%H:%M"):
    time.sleep(1)     
print("TIME TO STUDY")
       