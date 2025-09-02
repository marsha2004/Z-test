#Z test
import pandas as pd
import numpy as np
from statsmodels.stats import weightstats as stests

# load dataset
data=pd.read_csv(r"C:\Users\HASAN ENTERPRISES\Desktop\Coding\Pandas programming\data.csv.csv")
# print(data.head(5))

# taking the coloumn where z test will be performed
pulse=data['Pulse']
print("Data:",pulse.head(5))

# taking mean
mean=np.mean(pulse)
int_mean=int(mean)
print("Mean:",int_mean)

# taking samples from the data(column we are using for z test)
pulse_sample=np.random.choice(pulse,size=20)
print("Samples:",pulse_sample)

# taking z z-test
z_test,p_value=stests.ztest(pulse_sample,value=int_mean)

print(f"Z test:{z_test} , P value:{p_value}")

# checking if null hypothesis is correct  
if p_value < 0.05:
    print("We reject the null hypothesis")
else:
    print("We accept the null hypothesis")