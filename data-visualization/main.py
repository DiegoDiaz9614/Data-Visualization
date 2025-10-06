import pandas as pd
import matplotlib.pyplot as plt

# Load the data
df3 = pd.read_csv('df3.csv')  # make sure your file is named df3.csv
df3.info()
df3.head()

# ** Recreate this scatter plot of b vs a. Note the color and size of the points. Also note the figure size. See if you can figure out how to stretch it in a similar fashion. Remember back to your matplotlib lecture...**
plt.figure(figsize=(10,6))
plt.scatter(df3['a'], df3['b'], color='red', s=df3['c']*20, alpha=0.6)
plt.title('Scatter Plot of b vs a')
plt.xlabel('a')
plt.ylabel('b')
plt.show()

# ** Create a histogram of the 'a' column.**
plt.figure(figsize=(8,5))
plt.hist(df3['a'], bins=30, color='blue', edgecolor='black', alpha=0.7)
plt.title('Histogram of a')
plt.show()

# ** These plots are okay, but they don't look very polished. Use style sheets to set the style to 'ggplot' and redo the histogram from above. Also figure out how to add more bins to it.**
plt.style.use('ggplot')
plt.figure(figsize=(8,5))
plt.hist(df3['a'], bins=40, color='green', edgecolor='black', alpha=0.7)
plt.title('Histogram of a (ggplot style, more bins)')
plt.show()

# ** Create a boxplot comparing the a and b columns.**
plt.figure(figsize=(8,5))
plt.boxplot([df3['a'], df3['b']], labels=['a', 'b'])
plt.title('Boxplot of a vs b')
plt.show()

# ** Create a kde plot of the 'd' column **
# ** Figure out how to increase the linewidth and make the linestyle dashed. (Note: You would usually not dash a kde plot line)**
plt.figure(figsize=(8,5))
df3['d'].plot.kde(lw=3, ls='--', color='purple')  # linewidth=3, dashed line
plt.title('KDE Plot of d')
plt.show()

# ** Create an area plot of all the columns for just the rows up to 30. (hint: use .ix).**
plt.figure(figsize=(10,6))
df3.iloc[:30].plot.area(alpha=0.5)
plt.title('Area Plot of First 30 Rows')
plt.show()

# ** Bonus Challenge!**
# ** Notice how the legend in our previous figure overlapped some of actual diagram. Can you figure out how to display the legend outside of the plot as shown below?**
plt.figure(figsize=(10,6))
ax = df3.iloc[:30].plot.area(alpha=0.5)
plt.title('Area Plot with Legend Outside')
ax.legend(loc='center left', bbox_to_anchor=(1.0, 0.5))
plt.show()
