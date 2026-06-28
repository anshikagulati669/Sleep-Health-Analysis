#1. Introduction
#About the Project

#Sleep is one of the most important factors affecting human health and well-being.
#Lifestyle factors such as physical activity, stress levels, BMI, and daily habits can significantly influence sleep quality and contribute to sleep disorders.
#This project analyzes the relationship between lifestyle factors and sleep health using a real-world dataset.

#2. Objectives
#To analyze the relationship between lifestyle and sleep quality.
#To study the effect of stress on sleep quality.
#To investigate the impact of physical activity on sleep quality.
#To analyze sleep disorders and their relationship with lifestyle factors.
#To identify major factors affecting sleep health.

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_style("whitegrid")

df = pd.read_csv("abc.csv")
df.head(10)

df.shape
df.info()
df.isnull().sum()

df["Sleep Disorder"] = df["Sleep Disorder"].fillna("None")
df.isnull().sum()


df.duplicated().sum()


#Graph 1: Distribution of Quality of Sleepimport matplotlib.pyplot as plt
import seaborn as sns
plt.figure(figsize=(8,5))
sns.histplot(
    df['Quality of Sleep'],
    kde=True
)
plt.title("Distribution of Quality of Sleep")
plt.xlabel("Quality of Sleep")
plt.ylabel("Frequency")
plt.show()

#Graph 2: Stress Level vs Quality of Sleep
plt.figure(figsize=(8,5))

sns.regplot(
    x='Stress Level',
    y='Quality of Sleep',
    data=df,
    scatter_kws={'alpha':0.7}
)

plt.title("Stress Level vs Quality of Sleep")
plt.xlabel("Stress Level")
plt.ylabel("Quality of Sleep")

plt.show()

#Graph 3: Physical Activity Level vs Quality of Sleep
plt.figure(figsize=(8,5))

sns.regplot(
    x='Physical Activity Level',
    y='Quality of Sleep',
    data=df,
    scatter_kws={'alpha':0.7}
)

plt.title("Physical Activity Level vs Quality of Sleep")
plt.xlabel("Physical Activity Level")
plt.ylabel("Quality of Sleep")

plt.show()

#Graph 4: Distribution of Sleep Disorders
plt.figure(figsize=(8,5))

sns.countplot(
    x='Sleep Disorder',
    data=df
)

plt.title("Distribution of Sleep Disorders")
plt.xlabel("Sleep Disorder")
plt.ylabel("Count")

plt.show()

#Graph 5: Stress Level by Sleep Disorder
plt.figure(figsize=(8,5))

sns.boxplot(
    x='Sleep Disorder',
    y='Stress Level',
    data=df
)

plt.title("Stress Level by Sleep Disorder")
plt.xlabel("Sleep Disorder")
plt.ylabel("Stress Level")

plt.show()

#Graph 6: Physical Activity Level by Sleep Disorder
plt.figure(figsize=(8,5))

sns.boxplot(
    x='Sleep Disorder',
    y='Physical Activity Level',
    data=df
)

plt.title("Physical Activity Level by Sleep Disorder")
plt.xlabel("Sleep Disorder")
plt.ylabel("Physical Activity Level")

plt.show()

#Graph 7: Sleep Duration vs Quality of Sleep
import matplotlib.pyplot as plt
import seaborn as sns

num_cols = [
    'Age',
    'Sleep Duration',
    'Quality of Sleep',
    'Physical Activity Level',
    'Stress Level',
    'Heart Rate',
    'Daily Steps'
]

plt.figure(figsize=(10,6))

sns.heatmap(
    df[num_cols].corr(),
    annot=True,
    cmap='coolwarm'
)

plt.title("Correlation Heatmap")
plt.show()

#Graph 8: BMI Category vs Quality of Sleep
plt.figure(figsize=(8,5))

sns.regplot(
    x='Sleep Duration',
    y='Quality of Sleep',
    data=df
)

plt.title("Sleep Duration vs Quality of Sleep")
plt.show()

#Graph 9: Correlation Heatmap
plt.figure(figsize=(8,5))

sns.boxplot(
    x='BMI Category',
    y='Quality of Sleep',
    data=df
)

plt.title("BMI Category vs Quality of Sleep")
plt.xticks(rotation=45)
plt.show()

#Stress Level by Occupation 
plt.figure(figsize=(12,5))

sns.barplot(
    x='Occupation',
    y='Stress Level',
    data=df,
    estimator=np.mean
)

plt.xticks(rotation=45)
plt.title("Average Stress Level by Occupation")
plt.show()

#2. Sleep Quality by Occupation
plt.figure(figsize=(12,5))

sns.barplot(
    x='Occupation',
    y='Quality of Sleep',
    data=df,
    estimator=np.mean
)

plt.xticks(rotation=45)
plt.title("Average Sleep Quality by Occupation")
plt.show()

#3. Stress Level by Gender
plt.figure(figsize=(6,5))

sns.boxplot(
    x='Gender',
    y='Stress Level',
    data=df
)

plt.title("Stress Level by Gender")
plt.show()

#4. Sleep Quality by Gender
plt.figure(figsize=(6,5))

sns.boxplot(
    x='Gender',
    y='Quality of Sleep',
    data=df
)

plt.title("Quality of Sleep by Gender")
plt.show()

#Sleep Quality by Age Group
plt.figure(figsize=(8,5))

sns.boxplot(
    x='Age Group',
    y='Quality of Sleep',
    data=df
)

plt.title("Sleep Quality by Age Group")
plt.show()

#Stress Level by Age Group
plt.figure(figsize=(8,5))

sns.boxplot(
    x='Age Group',
    y='Stress Level',
    data=df
)

plt.title("Stress Level by Age Group")
plt.show()

#Daily Steps vs Quality of Sleep
plt.figure(figsize=(8,5))

sns.regplot(
    x='Daily Steps',
    y='Quality of Sleep',
    data=df
)

plt.title("Daily Steps vs Quality of Sleep")
plt.show()

stress_corr = df[['Age',
                  'Sleep Duration',
                  'Physical Activity Level',
                  'Quality of Sleep',
                  'Heart Rate',
                  'Daily Steps',
                  'Stress Level']].corr()['Stress Level']

stress_corr = stress_corr.drop('Stress Level')

print(stress_corr.sort_values())
plt.figure(figsize=(8,5))

stress_corr.sort_values().plot(
    kind='barh'
)

plt.title("Factors Associated with Stress Level")
plt.xlabel("Correlation with Stress Level")
plt.ylabel("Factors")

plt.show()

