lettere= "abcdefghijklmnopqrstuvwxyz1234567890"
a = {
    "a": {"a": "", "d": "", "f": "", "g": "", "v": "", "x": ""},
    "d": {"a": "", "d": "", "f": "", "g": "", "v": "", "x": ""},
    "f": {"a": "", "d": "", "f": "", "g": "", "v": "", "x": ""},
    "g": {"a": "", "d": "", "f": "", "g": "", "v": "", "x": ""},
    "v": {"a": "", "d": "", "f": "", "g": "", "v": "", "x": ""},
    "x": {"a": "", "d": "", "f": "", "g": "", "v": "", "x": ""},
}

text=input("inserisci chiave: ")
text1=text
for b in a:
    for chiave in a[b].keys():
        if len(text1)!=0:
            a[b][chiave]=text1[0]
            text1=text1[1:]
        else:
            for i in lettere:
                if i not in text:
                    a[b][chiave]=i
                    text+=i
                    break
print(a)
plain=input("inserisci testo: ")
br=False
cript=""
for char in plain:
    for b in a:
        for chiave, valore in a[b].items():
            if valore==char:
                cript+=b+chiave
                br=True
                #break
        if br==True:
            br=False
            break
lun=len(cript)
r=1
while r!=0:
    chiave2=input("inserisci seconda chiave: ")
    r=lun%len(chiave2)
dic2={}
N=int(lun/len(chiave2))
for a in chiave2:
    dic2[a]={}
cript1=cript
for i in range(N):
    for key in dic2.keys():
            
                if len(cript1)==0:
                    break
                dic2[key][i]=cript1[0]
                cript1=cript1[1:]
let=sorted(chiave2)
finale=""
print(dic2)
print(f"let = {let}")
for char in let:
    for key,h in dic2[char].items():
        finale+=h
print(finale)

