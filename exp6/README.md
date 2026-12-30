# Experiment 6 - Distance Vector and Link State Routing

Python 3 programs (no extra packages needed).

| File | Algorithm | Input |
| --- | --- | --- |
| `Bellman.py` | Distance Vector Routing (Bellman-Ford) | source node A to G |
| `dijkstra.py` | Link State Routing (Dijkstra) | source node A to G |

## How to run

```
python Bellman.py
Enter source node (A-G): A

python dijkstra.py
Enter source node (A-G): A
```

## Sample output (source node A)

Bellman-Ford (Distance Vector Routing):

```
Distance Vector Routing Table for Router A
-----------------------------------------------
Destination     Cost    Shortest Path
A               0       A
B               4       A -> B
C               5       A -> C
D               8       A -> C -> D
E               10      A -> C -> D -> E
F               11      A -> C -> D -> E -> F
G               13      A -> C -> D -> E -> F -> G
```

Dijkstra (Link State Routing):

```
Shortest paths from router A
----------------------------------------
Destination     Cost    Shortest Path
A               0       A
B               4       A -> B
C               12      A -> B -> C
D               19      A -> B -> C -> D
E               26      A -> B -> C -> F -> E
F               16      A -> B -> C -> F
G               18      A -> B -> C -> F -> G
```
