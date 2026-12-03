
userneme = input("Enter your username: ")
password = input("Enter your password: ")


if userneme == "jack0644" and password == "123555":
    print("Login successful")
else:
    print("Login failed")    
#ใช้ or แทน and จะทำให้เงื่อนไขเป็นจริงถ้า username หรือ password ถูกต้องเพียงอย่างใดอย่างหนึ่ง แต่ถ้าใช้ and จะต้องถูกต้องทั้งคู่ถึงจะเข้าสู่ระบบได้
#if userneme == "jack0644" or password == "123555":
#    print("Login successful")
#else:
#    print("Login failed")        