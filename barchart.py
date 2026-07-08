
#plt.bar(x,height,color="color_name",width=value,label="label_name")
'''import matplotlib.pyplot as plt
product=['A','B','C','D']
sales=[1000,1500,800,1200]
plt.bar(product,sales,color="yellow",label="Sales 2025")
plt.xlabel("Product")
plt.ylabel("Sales")
plt.title("Product Sales Comparison")
plt.legend()
plt.show()
'''

#horizontal
'''import matplotlib.pyplot as plt
product=['A','B','C','D']
sales=[1000,1500,800,1200]
plt.barh(product,sales,color="yellow",label="Sales 2025")
plt.xlabel("Product")
plt.ylabel("Sales")
plt.title("Product Sales Comparison")
plt.legend()
plt.show()
'''

#pie chart
#plt.pie(values,label="label_list",colors="color_name",autopct="%1.1f%%")
'''import matplotlib.pyplot as plt
regions=["North","South","East","West"]
revenue=[3000,2000,1500,1000]
plt.pie(revenue,labels=regions,autopct="%1.1f%%",colors=['gold','silver','pink','skyblue'])
plt.title("Revenue Contribution By Region")
plt.show()
'''

#plotting histrograms
#plt.hist(data,bins=number_of_bins,color="color_name",edgecolor="black")
import matplotlib.pyplot as plt
scores=[45,67,89,56,78,92,50,74,81,34,90,68,99,77,69,70,59]
plt.hist(scores,bins=5,color="purple",edgecolor="black")
plt.xlabel("Score range")
plt.ylabel("Number of students")
plt.title("Score distribution of Students")
plt.show()
