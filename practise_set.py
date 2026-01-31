# quyestion no.1 
f=open("poem.txt")
ko=f.read()
# if("twinkle" in ko):
#     print("twinkle is in ko")
# else:
#     print("twinkle is not in ko")
f.close()
koko="poem.txt"
with open("poem.txt","r") as f:
    vivek=f.read()
    if("twinkle"in vivek ):
        print("twinkle is in koko")
    else:
        print("twinkle is not in koko")
# question no 2 
import random

def game():
    print(" you are playnig a gameee.....")
    score=random.randint(1 ,62)
    with open("hiscore.txt") as f:
        hiscore=f.read()
    if(hiscore!=""):
        hiscore=int(hiscore)
    else:
        hiscore=0
    print(f" you score is {score}")
    if(score>hiscore):
        with open("hiscore.txt","w")as f:
            f.write(str(score))

    return score
# game()

# quiestion no 3
def generatetable(n):
    table=""
    for i in range(1,11):
        table +=f"{n} X{i} = {n*i}\n"
    with open(f"tables/table_{n}.txt","w") as f:
        f.write(table)

for i in range(2,21):
    generatetable(i)

# question no 4
word="donkey"

with open("file.txt","r")as f:
    content=f.read()

contentnew= content.replace(word,"#####")

with open("file.txt","w")as f :
    f.write(contentnew)

# question no 5 [ repeat question no 4 for list for cencord word
with open("cencord.txt","w")as f:
    f.write("Sometimes life just decides to throw pure chaos at you,\b and everything feels fucked up for no clear reason.\n You plan your day, stay calm, and then some random bullshit happens that completely ruins the flow.\n You try to stay positive, but inside you’re thinking, “What the hell is going on?”\n Still, you breathe, reset, and keep moving—because losing your\n cool over this kind of shit isn’t worth it in the long run.")

words=["fucked","hell","shit","bullshit"]

with open("cencord.txt","r") as f:
    content=f.read()
for word in words:
    content=content.replace(word,"*"* len(word))

with open("cencord.txt","w")as f:
    f.write(content) 

# question no 6
word= "python"
with open("logfile.txt","r") as f:
    content=f.read()
if(word in content):
    print("yes, pyton is in content")
else:
    print("no pythn is not in content")

# question no 7

with open ("logfile.txt") as f:
    lines=f.readlines()

lineno=1
for line in lines:
    if("python" in line):
        print(f" yes python exist \n line no. is {lineno}")
        break
    lineno+=1

else:
    print("no python found")

#question no 9
with open("file1.txt") as f:
    conn1=f.read().strip().lower()

with open("file2.txt") as f :
    conn2=f.read().strip().lower()
if(conn1==conn2):
    print("they are identitical/same")
else:
    print("they are not identical")

#question no 10
with open("logfile.txt","w")as f:  # to wipe out a file
    f.write("")

#question no 11
with open("poem.txt") as f:
    con=f.read()
with open("ppp.txt","w") as f:
    f.write(con)