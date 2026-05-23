a=[1,2,3,4,5]
target=5
for i in range(1,len(a)):
    for j in range(i+1,len(a)):
        if a[i]+a[j]==target:
            print(a[i],a[j])
      

    
