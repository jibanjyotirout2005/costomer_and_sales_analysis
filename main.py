import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import math
import sqlite3

customer=pd.read_csv("customers_data.csv")
order=pd.read_csv("orders_data.csv")

# show data set
# print(customer)
# print(order)

# data set information
print(customer.columns.to_list())
print(order.columns.to_list())
# print(customer.info())
# print(order.info())
# print(customer.shape)
# print(order.shape) 

# print(customer.isnull().sum())
# print(order.isnull().sum())

# print(customer.duplicated().sum())
# print(order.duplicated().sum())
# order=order.drop_duplicates()
# print(order.shape) 

# data cleaning

# customer table

# customer["customer_id"]=customer["customer_id"].str.strip().str.lower()
# customer["customer_name"]=customer["customer_name"].str.strip().str.lower()
# customer["email"]=customer["email"].str.strip().str.lower()
# customer["email"] = customer["email"].fillna("unknown")
# customer["city"]=customer["city"].str.strip().str.lower()
# customer["state"]=customer["state"].str.strip().str.lower()
# customer["signup_date"] = (customer["signup_date"].str.replace("/", "-", regex=False).str.strip())

# customer["signup_date"] = pd.to_datetime(
#     customer["signup_date"],
#     format="mixed",
#     errors="coerce"
# )
# print(customer.info())
# customer.to_csv("customers_data.csv",index=False)

# # orders table

# order["customer_id"]=order["customer_id"].str.strip().str.lower()
# order["product_name"]=order["product_name"].str.strip().str.lower()
# order["category"]=order["category"].str.strip().str.lower()
# order["price"] = (
#     order["price"]
#     .astype(str)
#     .str.strip()
#     .str.replace("₹", "", regex=False)
#     .str.replace(",", "", regex=False)
# )

# order["price"] = pd.to_numeric(order["price"], errors="coerce")


# order["sales"] = (
#     order["sales"]
#     .astype(str)
#     .str.strip()
#     .str.replace(",", "", regex=False)
# )

# order["sales"] = pd.to_numeric(order["sales"], errors="coerce")


# order["profit"] = (
#     order["profit"]
#     .astype(str)
#     .str.strip()
#     .str.replace(",", "", regex=False)
# )

# order["profit"] = pd.to_numeric(order["profit"], errors="coerce")
# order["order_date"] = (order["order_date"].str.replace("/", "-", regex=False).str.strip())
# order["order_date"] = pd.to_datetime(
#     order["order_date"],
#     format="mixed",
#     errors="coerce"
# )
# order["payment_mode"]=order["payment_mode"].str.strip().str.lower()
# print(order.info())

# print(
#     order.loc[
#         order["sales"].isnull(),
#         ["order_id"]
#     ]
# )
# # Fill using quantity × price
# order["sales"] = order["sales"].fillna(
#     order["quantity"] * order["price"]
# )
# order["profit"] = order["profit"].abs()
# order.to_csv("orders_data.csv",index=False)


# # Analysis

# # customer table
# # 1. Total customer
# print(f"Total Customer = {customer['customer_id'].nunique()}")
# # 2.customers by city
# print(f"Total Customer from city :\n{customer["city"].value_counts()}")
# # 3.customers by state
# print(f"Total Customer from state:\n{customer["state"].value_counts()}")
# # 4.least 5 customer by date
# print(customer.sort_values("signup_date",ascending=False).head(5))

# # order table
# # 1.Total sale and total profit
# print(f"Total sale = {order["sales"].sum()}\nTotal profit = {order["profit"].sum()}")
# # 2.top 5 product by sales
# top=order.groupby("product_name")["sales"].sum().head(5).sort_values(ascending=False)
# print(f"top 5 product by sale :\n{top}")
# # 3.top 5 product by profit
# top=order.groupby("product_name")["profit"].sum().head(5).sort_values(ascending=False)
# print(f"top 5 product by profit :\n{top}")
# # 4.categoty perfomance
# perf=order.groupby("category")["sales"].sum().sort_values(ascending=False)
# print(f"category by sales :\n{perf}")
# # 5.payment mode uses
# print(f"mode:\n{order["payment_mode"].value_counts()}")
# # 6.month sale trnd
# order["order_date"]=pd.to_datetime(order["order_date"])
# order["month"]=order["order_date"].dt.month
# sale=order.groupby("month")["sales"].sum()
# print(f"month by sale \n {sale}")
# # 7.avg order Value
# avg=order["sales"].mean()
# print(f"avg order value : {avg}")
# # 8.highest single order
# print(order.sort_values("sales",ascending=False).head(1))
# # 9.loss order
# print(order[order["profit"]<0])
# # 10.quantity vs sale
# print(f"quantity vs sale \n {order[["quantity","sales"]].corr()}")


df = customer.merge(order, on="customer_id", how="inner")
# # print(df.to_string())
# # combine
# # 1.city wise sale
# ci=df.groupby("city")["sales"].sum()
# print(f"city wise sale: \n{ci}")
# # 2.state wise sale
# sa=df.groupby("state")["sales"].sum()
# print(f"state wise sale: \n{sa}")
# # 3.top customer by sale
# top=df.groupby("customer_name")["sales"].sum().sort_values(ascending=False)
# print(f"customer wise sale: \n{top}")


# # sql based
# conn=sqlite3.connect("sales_data.db")
# customer.to_sql("customers",conn,if_exists="replace",index=False)
# order.to_sql("orders",conn,if_exists="replace",index=False)
# query="""SELECT name
# FROM sqlite_master
# WHERE type='table';"""
# print(pd.read_sql_query(query,conn))
# query="""SELECT *
#          from customers;"""
# print(pd.read_sql_query(query,conn))
# query="""SELECT *
#          from orders;"""
# print(pd.read_sql_query(query,conn))
# query="""SELECT distinct count(*) as "Total customer" from customers;"""
# print(pd.read_sql_query(query,conn))
# query="""SELECT city,count(*) as "total customer"
#          from customers
#          group by city;"""
# print(pd.read_sql_query(query,conn))
# query="""SELECT customer_name,signup_date
#          from customers
#          order by signup_date desc limit 5;"""
# print(pd.read_sql_query(query,conn))

# query="""SELECT 
#     SUM(sales) AS total_sales,
#     SUM(profit) AS total_profit
# FROM orders;"""
# print(pd.read_sql_query(query,conn))

# query="""SELECT product_name,
#        SUM(sales) AS total_sales
# FROM orders
# GROUP BY product_name
# ORDER BY total_sales DESC
# LIMIT 5;"""
# print(pd.read_sql_query(query,conn))

# query="""SELECT payment_mode,
#        COUNT(*) AS total_orders
# FROM orders
# GROUP BY payment_mode
# ORDER BY total_orders DESC;"""
# print(pd.read_sql_query(query,conn))

# query="""SELECT AVG(sales) AS avg_order_value
# FROM orders;"""
# print(pd.read_sql_query(query,conn))

# query="""SELECT *
# FROM orders
# WHERE profit < 0;"""
# print(pd.read_sql_query(query,conn))

# query="""SELECT c.city,
#        SUM(o.sales) AS total_sales
# FROM customers c
# JOIN orders o
# ON c.customer_id = o.customer_id
# GROUP BY c.city
# ORDER BY total_sales DESC;"""
# print(pd.read_sql_query(query,conn))

# query="""SELECT customer_id,
#        COUNT(*) AS total_orders
# FROM orders
# GROUP BY customer_id
# HAVING COUNT(*) > 1;"""
# print(pd.read_sql_query(query,conn))

# # visualization
# fig,axes=plt.subplots(2,3,figsize=(18,10))
# plt.suptitle("Customer and Order Analysis Dashboard",fontsize=18,fontweight="bold")
# # 1.product wise sale
# order.groupby("product_name")["sales"].sum().sort_values(ascending=False).plot(kind="bar",ax=axes[0,0])
# axes[0,0].set_title("Product wise sale")
# axes[0,0].set_xlabel("Product")
# axes[0,0].set_ylabel("Sales")

# # 2.category wise sale
# order.groupby("category")["sales"].sum().sort_values(ascending=False).plot(kind="bar",ax=axes[0,1])
# axes[0,1].set_title("Category wise sale")
# axes[0,1].set_xlabel("Category")
# axes[0,1].set_ylabel("Sales")

# # 3.city wise sale
# df.groupby("city")["sales"].sum().sort_values(ascending=False).plot(kind="bar",ax=axes[0,2])
# axes[0,2].set_title("City wise sale")
# axes[0,2].set_xlabel("City")
# axes[0,2].set_ylabel("Sales")

# # 4.payment mode
# order["payment_mode"].value_counts().sort_values(ascending=False).plot(kind="pie",autopct="%1.1f%%",ax=axes[1,0])
# axes[1, 0].set_title("Payment Mode Distribution")

# # 5.product wise profit
# order.groupby("product_name")["profit"].sum().sort_values(ascending=False).plot(kind="bar",ax=axes[1,1])
# axes[1,1].set_title("Product wise profit")
# axes[1,1].set_xlabel("Product")
# axes[1,1].set_ylabel("Profit")

# # 6.month wise sale
# order["order_date"] = pd.to_datetime(order["order_date"])
# order["month"]=order["order_date"].dt.month
# order.groupby("month")["sales"].sum().sort_values(ascending=False).plot(kind="line",marker="o",ax=axes[1,2])
# axes[1,2].set_title("Month wise Sale")
# axes[1,2].set_xlabel("Month")
# axes[1,2].set_ylabel("Sale")
# plt.show()


# # summery
# print(f"Total Customer : {customer["customer_id"].nunique()}")
# print(f"Total Order : {order["order_id"].nunique()}")
# print(f"Total Sales : {order["sales"].sum()}")
# print(f"Average Sales : {order["sales"].mean()}")
# print(f"Highest Order value : {order["sales"].max()}")
# print(f"Lowest Order Valur: {order["sales"].min()}")
# print(f"Total Profit : {order["profit"].sum()}")
print(f"Unique Product : {order["product_name"].nunique()}")
print(f"Unique Product : {order["product_name"].unique()}")
# print(f"Unique Categoty : {order["category"].nunique()}")

# best_product=order.groupby("product_name")["sales"].sum().idxmax()
# best_category=order.groupby("category")["sales"].sum().idxmax()
# best_city=df.groupby("city")["sales"].sum().idxmax()
# best_customer=df.groupby("customer_name")["sales"].sum().idxmax()


# print(f"Best Product : {best_product}")
# print(f"Best Category : {best_category}")
# print(f"Best City : {best_city}")
# print(f"Best Customer : {best_customer}")
# print(order.groupby("category").agg({
#     "sales":"sum",
#     "profit":"mean"
# }))

# print(order.groupby("category").agg({
#     "sales":["sum","mean","max"],
#     "profit":["sum","mean"]
# }))



# print(pd.pivot_table(
#     order,
#     values="sales",
#     index="category",
#     columns="payment_mode",
#     aggfunc="sum"
# ))
# print(pd.pivot_table(
#     df,
#     values="sales",
#     index="customer_id",
#     columns="category",
#     aggfunc="sum",
#     fill_value=0
# ))

# order["profit_status"] = order["profit"].apply(
#     lambda x: "profit" if x > 0 else "loss"
# )
# order["sales_rank"] = order["sales"].rank(
#     ascending=False
# )
# order.to_csv("orders_data.csv",index=False)

# print(pd.crosstab(
#     order["product_name"],
#     order["payment_mode"]
# ))