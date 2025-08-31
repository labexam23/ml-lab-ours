import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import load_iris
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis 
X=load_iris().data
y=load_iris().target 
lda=LinearDiscriminantAnalysis(n_components=2) 
X_projected=lda.fit_transform(X,y)
print("shape of data:",X.shape)
print("shape of transformed data:",X_projected.shape)
 
ld1=X_projected[:,0] 
ld2=X_projected[:,1] 
plt.scatter(ld1,ld2,c=y,cmap="jet") 
plt.xlabel("linear discriminant 1")
plt.ylabel("linear discriminant 2")
plt.title("LDA of iris dataset(sklearn Implementation)") 
plt.show()
