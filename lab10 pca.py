import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import load_iris
from sklearn.decomposition import PCA as SklearnPCA 
x=load_iris().data
y=load_iris().target 
PCA=SklearnPCA(n_components=2) 
X_projected=PCA.fit_transform(x) 
print("Shape of data:",x.shape)
print("shape of transformed data:",X_projected.shape)
 
pc1=X_projected[:,0] 
pc2=X_projected[:,1] 
plt.scatter(pc1,pc2,c=y,cmap="jet") 
plt.xlabel("princpal component 1")
plt.ylabel("principal component 2")
plt.title("PCA of Iris dataset(sklearn Implementation)")
plt.show()