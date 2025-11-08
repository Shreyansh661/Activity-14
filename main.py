eng = float(input("Marks obtained in English: "))
math = float(input("Marks obtained in Math: "))
sci = float(input("Marks obtained in Science: "))
hindi = float(input("Marks obtained in HIndi: "))
sst = float(input("Marks obtained in SST: "))
avg = (eng + math + sci + hindi + sst)/5
print(avg)
if 91<= avg <= 100:
    print("A1")
elif 81<= avg <= 90:
    print("A2")
elif 71<= avg <= 80:
    print("B1")
elif 61<= avg <= 70:
    print("B2")
elif 51<= avg <= 60:
    print("C1")
elif 41<= avg <= 50:
    print("C2")
elif 31<= avg <= 40:
    print("D1")
else:
    print("D2")