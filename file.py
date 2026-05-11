with open('try.txt','r') as f:
    for line in f.readlines():
         print(line)
with open('try.txt','a') as f:
     f.write(f"abcd,efg")
     with open('try.txt','r') as f:
          for line in f.realines():
               print(line)