import streamlit as st

# 1. กำหนดค่าคงที่
#เขียนโค้ดที่นี่
oilcar = "รถยนต์ใช้น้ำมัน"
evcar = "รถไฟฟ้า"
fuelcar = 4
eleccar = 1
print ("อัตราค่าใช้จ่าย :")
print(f"- {oilcar}: {fuelcar} บาท/กม.")
print(f"- {evcar}: {eleccar} บาท/กม. ")

# 2. ฟังก์ชันหลักของแอป Streamlit
def main():
    #เขียนโค้ดตรงนี้
    print(f"คุณต้องการเดินทางรวม: {distance} กิโลเมตร")
while True :
  try:
    distance = float(input("ระยะทางที่ต้องการเดินทาง (กิโลเมตร): "))
    if distance > 0:
      break
    else:
      print("ระยะทางต้องเป็นตัวเลขไม่ติดลบ โปรดลองอีกครั้ง")
  except ValueError:
    print("ระยะทางต้องเป็นตัวเลขเท่านั้น โปรดลองอีกครั้ง")
print(f"คุณต้องการเดินทางรวม: {distance:.2f} กิโลเมตร")
while True:
  print("กรุณาเลือกยานพาหนะ")
  print(f"1: {oilcar} (อัตรา {fuelcar} บาท/กม.)")
  print(f"2: {evcar} (อัตรา {eleccar} บาท/กม.)")

  choose_car = input("กรุณาเลือก (1 หรือ 2): ")

  try:
    if choose_car in[1,2]:
      break
    if 1 <= choose_car <= 2:
      break
    else:
      print("ป้อนข้อมูลยานพาหนะไม่ถูกต้อง โปรดป้อนหมายเลข 1 หรือ 2 เท่านั้น")
  except ValueError:
      print("ป้อนข้อมูลยานพาหนะไม่ถูกต้อง โปรดป้อนหมายเลข 1 หรือ 2 เท่านั้น")

choose_cartext = "รถยนต์ใช้นํ้ามัน" if choose_car == 1 else "รถไฟฟ้า"
print(f"คุณเลือกยานพาหนะ: {choose_cartext}")
if choose_car == 1:
  cost = distance * fuelcar
  rate = fuelcar
elif choose_car == 2:
  cost = distance * eleccar
  rate = eleccar
  
  print("----------------------------------------------------------------")
  print("*** สรุปผลการคํานวณค่าใช้จ่าย ***")
  print(f"ระยะทาง: {distance:.2f} กิโลเมตร")
  print(f"ยานพาหนะ: {choose_cartext}")
  print(f"อัตราค่าใช้จ่าย: {rate:.2f} บาท/กม.")
  print(f"ค่าใช้จ่ายทั้งหมด: {cost:.2f} บาท")
  print("----------------------------------------------------------------")

if __name__ == "__main__":
    main()
