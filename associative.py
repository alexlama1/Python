bill={"education":1000,"bike":300,"tits":100}
for i in range(10):
    print (i)
for i in bill.keys():
    print(i)

for j in bill.values():
    print(j)

for (i,j) in bill.items():
    print(i,j)