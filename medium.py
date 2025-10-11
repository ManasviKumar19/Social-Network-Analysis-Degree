#!/usr/bin/env python
# coding: utf-8

# In[1]:


import networkx as nx
import matplotlib.pyplot as plt


# In[2]:


path = "C:/Users/manas/Downloads/medium.tsv"


# In[3]:


G_ = nx.read_edgelist(path,delimiter='\t',create_using=nx.DiGraph())


# In[5]:


print('Number of nodes in medium.tsv ',G_.number_of_nodes())


# In[4]:


print('Number of edges in medium.tsv ',G_.number_of_edges())


# ## 2.3

# In[6]:


xax = []
yax = []
for i,j in G_.in_degree():
    xax.append(i)
    yax.append(j)
fig = plt.figure()
plt.xticks([0,1000,2000,3000,4000,5000])
plt.plot(xax,yax,color = 'cyan',alpha = 0.5)
plt.title('IN DEGREE DISTRIBUTION MEDIUM.TSV')
plt.show()


# In[7]:


xax = []
yax = []
for i,j in G_.out_degree():
    xax.append(i)
    yax.append(j)
fig = plt.figure()
plt.xticks([0,1000,2000,3000,4000,5000])
plt.plot(xax,yax,color = 'r',alpha = 0.5)
plt.title('OUT DEGREE DISTRIBUTION MEDIUM.TSV')
plt.show()


# ## 2.4

# In[8]:


print('Number of strongly connected components in medium.tsv ',nx.number_strongly_connected_components(G_))


# In[9]:


print('Number of weakly connected components in medium.tsv ',nx.number_weakly_connected_components(G_))


# In[10]:


largest_strong_comp = max(nx.strongly_connected_components(G_),key=len)
largest_strong_comp_subgraph = G_.subgraph(largest_strong_comp)


# In[11]:


print('Number of nodes in the largest strongly connected components for medium.tsv ',largest_strong_comp_subgraph.number_of_nodes())


# In[12]:


print('Number of edges in the largest strongly connected components for medium.tsv ',largest_strong_comp_subgraph.number_of_edges())


# In[13]:


largest_weak_comp = max(nx.weakly_connected_components(G_),key=len)
largest_weak_comp_subgraph = G_.subgraph(largest_weak_comp)


# In[14]:


print('Number of nodes in the largest weakly connected components for medium.tsv ',largest_weak_comp_subgraph.number_of_nodes())


# In[15]:


print('Number of edges in the largest weakly connected components for medium.tsv ',largest_weak_comp_subgraph.number_of_edges())


# ## 2.5

# In[16]:


print('Average Clustering coefficient for medium.tsv ', nx.average_clustering(G_))


# ## 2.6

# In[17]:


total = dict(nx.all_pairs_shortest_path_length(largest_weak_comp_subgraph))


# In[18]:


distancelist = []
for main_node, connected_nodes in total.items():
    for target_node, distance in connected_nodes.items():
        if main_node != target_node:  # Exclude self-loops
            distancelist.append(distance)


# In[19]:


plt.hist(distancelist)
plt.xlabel('Shortest path length')
plt.ylabel('Frequency')
plt.title('Distance Distribution of the Largest weakly connected components')


# ## 2.7

# In[20]:


graph_file = open(path,'r+')

MedGraph = nx.read_edgelist(graph_file)

MedGraph_dir = MedGraph.to_directed()

largest_weak_comp_2 = max(nx.weakly_connected_components(MedGraph_dir),key=len)

largest_weak_comp_subgraph_2 = MedGraph_dir.subgraph(largest_weak_comp_2)

nx.average_shortest_path_length(largest_weak_comp_subgraph_2)


# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:




