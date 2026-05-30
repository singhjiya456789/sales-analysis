import numpy as np
import pandas as pd
import matplotlib.pyplot as plt 

#Data Loading
df=pd.read_csv("train.csv")

print(df.head())
print()

#Data cleaning and Info
print()
print(df.isnull().sum())

print()
df=df.dropna()#removing the missing values
print()

print(df.head())
print()

print(df.info())
print()

#Basics Stats and data Analysis
total_sales=df["Sales"].sum()

print("Total sales")
print(total_sales)

print(np.mean(df["Sales"]))#mean of sales
print()

print(df.loc[df["Category"]=="Furniture"])#printing the row with furniture catefory
print()
print(df.loc[df["Region"]=="South"])#row with  south region 
print()

print(df["Sales"].describe())
print()

print("Best Selling Product")
bestsalesproduct =df[df["Sales"]==df["Sales"].max()]
print(bestsalesproduct)
print()

categorys= df[df["Category"]=="Furniture"]
print(categorys[["Product Name","Sales","State"]])#print the productname sales and state of  furniture category 
print()

print("New order To Oldest ")
newest= df.sort_values(by="Order Date" , ascending=False)
print(newest)
print()

print("Group product  by category and gives 1st row ")
print(df.groupby("Category")["Product Name"].first()) # gives the first row 
print()

print("Group product  by sub-category and gives 1st row ")
print(df.groupby("Sub-Category")["Product Name"].first())
print()

print("Gives the  row with west region:")
print(df[df["Region"]=="West"])
print()

print("Total product per region : ")
print(df.groupby("Region")["Product Name"].count())
print()

print("Highest sales")
highsell= df[df["Sales"]==df["Sales"].max()]
print(highsell)
print()

print("Lowest Sales")
lowestsell= df[df["Sales"]==df["Sales"].min()]
print(lowestsell)
print()


print("average sales per category:")
category_sale=df.groupby("Category")["Sales"].mean()
print(category_sale)



print("Region with highest sale:")
sales_values=df.groupby("Region")["Sales"].sum()
print(sales_values)
print()

top_category=category_sale.idxmax()
print("Insight : Highest selling category is:",top_category)

top_region=sales_values.idxmax()
print("Insight: Most profitable region:",top_region)
#Visualization
plt.title("Sales by Region")
plt.bar(sales_values.index,sales_values.values)
plt.xlabel("Region")
plt.ylabel("Sales")
plt.savefig("images/region_sales.png")
plt.show()

plt.title("Sales by Category")
plt.pie(category_sale.values, labels=category_sale.index , autopct="%1.1f%%")
plt.savefig("images/category_sales.png")
plt.show()


