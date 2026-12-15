import random

def start():
    hidup = True
    global hama 
    global ian
    global stella
    global block    
    hama = 0
    ian = 0
    stella = 0
    block = False
    nama = ["elbert", "viken", "jovan"]
    ngapain = ["back","nyerang", "block", "parry"]
    jovan = Jovan("Jovan",1000,100,0,20)
    viken = Viken("Viken",250,250,0,30)
    elbert = Elbert("Elbert",100,500,0,10)
    boss = Boss("Boss",5000,5000,0,30)

    class aku:
        def __init__ (ini, nama, hp, mp, ult, atk):
            ini.hp = hp
            ini.mp = mp
            ini.ult = ult
            ini.atk = atk
            ini.nama = nama


        def heal(ini):
            ini.hp += 50
            print("ngeheal 50 hp")

        def luka(ini, sakit):
            ini.hp -= sakit
            print(f"{ini.nama} kena dmg {sakit}")
            print(f"sisa HP {ini.nama}: {ini.hp}"if ini.hp >=0 else "HP: 0")

    class Jovan(aku):
        def __init__ (ini, nama, hp, mp, ult, atk):
            super().__init__(nama, hp, mp, ult, atk)
        def luka(ini,dmg):
            badak = dmg * 0.7
            super().luka(badak)

    class Viken(aku):
        def __init__ (ini, nama, hp, mp, ult, atk):
            super().__init__(nama, hp, mp, ult, atk)

    class Elbert(aku):
        def __init__ (ini, nama, hp, mp, ult, atk):
            super().__init__(nama, hp, mp, ult, atk)

    class Boss(aku):
        def __init__ (ini, nama, hp, mp, ult, atk):
            super().__init__(nama, hp, mp, ult, atk)

    def pilih():
        saya = input("pilih karakter (jovan, elbert, viken, stat)")
        if saya == "jovan":
            global hama
            hama += 1
        elif saya == "elbert":
            global stella
            stella += 1
        elif saya == "viken":
            global ian
            ian += 1
        elif saya == "stat":
            stat()
            pilih()
        else:
            print("pilih yang bener\n")
            pilih()
        menu()

    def stat ():
        print("Jovan:")
        print(f"hp = {jovan.hp}")
        print(f"mp= {jovan.mp}")
        print(f"ult= {jovan.ult}%\n")
        print("Viken:")
        print(f"hp = {viken.hp}")
        print(f"mp= {viken.mp}")
        print(f"ult= {viken.ult}%\n")
        print("Elbert:")
        print(f"hp = {elbert.hp}")
        print(f"mp= {elbert.mp}")
        print(f"ult= {elbert.ult}%\n")

    def menu():
        menu1 = input(f"mau apa? {ngapain}: ")
        if menu1.lower() == "back":
            pilih()
        elif menu1.lower() == "nyerang":
            global hama
            global ian
            global stella
            please = random.randrange(1,51)
            if hama == 1:
                print("lagi mau nyerang")
                boss.luka(jovan.atk)
                jovan.ult += please
                hama -=1
                print("")
            elif ian == 1:
                boss.luka(viken.atk)
                viken.ult += please
                ian -= 1
                print("")
            elif stella == 1:
                boss.luka(elbert.atk)
                stella -= 1
                elbert.ult += please
                print("")
            if jovan.ult >= 100:
                jovan.ult = 100
            else:
                pass
            if viken.ult >= 100:
                viken.ult = 100
            else:
                pass
            if elbert.ult >= 100:
                elbert.ult = 100
            else:
                pass
        elif menu1.lower() == "block":
            global block
            block = True
        elif menu1.lower() == "parry":
            hoki = random.randrange(2)
            if hoki == 1:
                print("selamat!!! kau berhasil ngeparry serangan boss")
                boss.luka(30)
                print("\n\n")
                pilih()
        else:
            print("pilih yang bener!\n")
            menu()


    while hidup:
        pilih()
        global block
        gacha = random.choice(nama)
        if block == False:
            if gacha == "elbert":
                print("elbert diserang boss")
                elbert.luka(30)
            elif gacha == "viken":
                print("viken diserang boss")
                viken.luka(30)
            elif gacha == "jovan":
                print(f"jovan diserang bos")
                jovan.luka(30)
            elif gacha == "cooked":
                elbert.luka(20)
                viken.luka(20)
                jovan.luka(20)
            else:
                print("atknya miss")
        else:
            if gacha == "elbert":
                print("elbert diserang boss")
                elbert.luka(15)
            elif gacha == "viken":
                print("viken diserang boss")
                viken.luka(15)
            elif gacha == "jovan":
                print(f"jovan diserang bos")
                jovan.luka(15)
            elif gacha == "cooked":
                elbert.luka(10)
                viken.luka(10)
                jovan.luka(10)
        block = False



        if jovan.hp <= 0 or viken.hp <= 0 or elbert.hp <= 0:
            hidup = False
            print("kau cooked")
        elif boss.hp <= 0:
            hidup = False
            print("selamat kau gacor")
        else:
            pass


def ulang():
    nanya = input("mau main lagi ga?(y/n): ")
    if nanya.lower() == "y":
        start()
        print("\n\n\n\n\n\n\n\n\n\n\n\n\n")
    elif nanya.lower() == "n":
        print("bye bye")
    else:
        print("ketik yang bener!!!")
        ulang()

start()
ulang()


#ini nanti bikin kaya tiap karakter ada ultinya kalo jovan dia kaya sedih karena ajax terus dia stess eating ampe meledak.terus dia respawn lagi, jadi musuh kena kaya 1000 dmg temennya kena kaya 80 dmg an la ya terus jovan ngespawn lg. kalo ult nya udah 100 pake appen buat tambahin ke ngapan.


