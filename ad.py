lettere= "abcdefghijklmnopqrstuvwxyz1234567890"
a = {
    "a": {"a": "", "d": "", "f": "", "g": "", "v": "", "x": ""},
    "d": {"a": "", "d": "", "f": "", "g": "", "v": "", "x": ""},
    "f": {"a": "", "d": "", "f": "", "g": "", "v": "", "x": ""},
    "g": {"a": "", "d": "", "f": "", "g": "", "v": "", "x": ""},
    "v": {"a": "", "d": "", "f": "", "g": "", "v": "", "x": ""},
    "x": {"a": "", "d": "", "f": "", "g": "", "v": "", "x": ""},
}
def cripta(lettere,a):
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
 
    plain=input("inserisci testo: ")
    br=False
    cript=""
    for char in plain:
        for b in a:
            for chiave, valore in a[b].items():
                if valore==char:
                    cript+=b+chiave
                    br=True
                    break
            if br==True:
                br=False
                break
    lun=len(cript)

    #prima riga e poi colonna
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
    
    for i in range(N):
        for char in let:
            finale+=dic2[char][i]
    print(finale)
def decripta(lettere,a):
    cript=input("inserisci i messaggio criptato")
    lun=len(cript)
    r=1
    while r!=0:
            chiave2=input("inserisci seconda chiave: ")
            r=lun%len(chiave2)
    dic2={}
    let=sorted(chiave2)
    for c in let:
            dic2[c]={}
    finale=""
    N=int(lun/len(chiave2))
    cript1=cript
    for i in range(N):
            for key in dic2.keys():
                        if len(cript1)==0:
                            break
                        dic2[key][i]=cript1[0]
                        cript1=cript1[1:]
    for i in range(N):
            for char in chiave2:
                finale+=dic2[char][i]

    
    #ora bisogna fare la roba della scacchiera di polibio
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
    ris=""
    for i in range(0,len(finale),2):
         ris+=a[finale[i]][finale[i+1]]
    print(ris)

def main():
      print(r"""    ___    ____ _    _______________  __   ______  __
   /   |  / __ \ |  / / ____/ ____/ |/ /  / __ \ \/ /
  / /| | / / / / | / / /_  / / __ |   /  / /_/ /\  / 
 / ___ |/ /_/ /| |/ / __/ / /_/ //   |_ / ____/ / /  
/_/  |_/_____/ |___/_/    \____//_/|_(_)_/     /_/   
                                                     """)
      while True:
        print("cosa vuoi fare?\n1. criptare\n2. decriptare\n3. uscire")
        a=input()
        if a=="1":
            cripta(lettere,a)
            
        if a=="2":
            decripta(lettere,a)
        if a=="3":
            sys.exit("Arrivederci")
if __name__=="__main__":
     main()
