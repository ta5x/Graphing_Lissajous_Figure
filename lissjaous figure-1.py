import math
import matplotlib.pyplot as plt

t=0
A1=float(input("Amplitude of 1st SHM:"))
A2=float(input("Amplitude of 2nd SHM:"))

ans = input("Do the SHMs have the same frequencies? (y/n): ").strip().lower()
if ans not in ("y", "n"):
    print("Please enter 'y' or 'n'.")
    exit()

if ans == "y":
    w1=w2=float(input("Enter the frequency fo the SHMs in rad/s:"))
else:
    w1=float(input("Frequency of 1st SHM in rad/s:"))
    w2=float(input("Frequency of 2nd SHM in rad/s:"))

ans1=input("Would you like to enter the phase difference in radians or degrees? (r/d):").strip().lower()
if ans1 not in ("r","d"):
    print("Please enter 'r' for radians, and 'd' for degrees")
    exit()

phi=float(input("enter the phase difference between the two:"))
x=[]
y=[]
if ans1=="d":
    while len(x)!=1000:
            xn=A1*math.sin(w1*t)
            x.append(xn)
            yn=A2*math.cos(w2*t + math.radians(phi))
            y.append(yn)
            t+=0.001
else:
    while len(x)!=1000:
            xn=A1*math.sin(w1*t)
            x.append(xn)
            yn=A2*math.cos(w2*t + phi)
            y.append(yn)
            t+=0.001

plt.plot(x,y,color="blue",label="lissajous figure")
plt.grid(True)
plt.legend()
plt.axis("equal")
plt.show()
    
