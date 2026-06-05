USN={"25MCA001":77, "25MCA009":60,"25MCA025":99,"25MCA007":84,"25MCA012":45, "25MCA021":86,"25MCA032":83, "25MCA018":40,"25MCA014":67}

max = 0
min = USN["25MCA001"]

for i in USN:
    if(USN[i] > max):
        maxUSN = i
        max=USN[i]

    if(USN[i] < min):
        minUSN = i
        min=USN[i]

print("Maximum :",max,"-",maxUSN)
print("Minimum :",min,"-",minUSN)

dist=[]
merit=[]
Pass=[]
fail=[]

total=0

for i in USN:

    total += USN[i]
    if(USN[i]>=86 and USN[i]<=100):
        dist.append(i)
    elif(USN[i]>=76 and USN[i]<=85):
        merit.append(i)
    elif(USN[i]>=60 and USN[i]<=75):
        Pass.append(i)
    else:
        fail.append(i)

print("Distinction :",len(dist),"->",dist)

print("Merit :",len(merit) ,"->",merit)

print("Pass :",len(Pass),"->",Pass)
print("Fail :",len(fail) ,"->",fail)

avg = total / len(USN)

print("Class Average :",round(avg,2))

below=[]

for i in USN:
    if(USN[i] < avg):
        below.append(i)

print("Below Avg :",below)


leaderboard = sorted(USN.values(), reverse=True)

for i in leaderboard:
    print(i)