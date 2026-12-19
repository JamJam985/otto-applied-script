import platform
import hashlib
import time
from pathlib import Path

system = platform.system() #hämtar in vilket operativsystem som används

if system == "Windows":
    print("Windows identifierat! Skriptet fortsätter...")
    eicar_str = r"X5O!P%@AP[4\PZX54(P^)7CC)7}$EICAR-STANDARD-ANTIVIRUS-TEST-FILE!$H+H*" #ofarlig eicar test-text som bör flaggas av antivirus
    sha256_hash = hashlib.sha256(eicar_str.encode("utf-8")).hexdigest() #skapar en sha265-hash av eicar_str
    testfile = Path(__file__).with_name("not-dangerous.txt") #skapar "not-dangerous.txt"
    testfile.write_text(eicar_str, encoding="ascii") #skriver in eicar_str i not-dangerous.txt
    print(f"[*] EICAR SHA-256 : {sha256_hash}")
    print(f"[*] VirusTotal    : https://www.virustotal.com/gui/file/{sha256_hash}")
    print("Filen identifieras...")
    time.sleep(3)
    try:
        with open(testfile, "r") as file:
            filecontent = file.read()
        
            if filecontent == eicar_str: #om innehållet i not dangerous.txt matchar eicar_str
                print("Filen finns kvar - Antivirus/EDR har inte agerat")           
    except Exception:
            print("Ett fel uppstod!\nFilen har troligtvis tagits bort eller satts i karantän.\nDin AV/EDR-lösning fungerar och skyddar mot kända virus-signaturer!")
            
elif system == "Linux":
    print("Linux upptäckt. Vänligen kör skriptet på Windows\nProgrammet avslutas")
    exit()

elif system == "Darwin":
    print("MacOS upptäckt. Vänligen kör skriptet på Windows\nProgrammet avslutas")
    exit()
else:
    print(f"Okänt operativsystem {system}. Vänligen kör skriptet på Windows\nProgrammet avslutas")

