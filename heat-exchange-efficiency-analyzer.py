import matplotlib.pyplot as p
import numpy as np

hours=int(input("Enter the duration of obseravtion period : "))
maxheat=float(input("Enter the maximum heat transfer : "))

heat=[]
time=[]

for i in range(hours):
    t=float(input(f"Enter the actual heat transfer at hour {i+1} : "))
    heat.append(t)
    time.append(i+1)

efficiency=[]
sum=0
esum=0

for i in range(hours):
    efficiency.append((heat[i]/maxheat)*100)
    sum=sum+heat[i]
    esum=esum+efficiency[i]

print(f"Average Heat Transfer : {sum/hours} KJ")
print(f"Average Efficiency : {esum/hours} %")

for i in range(hours):
    if efficiency[i]<60 :
        print(f"LOW EFFICIENCY ALERT!!\nEfficiency is low at hour {i+1}\n")

efficiency=np.array(efficiency)
time=np.array(time)

p.plot(time,efficiency,linestyle="--",marker="o")
p.xlabel("Time[in hours]")
p.ylabel("Efficiency[in %]")
p.title("Heat Exchange Efficiency Analysis")
p.show()

with open("heat_exchange_efficiency_analyzer.txt","w") as f:
    f.write(f"Observation Period : {hours} hours\n")
    f.write(f"Average Heat Transfer : {sum/hours} KJ\n")
    f.write(f"Average Efficiency : {esum/hours} %\n")
    for i in range(hours):
        if efficiency[i] < 60:
            f.write(f"LOW EFFICIENCY ALERT!!\nEfficiency is low at hour {i+1}\n")