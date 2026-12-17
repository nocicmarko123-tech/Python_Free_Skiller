sta=input()
h=sta[0:2]
m=sta[3:5]
raz= sta.find(" ")
zak=sta[raz: ]
hr= (int(zak) // 60)
minu= (int(zak) % 60)
m= int(m)-minu
h= int(h)- hr
if h < 10:
    h="0"+str(h)
elif int(h)<3:
    h= "0"+(int(h)-1)
if int(m) < 10:
    m= "0"+ str(h)
print(h, ":", m)  
