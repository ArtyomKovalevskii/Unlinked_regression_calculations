import numpy as np
import matplotlib.pyplot as plt
from sympy.functions.special.gamma_functions import uppergamma
from scipy.special import binom
from scipy import stats
from math import sqrt, log, exp, pi, factorial
import pandas as pd
import seaborn as sns



file_path = 'Birch.xlsx'

df = pd.read_excel(file_path)
#X=np.log(df['Diameter at chest height, cm'].to_numpy())
#Y=np.log(df['Measured height, m'].to_numpy())
Y=np.log(df['Diameter at chest height, cm'].to_numpy())
X=np.log(df['Measured height, m'].to_numpy())
#X=df['Diameter at chest height, cm'].to_numpy()
#Y=df['Measured height, m'].to_numpy()

X=X[:500]
Y=Y[:500]
#X=X[500:]
#Y=Y[500:]

mean_X=np.mean(X)
mean_Y=np.mean(Y)

print(mean_X)
print(mean_Y)


# skewness
print('skewness')
centered_X=X-mean_X
centered_Y=Y-mean_Y

skewness_X=np.mean(centered_X**3)/np.var(centered_X)**1.5
print(skewness_X)
p_skewness_X=2*stats.norm.sf((len(X)/6)**0.5*abs(skewness_X))
print(p_skewness_X)

skewness_Y=np.mean(centered_Y**3)/np.var(centered_Y)**1.5
print(skewness_Y)
p_skewness_Y=2*stats.norm.sf((len(Y)/6)**0.5*abs(skewness_Y))
print(p_skewness_Y)

a_3=np.mean(centered_Y**3)/np.mean(centered_X**3)
sign_a_3=1
if a_3<0:
    sign_a_3=-1
a_3=sign_a_3*(abs(a_3))**(1/3)
print(a_3)
b_3=mean_Y-a_3*mean_X
print(b_3)
sigma_2_3=np.var(Y)-np.var(X)*a_3**2
print(sigma_2_3**0.5)



# kurtosis
print('kurtosis')

kurtosis_X=np.mean(centered_X**4)/np.var(centered_X)**2-3
print(kurtosis_X)
p_kurtosis_X=2*stats.norm.sf((len(X)/24)**0.5*abs(kurtosis_X))
print(p_kurtosis_X)

kurtosis_Y=np.mean(centered_Y**4)/np.var(centered_Y)**2-3
print(kurtosis_Y)
p_kurtosis_Y=2*stats.norm.sf((len(Y)/24)**0.5*abs(kurtosis_Y))
print(p_kurtosis_Y)

print()
a_4=kurtosis_Y*np.var(centered_Y)**2/kurtosis_X/np.var(centered_X)**2
#a_4=sign_a_3*a_4**(1/4)
a_4=a_4**(1/4)
print(a_4)
b_4=mean_Y-a_4*mean_X
print(b_4)


a_41=-a_4
print(a_41)

b_41=mean_Y-a_41*mean_X
print(b_41)
sigma_2_4=np.var(Y)-np.var(X)*a_4**2
print(sigma_2_4)


x=np.linspace(min(X),max(X))
y3=a_3*x+b_3
y3_up=y3+1.96*sigma_2_3**0.5
y3_down=y3-1.96*sigma_2_3**0.5
y4=a_4*x+b_4
y41=a_41*x+b_41
y4_up=y4+1.96*sigma_2_4**0.5
y4_down=y4-1.96*sigma_2_4**0.5


# 2. Create a 2x2 grid of subplots
# 'fig' is the entire figure, 'axs' is a 2D array of the four individual axes/plots
fig, axs = plt.subplots(2, 2, figsize=(10, 8))
#fig.suptitle('2x2 Grid of Plots')

# 3. Plot data on each subplot
sns.histplot(y=Y, ax=axs[0, 0])
axs[0, 0].set_title('Logarithm of diameter histogram')
axs[0, 0].set(ylabel='Logarithm of diameter')
    
data = pd.DataFrame({'x': X, 'y': Y})
sns.regplot(x='x', y='y', data=data, ax=axs[0, 1], line_kws=dict(color="r"))    

axs[0, 1].plot(x, y3, 'tab:orange')
axs[0, 1].plot(x, y3_up, 'tab:green')
axs[0, 1].plot(x, y3_down, 'tab:green')
axs[0, 1].set_title('Regression Based on Skewness')
axs[0, 1].set(xlabel='Logarithm of height', ylabel='Logarithm of diameter')
    

sns.histplot(x=X, ax=axs[1, 1])
axs[1, 1].set_title('Logarithm of height histogram')
axs[1, 1].set(xlabel='Logarithm of height')
    

#axs[1, 1].plot(x, y4, 'tab:gray')
#axs[1, 0].plot(x, y41, 'tab:orange')
#axs[1, 0].plot(x, y4_up, 'tab:blue')
#axs[1, 0].plot(x, y4_down, 'tab:blue')
#axs[1, 0].plot(x, y41_up, 'tab:blue')
#axs[1, 0].plot(x, y41_down, 'tab:blue')
data = pd.DataFrame({'x': X, 'y': Y})
sns.regplot(x='x', y='y', data=data, ax=axs[1, 0], line_kws=dict(color="r"))    
axs[1, 0].plot(x, y4, 'tab:orange')
axs[1, 0].set_title('Regression Based on Kurtosis')
axs[1, 0].set(xlabel='Logarithm of height', ylabel='Logarithm of diameter')
axs[1, 0].plot(x, y4_up, 'tab:green')
axs[1, 0].plot(x, y4_down, 'tab:green')

# 4. Add common labels and adjust layout
for ax in axs.flat:
    ax.grid(True)
plt.tight_layout(rect=[0, 0.03, 1, 0.95]) # Adjust layout to prevent title overlap

# 5. Display the plot
plt.show()

print('st')
a_st=np.mean(centered_X*centered_Y)/np.mean(centered_X**2)
b_st=np.mean(Y)-a_st*np.mean(X)
sigma_st=(np.mean((Y-a_st*X-b_st)**2))**0.5

print(a_st, b_st, sigma_st)

print(round(skewness_X,3),'&',p_skewness_X,'&',round(kurtosis_X,3),'&',p_kurtosis_X)
print(round(skewness_Y,3),'&',p_skewness_Y,'&',round(kurtosis_Y,3),'&',p_kurtosis_Y)
print()
sigma_3=sigma_2_3**0.5
sigma_4=sigma_2_4**0.5

print(round(a_3,3),'&',round(b_3,3),'&',round(sigma_3,3))
print(round(a_4,3),'&',round(b_4,3),'&',round(sigma_4,3))
print(round(a_st,3),'&',round(b_st,3),'&',round(sigma_st,3))



