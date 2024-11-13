import networkx as nx
import matplotlib.pyplot as plt
from collections import deque
import random
import heapq
import time
import numpy as np

#BFS function
def BFS(G, root, target):
    
    if not G.has_node(root):
        raise AttributeError("The source '%s' is not in the graph" % root)
    if not G.has_node(target):
        raise AttributeError("The target '%s' is not in the graph" % target) 
    
    queue = deque([root])
    visited = set([root])
    parent = {root: None}
    finish_node = target
    hoops=1
    while queue:
        current_node = queue.popleft()

        for neighbor in G.neighbors(current_node):
            if neighbor not in visited:
                visited.add(neighbor)
                parent[neighbor] = current_node
                queue.append(neighbor)
                hoops=hoops+1

                if neighbor == target:
                    break  
    return parent,hoops
#Dijkstra function
def Dijkstra(graph, source):
   
    
    dist = {node: float('inf') for node in graph.nodes}
    dist[source] = 0
    prev = {node: None for node in graph.nodes}
    

   
    queue = deque([(0, source)])

    while queue:
        _, u = queue.popleft()

        for v in graph.neighbors(u):
            alt = dist[u] + graph[u][v]['weight'] 
            if alt < dist[v]:
                dist[v] = alt
                prev[v] = u
                queue.append((alt, v))

    return dist,prev

def Alpha_Star(G, start, goal, heuristic):
    pos = nx.spring_layout(G, seed=7)
    openSet = [(0, start)]
    came_from = {}
    g_score = {node: float('inf') for node in G.nodes}
    g_score[start] = 0
    f_score = {node: float('inf') for node in G.nodes}
    f_score[start] = heuristic(pos[start], pos[goal])
    hoops = 0  
    total_distance = 0

    while openSet:
        current = heapq.heappop(openSet)[1]
        hoops += 1  

        if current == goal:
            return total_distance, hoops  
        
        for neighbor in G.neighbors(current):
            tentative_gScore = g_score[current] + G[current][neighbor]['weight']
            if tentative_gScore < g_score.get(neighbor, float('inf')):
                came_from[neighbor] = current
                g_score[neighbor] = tentative_gScore
                total_distance += G[current][neighbor]['weight']  
                f_score[neighbor] = tentative_gScore + heuristic(pos[neighbor], pos[goal])
                heapq.heappush(openSet, (f_score[neighbor], neighbor))
    
    return total_distance, hoops  

def reconstruct_path(cameFrom, current):
    total_path = [current]
    while current in cameFrom:
        current = cameFrom[current]
        total_path.insert(0, current)
    return total_path


def euclidian_Dist(a,b):
     return (((a[0] - b[0]))**2 + ((a[1]-b[1]))**2)**(1/2)+10

#main program
s=0
net_nodes=50
G=nx.complete_graph(net_nodes)
rc=5

all_edges=[(i,j)for i in range(50) for j in range(50)if i!=j]
G.add_edges_from(all_edges)

for (i, j) in G.edges():
    G.edges[i, j]['weight'] = random.randint(1, 10) 



plt.figure(figsize=(8, 8))
pos = nx.spring_layout(G,seed=0)  
nx.draw(G, pos, node_size=100 * rc, with_labels=True, font_size=8)
plt.show()


start_time = time.time()
bfs_distance, bfs_hoops = BFS(G, s, 49)  
bfs_time = time.time() - start_time


start_time = time.time()
dijkstra_distance, dijkstra_hoops = Dijkstra(G, s)  
dijkstra_time = time.time() - start_time


start_time = time.time()
a_star_distance,a_star_hoops = Alpha_Star(G, s, 49, euclidian_Dist)  
a_star_time = time.time() - start_time


print(f"BFS Distance: {bfs_distance}, Time: {bfs_time:.6f}s, Hoops: {bfs_hoops}")
print(f"Dijkstra Distance: {dijkstra_distance}, Time: {dijkstra_time:.6f}s, Hoops: {dijkstra_hoops}")
print(f"A* Distance: {a_star_distance}, Time: {a_star_time:.6f}s, Hoops: {a_star_hoops}")


bfs_path, bfs_hoops = BFS(G, s, 49)
bfs_distance = len(bfs_path) if bfs_path else float('inf')  

dijkstra_distances, _ = Dijkstra(G, s)
dijkstra_distance = dijkstra_distances[49]  
dijkstra_hoops = len(dijkstra_distances)  

a_star_distance, a_star_hoops = Alpha_Star(G, s, 49, euclidian_Dist)


algorithms = ['BFS', 'Dijkstra', 'A*']
distances = [bfs_distance, dijkstra_distance, a_star_distance]
hoops = [bfs_hoops, dijkstra_hoops, a_star_hoops]


x = np.arange(len(algorithms))
width = 0.35

fig, ax = plt.subplots(figsize=(14, 7))
bars1 = ax.bar(x - width/2, distances, width, label='Total Distance')
bars2 = ax.bar(x + width/2, hoops, width, label='Hoops')


ax.set_xlabel('Algorithm')
ax.set_ylabel('Value')
ax.set_title('Total Distance and Hoops for BFS, Dijkstra, and A*')
ax.set_xticks(x)
ax.set_xticklabels(algorithms)
ax.legend()

plt.tight_layout()
plt.show()
