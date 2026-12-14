temps = [18, 21, 25, 29, 31, 27, 22]
days=["sun","mon","tues","wednes","thurs","fri","satur"]
total=0
days_above=0
hottest=0
hot_day=""
a=0
for temp in temps:
    total+=temp
for temp in temps:
    if temp>25:
        days_above+=1
for i,temp in enumerate(temps):
    if temp>hottest:
        hottest=temp
        a=i

print(f"Average: {total/len(temps):.2f}")
print(f"Days above 25 : {days_above} days")
print(f"Hottest day: {hottest} on {days[a]}day")
print(f"Summary: {days_above} of {len(days)} were above 25 degree celcius")