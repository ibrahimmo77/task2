k , M = map(int , input ("enter k and M = "). split())
if k <= 7 and k >= 1 and M >=1 and M <=1000:
    lists=[]
    s =0
    for a in range(k):
      numbers = list(map(int, input("Enter the numbers: ").split()))
      lists.append(numbers)
          
    for b in range (k):
      largest =max (lists[b])
      s+= (largest ** 2)
    s %= M 
    print (s)
else :
    print(" please enter a number from 1 to 7 for k and from 1 to 1000 for M ")