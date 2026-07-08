'''import matplotlib.pyplot as plt
x=[1,2,3,4]
y=[10,20,15,25]
plt.plot(x,y)
plt.show()
'''

'''
import matplotlib.pyplot as plt
x=['Mon','Tues','Wed','Thur','Fri'] #x-axis
y=[10,15,7,20,12] #y-axis
plt.plot(x,y)
plt.title("Bakery Sales this Week")
plt.xlabel("Day of the Week")
plt.ylabel("Sales Per Day")
plt.show()
'''

#plt.plot(x,y,color="color_name",linestyle="line_style",linewidth=value,marker="marker symbol",label="label_name")
'''import matplotlib.pyplot as plt
months=[1,2,3,4]
sales=[1000,1500,1200,1800]
plt.plot(months,sales,color="blue",linestyle="--",linewidth=2,marker='o',label="2025 sales data")
plt.show()
'''


import matplotlib.pyplot as plt
months=[1,2,3,4]
sales=[1000,1500,1200,1800]
plt.plot(months,sales,color="blue",linestyle="--",linewidth=2,marker='o',label="2025 sales data")
plt.xlabel("Months")
plt.ylabel("Sales per month")
plt.title("Monthly sales Data Report") #upper left/right->top left corner
                                       #lower left/right->bottom right conrner

plt.legend(loc="lower right")
plt.grid(color="grey",linestyle=":",linewidth=1)
plt.xlim(1,4)
plt.ylim(0,2000)
plt.xticks([1,2,3,4],['M1','M2','M3','M4'])
plt.show()
