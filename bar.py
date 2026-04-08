import matplotlib.pyplot as plt 
state = ["Punjab","Haryana","U.P","Jharkhand","Bihar","Rajasthan"]
area = [200,120,100,40,80,30]
plt.bar (state,area,color = "green",edgecolor = "yellow")
plt.xlabel("state")
plt.ylabel("area(lachectares)")
plt.title("rice cultivation")
plt.show ()
