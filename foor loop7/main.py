royxat=[2,0,-3,-4,1,2]
manfiysonlar=[0,-3,-4]
for soncha in royxat:
    if soncha in manfiysonlar:
        print(f"{manfiysonlar}")
    else:
        continue

matn="Mening ismim Abdulaziz"
for harf in matn:
    if harf.lower() in "m,n,g,s,l,d,b,z":
       print(harf,end=" ")
    else:
        continue

sonmas=[7,49,5,2,8,]
for sonlarmi in sonmas:
    if sonlarmi%7==0:
        print(sonlarmi)
        break
        print(sonlarmi,end=" ")
    else:
        continue

sonlarmi=[1,3,3,4,5,-6,7,8]
manfiylar=[-6]
for raqamcha in sonlarmi:
    if raqamcha in manfiylar:
        print(f"{manfiylar}")
    else:
        continue