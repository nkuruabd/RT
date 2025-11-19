import numpy as np 
import matplotlib.pyplot as plt

x=np.arange(1,6,0.05)
plt.plot(x,np.log(x)-1,"r")
plt.plot(x,0*x,"k")

import matplotlib.pyplot as plt
import numpy as np 

f=lambda x:np.log(x)-1
f_prime=lambda x:1/x

#le graphique egal 
x=np.arange(1,6,0.05)
plt.plot(x,f(x),"r")
plt.plot(x,0*x,"k")

# methode dichotomie 
a,b=1,6 

while abs(b-a)>=1E-6:
    c=(a+b)/2 
    if f(a)*f(c)<=0:
        b=c
    else:
        a=c
    print(a,c,b)
    
    
# methode de newton
print("methode newton")
d=1.5
while abs(f(d))>=1E-6:
    d-=f(d)/f_prime(d)
    plt.plot(x,f(d)+f_prime(d)*(x-d),"m")
    print(d)