import matplotlib.pyplot as plt 
state = ["Punjab","Haryana","U.P","Jharkahnd","Bihar","Rajasthan"]
area = [200,120,100,40,80,30]
plt.pie(area,labels = state, autopct = "%1.2f%%",shadow = True)
plt.title("Rice cultivation percentage")
plt.show()