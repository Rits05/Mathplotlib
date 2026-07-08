#savefig('file_name.extension,dpi=value,bbox_inches='tight)
import matplotlib.pyplot as plt
x=[1,2,3,4]
y=[10,20,15,25]
plt.plot(x,y,color='blue',marker='o')
plt.title("Simple Line plot")
plt.xlabel("X- Axis")
plt.ylabel("Y-Axis")
plt.savefig("Line_plot.png",dpi=300,bbox_inches='tight')
plt.show()