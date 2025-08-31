import pandas as pd
import matplotlib.pyplot as plt
data = pd.read_csv("ToyotaCorolla.csv") 
x=data['KM']
y=data['Doors'] 
plt.scatter(x,y,c=data['Price'],cmap="jet") 
plt.title("scatter plot")
plt.show()