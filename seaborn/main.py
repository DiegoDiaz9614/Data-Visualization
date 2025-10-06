import seaborn as sns
import matplotlib.pyplot as plt

# Set up seaborn
sns.set_style('whitegrid')

# Load the Titanic dataset
titanic = sns.load_dataset('titanic')

# Preview
print(titanic.head())

# Plot 1 – Distribution of ages
plt.figure(figsize=(8,5))
sns.histplot(titanic['age'].dropna(), bins=30, kde=False)
plt.title('Distribution of Passenger Ages')
plt.show()

# Plot 2 – Count of passengers by class
plt.figure(figsize=(8,5))
sns.countplot(data=titanic, x='class')
plt.title('Count of Passengers by Class')
plt.show()

# Plot 3 – Distribution of ages by class
plt.figure(figsize=(8,5))
sns.boxplot(data=titanic, x='class', y='age')
plt.title('Age Distribution by Class')
plt.show()

# Plot 4 – Survival count by sex
plt.figure(figsize=(8,5))
sns.countplot(data=titanic, x='sex', hue='survived')
plt.title('Survival Count by Sex')
plt.show()

# Plot 5 – Distribution of fares
plt.figure(figsize=(8,5))
sns.histplot(titanic['fare'], bins=40, kde=True)
plt.title('Fare Distribution')
plt.show()

# Plot 6 – Correlation heatmap
plt.figure(figsize=(10,6))
sns.heatmap(titanic.corr(numeric_only=True), cmap='coolwarm', annot=True)
plt.title('Correlation Heatmap')
plt.show()

# Plot 7 – Pairplot of a few numerical columns
sns.pairplot(titanic[['age', 'fare', 'pclass', 'survived']], hue='survived')
plt.show()
