#!/usr/bin/env python
# coding: utf-8

# In[1]:


import networkx as nx
import matplotlib.pyplot as plt


# In[2]:


path = "C:/Users/manas/Downloads/large.tsv"


# In[3]:


G_ = nx.read_edgelist(path,delimiter='\t',create_using=nx.DiGraph())


# In[5]:


print('Number of nodes in large.tsv ',G_.number_of_nodes())


# In[4]:


print('Number of edges in large.tsv ',G_.number_of_edges())


# ## 2.3

# In[6]:


xax = []
yax = []
for i,j in G_.in_degree():
    xax.append(i)
    yax.append(j)
fig = plt.figure()
plt.xticks([0,10000,20000,30000,40000,50000])
plt.plot(xax,yax,color = 'cyan',alpha = 0.5)
plt.title('IN DEGREE DISTRIBUTION LARGE.TSV')
plt.show()


# In[7]:


xax = []
yax = []
for i,j in G_.out_degree():
    xax.append(i)
    yax.append(j)
fig = plt.figure()
plt.xticks([0,10000,20000,30000,40000,50000])
plt.plot(xax,yax,color = 'r',alpha = 0.5)
plt.title('OUT DEGREE DISTRIBUTION LARGE.TSV')
plt.show()


# ## 2.4

# In[8]:


print('Number of strongly connected components in large.tsv ',nx.number_strongly_connected_components(G_))


# In[9]:


print('Number of weakly connected components in large.tsv ',nx.number_weakly_connected_components(G_))


# In[10]:


largest_strong_comp = max(nx.strongly_connected_components(G_),key=len)
largest_strong_comp_subgraph = G_.subgraph(largest_strong_comp)


# In[11]:


print('Number of nodes in the largest strongly connected components for large.tsv ',largest_strong_comp_subgraph.number_of_nodes())


# In[12]:


print('Number of edges in the largest strongly connected components for large.tsv ',largest_strong_comp_subgraph.number_of_edges())


# In[13]:


largest_weak_comp = max(nx.weakly_connected_components(G_),key=len)
largest_weak_comp_subgraph = G_.subgraph(largest_weak_comp)


# In[14]:


print('Number of nodes in the largest weakly connected components for large.tsv ',largest_weak_comp_subgraph.number_of_nodes())


# In[15]:


print('Number of edges in the largest weakly connected components for large.tsv ',largest_weak_comp_subgraph.number_of_edges())


# ## 2.5

# In[16]:


print('Average Clustering coefficient for large.tsv ', nx.average_clustering(G_))


# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:




