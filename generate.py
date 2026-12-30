import random,csv,math
random.seed(45)
cities=['Lisbon','Madrid','Paris','London','Brussels','Rome']
codes='LIS MAD CDG LHR BRU FCO'.split()
months='JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC'.split()
rows=[]
for m,s in enumerate([0,-2,2,4,5,9,14,15,7,3,0,8]):
 for i,c in enumerate(cities):
  n=[55,84,139,95,59,49][i]+round(s*2.2)+random.randint(-6,6)
  seats=n*[162,180,204,190,180,174][i]
  pax=round(seats*([71,75,80,77,73,72][i]+s+random.uniform(-2,2))/100)
  on=round(n*([91,87,83,81,85,88][i]-s*.78+random.uniform(-3,3))/100)
  rows.append([f'2025-{m+1:02}',c,codes[i],n,seats,pax,on])
cols='Month Destination IATA Departures Capacity Travellers Within15'.split()
with open('Routes.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow(cols);w.writerows(rows)
def stats(r):
 n,s,p,o=[sum(a[i] for a in r) for i in range(3,7)]
 return n,p,100*p/s,100*o/n
if __name__=='__main__':
 print(stats(rows))
 for m in range(12): print(months[m],stats(rows[m*6:m*6+6]))
