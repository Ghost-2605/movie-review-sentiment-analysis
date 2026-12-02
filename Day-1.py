#!/usr/bin/env python
# coding: utf-8

# In[2]:


import pandas as pd
import numpy as np 
import matplotlib.pyplot as plt
import seaborn as sns
import os

sns.set_style("whitegrid")


# In[3]:


df=pd.read_csv("C:\\Users\\Dell\\Downloads\\archive (1)\\IMDB Dataset.csv")
df.head(10)


# In[4]:


df.shape


# In[5]:


df.info()


# In[6]:


df.tail()


# In[41]:


print("Books missing values:")
print(books.isnull().sum())

print("\nUsers missing values:")
print(users.isnull().sum())

print("\nRatings missing values:")
print(ratings.isnull().sum())


# In[7]:


df.isnull().sum()


# In[8]:


df['sentiment'].value_counts()


# In[9]:


df['sentiment'].value_counts(normalize=True) * 100


# In[45]:


sns.countplot(data=df, x='sentiment')
plt.title('Sentiment Distribution')
plt.xlabel('Sentiment') 
plt.ylabel('Count') 
plt.show()


# In[11]:


df['review_length'] = df['review'].apply(len)

sns.histplot(data=df, x='review_length', bins=50)

plt.title('Review Length Distribution')
plt.xlabel('Review Length')
plt.ylabel('Frequency')
plt.show()


# In[12]:


df['review_length'] = df['review'].apply(len)

sns.boxplot(data=df, x='sentiment', y='review_length')

plt.title('Review Length by Sentiment')
plt.xlabel('Sentiment')
plt.ylabel('Review Length')
plt.show()


# In[10]:


print(df.columns)


# In[13]:


df.groupby('sentiment')['review_length'].describe()


# In[ ]:




