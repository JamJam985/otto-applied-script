import hashlib

hash = input("Ange en md5 > sha1-hash: ")

for i in range(1000000): #en miljon iterationer upp till 999999 :)
    pin = f"{i:06d}" #skriver ut 000000 till 999999 i ordning
    md5_raw = hashlib.md5(pin.encode()).digest() 
    final = hashlib.sha1(md5_raw).hexdigest() 
    if final == hash: #kollar om hash matchar input
        print("Pinkod:", pin)
        break