country = {"India": "Hindi","United States": "English","United Kingdom": "English","France": "French","Germany": "German","Spain": "Spanish","Italy": "Italian","Portugal": "Portuguese","Russia": "Russian","China": "Chinese","Japan": "Japanese","South Korea": "Korean","Brazil": "Portuguese","Argentina": "Spanish","Mexico": "Spanish","Canada": "English/French","Australia": "English","New Zealand": "English","South Africa": "English","Egypt": "Arabic","Saudi Arabia": "Arabic","United Arab Emirates": "Arabic","Iran": "Persian","Iraq": "Arabic","Turkey": "Turkish","Pakistan": "Urdu","Bangladesh": "Bengali","Sri Lanka": "Sinhala","Nepal": "Nepali","Bhutan": "Dzongkha","Thailand": "Thai","Malaysia": "Malay","Indonesia": "Indonesian","Philippines": "Filipino","Vietnam": "Vietnamese","Myanmar": "Burmese","Afghanistan": "Pashto", "Greece": "Greek","Netherlands": "Dutch","Belgium": "Dutch/French","Sweden": "Swedish","Norway": "Norwegian","Denmark": "Danish","Finland": "Finnish","Poland": "Polish","Czech Republic": "Czech","Hungary": "Hungarian","Romania": "Romanian","Nigeria":"English","Singapore":"Malay"}
print("-------# HELLO CHOOSE COUNTRY #-------")
print("1.India")
print("2.United States")
print("3.United Kingdom")
print("4.France")
print("5.Germany")
print("6.Spain")
print("7.Italy")
print("8.Portugal")
print("9.Russia")
print("10.China")
print("11.Japan")
print("12.South Korea")
print("13.Brazil")
print("14.Argentina")
print("15.Mexico")
print("16.Canada")
print("17.Australia")
print("18.New Zealand")
print("19.South Africa")
print("20.Egypt")
print("21.Saudi Arabia")
print("22.United Arab Emirates")
print("23.Iran")
print("24.Iraq")
print("25.Turkey")
print("26.Pakistan")
print("27.Bangladesh")
print("28.Sri Lanka")
print("29.Nepal")
print("30.Bhutan")
print("31.Thailand")
print("32.Malaysia")
print("33.Indonesia")
print("34.Philippines")
print("35.Vietnam")
print("36.Myanmar")
print("37.Afghanistan")
print("38.Greece")
print("39.Netherlands")
print("40.Belgium")
print("41.Sweden")
print("42.Norway")
print("43.Denmark")
print("44.Finland")
print("45.Poland")
print("46.Czech Republic")
print("47.Hungary")
print("48.Romania")
print("49.Nigeria")
print("50.Singapore")
print("51.all language")
choice=int(input("choose country whose u want to learn the ""LANGUAGE"":"))
if choice==1:
    print("Language of India is:",country["India"])
elif choice==2:
    print("Language of United States is:",country["United States"])
elif choice==3:
    print("Language of United Kingdom is:",country["United Kingdom"])
elif choice==4:
    print("Language of France is:",country["France"])
elif choice==5:
    print("Language of Germany is:",country["Germany"])
elif choice==6:
    print("Language of Spain is:",country["Spain"])
elif choice==7:
    print("Langugae of Italy is:",country["Italy"])
elif choice==8:
    print("Language of Portugal is:",country["Portugal"])
elif choice==9:
    print("Language of Russia is:",country["Russia"])
elif choice==10:
    print("Language of China is:",country["China"])
elif choice==11:
    print("Language of Japan is:",country["Japan"])
elif choice==12:
    print("Language of South Korea is:",country["South Korea"])                                
elif choice==13:
    print("Language of Brazil is:",language["Brazil"])
elif choice==14:
    print("Language of Argentina is:",language["Argentina"])
elif choice==15:
    print("Language of Mexico is:",language["Mexico"])
elif choice==16:
    print("Language of Canada is:",language["Canada"])
elif choice==17:
    print("Language of Australia is:",language["Australia"])
elif choice==18:
    print("Language of New Zealand is:",language["New Zealand"])
elif choice==19:
    print("Language of South Africa is:",language["South Africa"])
elif choice==20:
    print("Language of Egypt is:",language["Egypt"])
elif choice==21:
    print("Language of Saudi Arabia is:",language["Saudi Arabia"])
elif choice==22:
    print("Language of United Arab Emirates is:",language["United Arab Emirates"])
elif choice==23:
    print("Language of Iran is:",language["Iran"])
elif choice==24:
    print("Language of Iraq is:",language["Iraq"])
elif choice==25:
    print("Language of Turkey is:",language["Turkey"])
elif choice==26:
    print("Language of Pakistan is:",language["Pakistan"])
elif choice==27:
    print("Language of Bangladesh is:",language["Bangladesh"])
elif choice==28:
    print("Language of Sri Lanka is:",language["Sri Lanka"])
elif choice==29:
    print("Language of Nepal is:",language["Nepal"])
elif choice==30:
    print("Language of Bhutan is:",language["Bhutan"])
elif choice==31:
    print("Language of Thailand is:",language["Thailand"])
elif choice==32:
    print("Language of Malaysia is:",language["Malaysia"])
elif choice==33:
    print("Language of Indonesia is:",language["Indonesia"])
elif choice==34:
    print("Language of Philippines is:",language["Philippines"])
elif choice==35:
    print("Language of Vietnam is:",language["Vietnam"])
elif choice==36:
    print("Language of Myanmar is:",language["Myanmar"])
elif choice==37:
    print("Language of Afghanistan is:",language["Afghanistan"])
elif choice==38:
    print("Language of Greece is:",language["Greece"])
elif choice==39:
    print("Language of Netherland is:",language["Netherland"])
elif choice==40:
    print("Language of Belgium is:",language["Belgium"])
elif choice==41:
    print("Language of Sweden is:",language["Sweden"])
elif choice==42:
    print("Language of Norway is:",language["Norway"])
elif choice==43:
    print("Language of Denmark is:",language["Denmark"])
elif choice==44:
    print("Language of Finland is:",language["Finland"])
elif choice==45:
    print("Language of Poland is:",language["Poland"])
elif choice==46:
    print("Language of Czech Republic is:",language["Czech Republic"])
elif choice==47:
    print("Language of Hungary is:",language["Hungary"])
elif choice==48:
    print("Language of Romania is:",language["Romania"])
elif choice==49:
    print("Language of Nigeria is:",language["Nigeria"])
elif choice==50:
    print("Language of Singapore is:",language["Singapore"])
elif choice==51:
    for x in country:
        print("Language in",x,"is",country[x])  
else:
    print("----$ ERROR:INVALID CHOICE $----")
