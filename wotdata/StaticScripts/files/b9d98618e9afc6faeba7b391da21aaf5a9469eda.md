# Static script analysis

- Source: scripts/client/helpers/algorithms.py
- Source type: loose
- Package: 
- SHA-1: f749155e2b3b45f2252fe9881fd38de23daffbcd
- Status: **SOURCE_PARSED**
- Module: algorithms

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- T — assignment (line 7)
- shortestPath — function (line 9)
  - Arguments: graph; start; end
- shortestPath.pq — assignment (line 10)
- shortestPath.distances — assignment (line 12)
- shortestPath.previous — assignment (line 14)
- shortestPath.path — assignment (line 26)
- shortestPath.end — assignment (line 32)

## Imports and inheritance

- algorithms -> __future__ (IMPORTS, line 2)
- algorithms -> heapq (IMPORTS, line 3)
- algorithms -> typing (IMPORTS, line 4)
- algorithms -> typing (IMPORTS, line 6)

## Function and method calls

- algorithms -> typing.TypeVar (line 7)
- shortestPath -> heapq.heappush (line 11)
- shortestPath -> float (line 12)
- shortestPath -> heapq.heappop (line 16)
- shortestPath -> heapq.heappush (line 23)
- shortestPath -> path.append (line 31)

## Attribute access

- typing.TYPE_CHECKING [LOAD] (line 5)
- typing.TypeVar [LOAD] (line 7)
- heapq.heappush [LOAD] (line 11)
- heapq.heappop [LOAD] (line 16)
- heapq.heappush [LOAD] (line 23)
- path.append [LOAD] (line 31)

## Control flow and exception handling

- IF in algorithms (line 5)
- WHILE in shortestPath (line 15)
- IF in shortestPath (line 17)
- FOR in shortestPath (line 19)
- AUGMENTED_ASSIGNMENT in shortestPath (line 20)
- IF in shortestPath (line 21)
- IF in shortestPath (line 27)
- RETURN in shortestPath (line 28)
- WHILE in shortestPath (line 30)
- RETURN in shortestPath (line 34)

## Name references

- typing in algorithms (line 5)
- typing in algorithms (line 7)
- heapq in shortestPath (line 11)
- pq in shortestPath (line 11)
- start in shortestPath (line 11)
- node in shortestPath (line 12)
- float in shortestPath (line 12)
- graph in shortestPath (line 12)
- distances in shortestPath (line 13)
- start in shortestPath (line 13)
- node in shortestPath (line 14)
- None in shortestPath (line 14)
- graph in shortestPath (line 14)
- pq in shortestPath (line 15)
- heapq in shortestPath (line 16)
- pq in shortestPath (line 16)
- currentDistance in shortestPath (line 17)
- distances in shortestPath (line 17)
- currentNode in shortestPath (line 17)
- graph in shortestPath (line 19)
- currentNode in shortestPath (line 19)
- currentDistance in shortestPath (line 20)
- distance in shortestPath (line 21)
- distances in shortestPath (line 21)
- node in shortestPath (line 21)
- distances in shortestPath (line 22)
- node in shortestPath (line 22)
- distance in shortestPath (line 22)
- heapq in shortestPath (line 23)
- pq in shortestPath (line 23)
- distance in shortestPath (line 23)
- node in shortestPath (line 23)
- previous in shortestPath (line 24)
- node in shortestPath (line 24)
- currentNode in shortestPath (line 24)
- previous in shortestPath (line 27)
- start in shortestPath (line 27)
- None in shortestPath (line 27)
- start in shortestPath (line 27)
- end in shortestPath (line 27)
- path in shortestPath (line 28)
- end in shortestPath (line 30)
- None in shortestPath (line 30)
- path in shortestPath (line 31)
- end in shortestPath (line 31)
- previous in shortestPath (line 32)
- end in shortestPath (line 32)
- path in shortestPath (line 34)
