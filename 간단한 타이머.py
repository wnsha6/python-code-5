import time

sec = int(input("몇 초 타이머를 맞출까요? "))
for i in range(sec, 0, -1):
    print(i)
    time.sleep(1)
print("⏰ 타이머 끝!")
