import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
stock_a= [100,200,300,400,500]
stock_b= [150,250,350,450,550]
n=len(stock_a)
mean_stock_a= sum(stock_a)/n
mean_stock_b= sum(stock_b)/n
diff_prod=0
diff_prod_sum=0
for i in range(n):
    diff_a = stock_a[i] - mean_stock_a
    diff_b = stock_b[i] - mean_stock_b
    diff_prod_sum+= diff_a * diff_b

covariance= diff_prod_sum / (n-1)
print(covariance) 
