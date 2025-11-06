import numpy as np
import networkx as nx
import matplotlib.pyplot as plt
import random
import itertools
EX = np.array([[0,54,28,33,61,55,43,39,37,59,46],
                    [0,0,70,22,42,60,17,14,34,46,32],
                    [0,0,0, 48,67,54,59,56,48,61,59],
                    [0,0,0,0,31,38,7,16,15,31,17],
                    [0,0,0,0,0,24,32,45,28,11,16],
                    [0,0,0,0,0,0,44,55,25,15,27],
                    [0,0,0,0,0,0,0,16,19,29,15],
                    [0,0,0,0,0,0,0,0,30,45,30],
                    [0,0,0,0,0,0,0,0,0,26,12],
                    [0,0,0,0,0,0,0,0,0,0,15],
                    [0,0,0,0,0,0,0,0,0,0,0]])
# G = nx.from_numpy_array(EX, True,  nx.Graph)
# subax1 = plt.subplot(111)
# pos=nx.spring_layout(G)
# nx.draw(G,pos, with_labels=True, font_weight='bold')
# labels = nx.get_edge_attributes(G,'weight')
# nx.draw_networkx_edge_labels(G,pos,edge_labels=labels)
'''
def randadjmatrix(n):

    A = np.random.randint(1, 101, size=(n, n))
 #   A = np.array([[1,2,1], [0,0,10], [9,7,6]])
    A = np.triu(A)
    np.fill_diagonal(A, 0)
    return A

A = randadjmatrix(5)

G = nx.from_numpy_array(A, True,  nx.Graph)
subax1 = plt.subplot(111)
pos=nx.spring_layout(G)
nx.draw(G,pos, with_labels=True, font_weight='bold')
labels = nx.get_edge_attributes(G,'weight')
nx.draw_networkx_edge_labels(G,pos,edge_labels=labels)
'''
def randomdistmatrix(n):
    A = np.zeros((n,n))
    pos = np.zeros((n,2))
    for i in range(0,n):
        pos[i] = random.uniform(-10,10),random.uniform(-10,10)
    for j in range(0,n):
        for k in range(0,n):
            A[j][k] = ((pos[j][0] - pos[k][0])**2 + (pos[j][1]- pos[k][1])**2)**0.5
    return A
A = randomdistmatrix(4)
G = nx.from_numpy_array(A, True,  nx.Graph)
subax1 = plt.subplot(111)
pos=nx.spring_layout(G)
nx.draw(G,pos, with_labels=True, font_weight='bold')
labels = nx.get_edge_attributes(G,'weight')
nx.draw_networkx_edge_labels(G,pos,edge_labels=labels)
     
        
