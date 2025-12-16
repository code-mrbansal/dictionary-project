Months_Days= {"Janurary":"31","Feburary":28,"March":31,"April":30,"May":31,"June":30,"July":31,"August":31,"September":30,"October":31,"November":30,"December":31}
print("-------# HELLO CHOOSE FUNCTIONS #-------")
print("1.Updating Element")
print("2.Removing an element using del")
print("3.Removing an element using pop")
print("4.Length")
print("5.Clear")
print("6.Get Method")
print("7.Items")
print("8.Keys")
print("9.Values")
print("10.Copy")
print("11.FromKeys")
print("12.Pop Items")
print("13.Set default")
print("14.Max and Min")
print("15.Sorted")
choice=int(input("Choose the Function:"))
if choice==1:
    a=input("Enter the Key :")
    b=input("Enter the Value :")
    c=Months_Days[a]=b
    print(Months_Days)
elif choice==2:
    d=input("Enter the Key to delete :")
    del Months_Days[d]
    print(Months_Days)
elif choice==3:
    e=input("Enter the Key to delete :")
    f=Months_Days.pop(e)
    print(f)
    print(Months_Days)
elif choice==4:
    g=len(Months_Days)
    print(g)
elif choice==5:
    h=Months_Days.clear()
    print(Months_Days)
elif choice==6:
    i=input("Enter the key from Dictionary to find value")
    j=Months_Days.get(i)
    print(j)
    print(Months_Days)
elif choice==7:
    k=Months_Days.items()
    print(k)
elif choice==8:
    l=Months_Days.keys()
    print(l)
elif choice==9:
    m=Months_Days.values()
    print(m)
elif choice==10:
    D1=Months_Days.copy()
    print(D1)
elif choice==11:
    Keys=[]
    a=int(input("Enter the no. of keys"))
    for i in range(1,a+1):
        b=input("Enter the keys")
        c=Keys.append(b) 
    print("Keys",Keys)
    Values=input("Enter the value")
    D2=dict.fromkeys(Keys,Values)
    print(D2)
elif choice==12:
    n=Months_Days.popitem()
    print(n)                                
