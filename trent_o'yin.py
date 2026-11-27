"Trent o'yin"
import random as r
while True:
    print("O'zingiz haqingizdagi ma'lumotlarni kiriting!")
    a=input("ismingizni kiriting: ")
    cc=int(input("Yoshingizni kiriting: "))
    bb=str(input("Jinsingizni kiriting: ")).title()
    dd=int(input("Vazningizni kiriting(kg): "))
    ee=int(input("Bo'yingizni kiriting(sm): "))
    print(f"{a} sizning\n----------Juftingiz----------\n")
    jinsi=['Erkak',"Ayol","Erkak","Ayol","Ayol","Ayol"]
    b=r.choice(jinsi)
    print("Jinsi: ", b)
    c=r.randint(12,200)
    print("Yoshi: ", c)
    kasbi=['Kotiba','Dasturchi','Biznismen','kuryer',"o'qituvchi","millioner","milliarder","Sotuvchi"]
    print("Kasbi: ",r.choice(kasbi))
    d=r.randint(30,500)
    print("Og'irligi: ",d,"kg")
    e=r.randint(100,600)
    print("bo'yi: ",e,"sm")
    davlat=['yaponiya',"o'zbekiston","turkiya","rassiya","koreya","nigerya","amerika","brazilya","hindiston","xitoy"]
    print("Davlati: ",r.choice(davlat))
    qiziqishlari=['shaxmat',"tikuvchi","boks","karate","rassom","pishirish","o'yin o'ynash","o'g'irlik","suzish"]
    print("Qiziqishi: ",r.choice(qiziqishlari))
    g=input("Davom ettirishni hohlaysizmi?\nHa/Yo'q\n").title()
    if g=="Ha":
        continue
    else:
        break

