import numpy as np
import matplotlib.pyplot as plt
from sympy.functions.special.gamma_functions import uppergamma
from scipy.special import binom
from scipy import stats
from math import sqrt, log, exp, pi, factorial
import pandas as pd
import seaborn as sns

# Define the file path and the value to filter by
file_path = 'Volgmed_2013.xlsx'
prescribed_value = 'жен'
column_to_check = 'Пол'

# Read the Excel file into a pandas DataFrame
df = pd.read_excel(file_path)

# Filter the DataFrame for rows where the 'Region' column matches the prescribed value
filtered_df = df[df[column_to_check] == prescribed_value]

# Optional: Print the original and filtered dataframes to verify
#print("Original DataFrame:")
#print(df)
#print("Filtered DataFrame:")
#print(filtered_df)

# You can now work with 'filtered_df', which only contains the rows you need
# For example, save the filtered data to a new Excel file

df_not_null= filtered_df[filtered_df['Сила правой руки, кг'].notnull()]
#print(df_not_null)        

right_hand_strength = df_not_null['Сила правой руки, кг'].to_numpy()
#print(right_hand_strength)




df2 = pd.read_excel('baby-weights.xlsx')
baby_weight=df2['Baby Weight (kg)'].to_numpy()
#print(baby_weight)

print(len(right_hand_strength))
print(len(baby_weight))



mean_right_hand_strength=np.mean(right_hand_strength)
mean_baby_weight=np.mean(baby_weight)

print(np.mean(right_hand_strength))
print(np.mean(baby_weight))


a_hat=np.mean(baby_weight)/np.mean(right_hand_strength)
sigma_2_hat=np.mean(baby_weight**2)-np.mean(right_hand_strength**2)*a_hat**2
R_2_hat=1-sigma_2_hat/np.var(baby_weight)
print(a_hat,sigma_2_hat,R_2_hat)

# skewness
print('skewness')
centered_right_hand_strength=right_hand_strength-mean_right_hand_strength
centered_baby_weight=baby_weight-mean_baby_weight

skewness_right_hand_strength=np.mean(centered_right_hand_strength**3)/np.var(centered_right_hand_strength)**1.5
print(skewness_right_hand_strength)
p_skewness_right_hand_strength=2*stats.norm.sf((len(right_hand_strength)/6)**0.5*abs(skewness_right_hand_strength))
print(p_skewness_right_hand_strength)

skewness_baby_weight=np.mean(centered_baby_weight**3)/np.var(centered_baby_weight)**1.5
print(skewness_baby_weight)
p_skewness_baby_weight=2*stats.norm.sf((len(baby_weight)/6)**0.5*abs(skewness_baby_weight))
print(p_skewness_baby_weight)

a_3=np.mean(centered_baby_weight**3)/np.mean(centered_right_hand_strength**3)
sign_a_3=1
if a_3<0:
    sign_a_3=-1
a_3=sign_a_3*(abs(a_3))**(1/3)
print(a_3)
b_3=mean_baby_weight-a_3*mean_right_hand_strength
print(b_3)
sigma_2_3=np.var(baby_weight)-np.var(right_hand_strength)*a_3**2
print(sigma_2_3**0.5)


# kurtosis
print('kurtosis')

kurtosis_right_hand_strength=np.mean(centered_right_hand_strength**4)/np.var(centered_right_hand_strength)**2-3
print(kurtosis_right_hand_strength)
p_kurtosis_right_hand_strength=2*stats.norm.sf((len(right_hand_strength)/24)**0.5*abs(kurtosis_right_hand_strength))
print(p_kurtosis_right_hand_strength)

kurtosis_baby_weight=np.mean(centered_baby_weight**4)/np.var(centered_baby_weight)**2-3
print(kurtosis_baby_weight)
p_kurtosis_baby_weight=2*stats.norm.sf((len(baby_weight)/24)**0.5*abs(kurtosis_baby_weight))
print(p_kurtosis_baby_weight)

print()
a_4=kurtosis_baby_weight*np.var(centered_baby_weight)**2/kurtosis_right_hand_strength/np.var(centered_right_hand_strength)**2
#a_4=sign_a_3*a_4**(1/4)
a_4=a_4**(1/4)
print(a_4)
b_4=mean_baby_weight-a_4*mean_right_hand_strength
print(b_4)


a_41=-a_4
print(a_41)

b_41=mean_baby_weight-a_41*mean_right_hand_strength
print(b_41)
sigma_2_4=np.var(baby_weight)-np.var(right_hand_strength)*a_4**2
print(sigma_2_4**0.5)


x=np.linspace(min(right_hand_strength),max(right_hand_strength))
y3=a_3*x+b_3
y3_up=y3+1.96*sigma_2_3**0.5
y3_down=y3-1.96*sigma_2_3**0.5
y4=a_4*x+b_4
y41=a_41*x+b_41
y4_up=y4+1.96*sigma_2_4**0.5
y4_down=y4-1.96*sigma_2_4**0.5
y41_up=y41+1.96*sigma_2_4**0.5
y41_down=y41-1.96*sigma_2_4**0.5


# 2. Create a 2x2 grid of subplots
# 'fig' is the entire figure, 'axs' is a 2D array of the four individual axes/plots
fig, axs = plt.subplots(2, 2, figsize=(10, 8))
#fig.suptitle('2x2 Grid of Plots')

# 3. Plot data on each subplot
sns.histplot(y=baby_weight, ax=axs[0, 0])
axs[0, 0].set_title('Historgam for Baby Weight')
axs[0, 0].set(ylabel='Baby Weight')
    

axs[0, 1].plot(x, y3, 'tab:orange')
axs[0, 1].plot(x, y3_up, 'tab:blue')
axs[0, 1].plot(x, y3_down, 'tab:blue')
axs[0, 1].set_title('Regression Based on Skewness')
axs[0, 1].set(xlabel='Right Hand Strength', ylabel='Baby Weight')
    

sns.histplot(x=right_hand_strength, ax=axs[1, 1])
axs[1, 1].set_title('Histogram for Right Hand Strength')
axs[1, 1].set(xlabel='Right Hand Strength')
    

#axs[1, 1].plot(x, y4, 'tab:red')
axs[1, 0].plot(x, y4, 'tab:orange')
axs[1, 0].plot(x, y41, 'tab:orange')
axs[1, 0].plot(x, y4_up, 'tab:blue')
axs[1, 0].plot(x, y4_down, 'tab:blue')
axs[1, 0].plot(x, y41_up, 'tab:blue')
axs[1, 0].plot(x, y41_down, 'tab:blue')
axs[1, 0].set_title('Regressions Based on Kurtosis')
axs[1, 0].set(xlabel='Right Hand Strength', ylabel='Baby Weight')
    

# 4. Add common labels and adjust layout
for ax in axs.flat:
    #ax.set(xlabel='Right Hand Strength', ylabel='Baby Weight')
    ax.grid(True)
plt.tight_layout(rect=[0, 0.03, 1, 0.95]) # Adjust layout to prevent title overlap

# 5. Display the plot
plt.show()
