import random

def start():
    hidup = True
    jovan1 = True
    viken1 = True
    elbert1 = True
    block = False
    hama = 0
    ian = 0
    stella = 0
    tajem = 0
    ult = 0
    nama = ["jovan", "viken", "elbert", "stat"]
    ngapain = ["nyerang", "block", "parry"]



    class aku:
        def __init__ (ini, nama, hp, mp, atk):
            ini.hp = hp
            ini.mp = mp
            ini.ult = ult
            ini.atk = atk
            ini.nama = nama



        def luka(ini, sakit):
            ini.hp -= sakit
            print(f"{ini.nama} kena dmg {sakit}")
            if ini.hp < 0:
                ini.hp = 0
            else:
                pass
            print(f"sisa HP {ini.nama}: {ini.hp}"if ini.hp >=0 else "HP: 0")

    class Jovan(aku):
        def __init__ (ini, nama, hp, mp, atk):
            super().__init__(nama, hp, mp, atk)
        def luka(ini,dmg):
            badak = dmg * 0.8
            super().luka(badak)

    class Viken(aku):
        def __init__ (ini, nama, hp, mp, atk):
            super().__init__(nama, hp, mp, atk)

    class Elbert(aku):
        def __init__ (ini, nama, hp, mp, atk):
            super().__init__(nama, hp, mp, atk)
        def heal(ini, sembuh):
            nama.append("stat")
            if ini.mp < 30:
                print("mpnya minimal 30 mas")
                return pilih()
            else:
                pass
            if sembuh.hp > 0:
                suster = random.randrange(1,200)
                sembuh.hp += suster
                ini.mp -= 30
                print(f"ngeheal {suster} hp")
            else:
                print(f"aku healer bukan Tuhan mas. {sembuh} udah mati")
                return pilih()

    class Boss(aku):
        def __init__ (ini, nama, hp, mp, atk):
            super().__init__(nama, hp, mp, atk)

    jovan = Jovan("Jovan",300,100,200)
    viken = Viken("Viken",150,150,300)
    elbert = Elbert("Elbert",150,200,100)  
    boss = Boss("Boss",6767,5000,300)


    def ultj():
        print("\nJovan ult: stress eating")
        print("karena jovan kena mental dia makan banyak banget sampe meledak")
        boss.luka(800 - jovan.hp)
        viken.luka(30)
        elbert.luka(30)
        jovan.hp = 300
        print("jovan ngespawn lagi habis meledak")

    def ulte():
        print("\nELbert ult: H2H mantap")
        print("elbert ngeplay lagu h2h yang bikin satu team kena heal dan makin semangat")
        print("")
        for ini in (jovan, viken, elbert):
            potion = random.randrange(100,300)
            ini.hp += potion
            print(f"{ini.nama} kena heal {potion} HP")


    def ultv():
        print("\nViken ult: the type of greed they talk about in the bible")
        print("viken mendadak laper, jadi dia makan bossnya")
        boss.luka(500)
        viken.hp += 300
        print("viken kenyang dikit (+500 hp)")

    def pilih():
        nonlocal ult
        if ult >= 100:
            ult = 100
        else:
            pass
        saya = input(f"\npilih {nama}")
        if saya == "jovan" and jovan1 == False:
            print("jovan udah mati kocak")
            return pilih()
        if saya == "elbert" and elbert1 == False:
            print("elbert udah mati kocak")
            return pilih()
        if saya == "viken" and viken1 == False:
            print("viken udah mati kocak")
            return pilih()
        if saya == "jovan":
            nonlocal hama
            ngapain.append("taunt")
            hama += 1
        elif saya == "elbert":
            nonlocal stella
            ngapain.append("heal")
            stella += 1
        elif saya == "viken":
            nonlocal ian
            ngapain.append("pedang tajem")
            ian += 1
        elif saya == "stat":
            stat()
            return pilih()
        else:
            print("pilih yang bener\n")
            return pilih()
        menu()

    def stat():
        print("Jovan:")
        print(f"hp = {jovan.hp}")
        print(f"mp= {jovan.mp}\n")
        print("Viken:")
        print(f"hp = {viken.hp}")
        print(f"mp= {viken.mp}\n")
        print("Elbert:")
        print(f"hp = {elbert.hp}")
        print(f"mp= {elbert.mp}\n")
        if ult >= 100:
            print(f"\nUltimate: Ready")
        else:
            print(f"Ultimate: {ult}")
        if tajem > 0:
            print(f"sisa pedang tajem: {tajem}")
        else:
            pass


    def menu():
        nonlocal block, hama, ian, stella, ult, tajem
        if ult >= 100 and "ultimate" not in ngapain :
            ngapain.append("ultimate")
        else:
            pass
        menu1 = input(f"mau apa? {ngapain}: ")
        if menu1.lower() == "nyerang":
            please = random.randrange(1,51)
            if hama == 1:
                boss.luka(jovan.atk)
                ult += please
                hama -=1
                ngapain.remove("taunt")
                print("")
                pilih()
            elif ian == 1:
                if tajem <= 0:
                    boss.luka(viken.atk)
                else:
                    boss.luka(viken.atk*2)
                    tajem -= 1
                    print(f"sisa tajem: {tajem}")
                ult += please
                ian -= 1
                ngapain.remove("pedang tajem")
                print("")
            elif stella == 1:
                boss.luka(elbert.atk)
                stella -= 1
                ngapain.remove("heal")
                ult += please
                print("")


        elif menu1.lower() == "block":
            block = True
        elif menu1.lower() == "parry":
            hoki = random.randrange(2)
            if hoki == 1:
                print("selamat!!! kau berhasil ngeparry serangan boss")
                boss.luka(30)
                print("\n\n")
                return
            else:
                print("aduh gagal parry")
        elif menu1.lower() == "heal" and stella == 1:
            ngapain.remove("heal")
            nama.remove("stat")
            stella -= 1
            tes = True
            while tes == True:
                tes = False
                sembuh = input(f"mau ngeheal siapa?{nama}")
                if sembuh.lower() == "jovan":
                    sembuh = jovan
                elif sembuh.lower() == "viken":
                    sembuh = viken
                elif sembuh.lower() == "elbert":
                    sembuh = elbert
                else:
                    print("pilih yang bener")
                    tes = True

            elbert.heal(sembuh)

        elif menu1.lower() == "pedang tajem" and ian == 1:
            ian -= 1
            ngapain.remove("pedang tajem")
            if viken.mp >= 50:
                tajem += 3
                print("3 attack selanjutnya double dmgnya (stackable)")
                print(f"sisa pedang tajem:{tajem}")
                viken.mp -= 50
            else:
                print("minimal mpnya 50 mas")


        elif menu1.lower() == "taunt" and hama == 1:
            pachinko = random.randrange(10, 101 , 2)
            ngapain.remove("taunt")
            hama -= 1
            if jovan.mp >= 20:
                jovan.luka(pachinko)
                ult += pachinko/2
                if ult >100:
                    ult = 100
                else:
                    pass
                print(f"ult nambah {pachinko/2}\nult:{ult}")
                jovan.mp -= 20
                pilih()
            else:
                print("mpnya minimal 20 mas")
                pilih()
        
        elif menu1.lower() == "ultimate":
            if ult == 100:
                if hama == 1:
                    print("jovan ulti")
                    ultj()
                    hama -= 1
                elif ian == 1:
                    print("viken ulti")
                    ultv()
                    ian -= 1
                elif stella == 1:
                    print("elbert ulti")
                    ulte()
                    stella -= 1
                else:
                    print("error disini mas")
                ult = 0      
                ngapain.remove("ultimate")
            else:
                print("ultinya belom ada cheeky boy")
                return menu()

        else:
            print("pilih yang bener!\n")
            return menu()

    while hidup:
        pilih()
        print("")
        gacha = random.choice(nama)
        pedangsakti = random.randrange(10,150)
        if block == False:
            if gacha == "elbert":
                print("elbert diserang boss")
                elbert.luka(pedangsakti)
            elif gacha == "viken":
                print("viken diserang boss")
                viken.luka(pedangsakti)
            elif gacha == "jovan":
                print(f"jovan diserang bos")
                jovan.luka(pedangsakti)
            else:
                print("boss attack semuanya!!!")
                elbert.luka(pedangsakti/2)
                viken.luka(pedangsakti/2)
                jovan.luka(pedangsakti/2)

        else:
            if gacha == "elbert":
                print("elbert diserang boss")
                elbert.luka(pedangsakti/2)
            elif gacha == "viken":
                print("viken diserang boss")
                viken.luka(pedangsakti/2)
            elif gacha == "jovan":
                print(f"jovan diserang bos")
                jovan.luka(pedangsakti/2)
            else:
                print("boss attack semuanya")
                elbert.luka(pedangsakti/4)
                viken.luka(pedangsakti/4)
                jovan.luka(pedangsakti/4)
        block = False


        if jovan.hp <= 0 and jovan1 == True:
            print("jovan mati")
            nama.remove("jovan")
            jovan1 = False
        if elbert.hp <= 0 and elbert1 == True:
            print ("elbert mati")
            nama.remove("elbert")
            elbert1 = False
        if viken.hp <= 0 and viken1 == True:
            print("viken mati")
            nama.remove("viken")
            viken1 = False

        for ini in (elbert, jovan, viken):
            if ini.hp < 0:
                ini.hp = 0
            else:
                pass

        if jovan.hp <= 0 and viken.hp <= 0 and elbert.hp <= 0:
            hidup = False
            print("kau cooked")
        elif boss.hp <= 0:
            hidup = False
            print("selamat kau gacor")    
        else:
            pass

        for ini in (elbert,viken,jovan):
            berbuah = random.randrange (0,11)
            ini.mp += berbuah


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


