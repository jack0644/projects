#gun
class Gun:
    def setup(self,name,ammo):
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
      
      
Gun1 = Gun()
Gun1.setup("p50",3)
Gun1.shoot()
Gun1.shoot()
Gun1.shoot()
Gun1.reload(15)


# Gun1 = Gun()
# Gun1.setup("p50", 12)

# # สั่งวนลูปยิง 5 ครั้ง
# for i in range(6):
#     Gun1.shoot()


# gun2 = Gun()
# gun2.setup("ak47",3)
# gun2.shoot()
# gun2.shoot()
# gun2.shoot()


