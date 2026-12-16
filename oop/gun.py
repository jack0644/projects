#gun
class Gun:
    def __init__(self,name,ammo):
        self.name = name
        self.ammo = ammo
        self.heat = 0
        print(f"ปืนนี้ชื่อ {name} มีกระสุน {ammo}")
    def shoot(self,):
        if self.ammo > 0:
            self.ammo -= 1
            self.heat += 10
            print(f"กระสุนเหลือ {self.ammo} ความร้อน {self.heat}")
        else:
            print(f"แชะ {self.name} กระสุนหมด")
     
    def reload(self,bullets):
        self.ammo += bullets
        self.heat = 0
        print(f"{self.name}รีโหลดแล้ว{self.ammo}")
      
      
gun1 = Gun("p50",3)
gun1.shoot()
gun1.shoot()
gun1.shoot()
gun1.shoot()
gun1.reload(3)


gun2 = Gun("ak47",30)
# สั่งวนลูปยิง 5 ครั้ง
for i in range(60):
    gun2.shoot()



