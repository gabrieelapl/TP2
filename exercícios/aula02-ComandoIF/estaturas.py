import os
os.system('cls')

altura1 = float(input("Digite a altura da pessoa 1: "))

altura2 = float(input("Digite a altura da pessoa 2: "))

altura3 = float(input("Digite a altura da pessoa 3: "))

if altura1 > altura2 and altura1 > altura3:
    print(f"{altura1} - maior")
    if altura2 > altura3:
        print(f"{altura2} - mediana")
        if altura3 < altura1 and altura3 < altura2:
            print(f"{altura3} - menor")
            if altura2 > altura1 and altura2 > altura3:
                print(f"{altura2} - maior")
                if altura3 > altura1:
                    print(f"{altura3} - mediana")
                    if altura1 < altura2 and altura1 < altura3:
                        print(f"{altura1} - menor")
                        if altura3 > altura1 and altura3 > altura2:
                            print(f"{altura3} - maior")
                            if altura1 > altura2:
                                print(f"{altura1} - mediana")
                                if altura2 < altura1 and altura2 < altura3:
                                    print(f"{altura2} - menor")