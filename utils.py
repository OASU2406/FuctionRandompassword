import random
def random_password(length): # parameter
    chars = '' # กำหนดให้ chars เป็น สตริงว่าง
    for main in range(length): # วนรอบตามจำนวน parameter ที่ใส่เข้ามา

        # ช่วงตัวเลข (ASCII) ของตัวอักษร
        _a_z = range(ord('a'), ord('z')) # a ถึง z
        _A_Z = range(ord('A'), ord('Z')) # A ถึง Z
        _0_9 = range(ord('0'), ord('9')) # 0 ถึง 9

        for lower in (_a_z): # วนลูปเอาค่าในตัวแปร
            chars += chr(lower) # แปลงค่าเป็นตัวตัวษรและ + เข้าไปในตัวแปร chars

        for upper in (_A_Z): 
            chars += chr(upper) 

        for num in (_0_9): 
            chars += chr(num) 

    pswd = '' # กำหนดให้ pswd เป็น สตริงว่าง
    for _ in range(length):
        pswd += random.choice(chars) # ค่าในตัวตัวแปร result แต่ละตัว + เข้าในตัวแปล pswd
    return pswd # ส่งสตริงที่สุ่มได้กลับไปให้ฟังก์ชันที่เรียกใช้งาน
