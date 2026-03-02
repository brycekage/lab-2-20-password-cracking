
from zipfile import ZipFile

with ZipFile("whitehouse_secrets.zip") as zf:
    AshMadPasswords = open("Ashley-Madison.txt", "r")
    passwords = AshMadPasswords.read().split()
    count = 0
    for x in passwords:
        try:
            zf.extractall(pwd=x.encode("ascii"))
            print("Password found:", x)
            break
        except:
            count += 1
            if count % 10000 == 0:
                print(count, x)
        