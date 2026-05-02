class graph:
    def __init__(self,num):
        self.num = num
        self.adj = []
        for i in range(num):
            self.adj.append([])

    def add_edges(self,vertex1,vertex2):
        self.adj[vertex1].append(vertex2)
        self.adj[vertex2].append(vertex1)

    def bfs(self,vertex1):
        visited = []
        queue = []
        queue.append(vertex1)
        visited.append(vertex1)
        while len(queue) > 0:
          gone = queue.pop(0)
          for i in self.adj[gone]:
              if i not in visited:
                  queue.append(i)
                  visited.append(i)
        print(visited)

    def neighbours(self,number):
        if number < len(self.adj):
            print(f"{len(self.adj[number])}: {self.adj[number]}!")
            
        else:
            print("Invalid vertex!!")
        

    def dfs_util(self,vertex1,visited):
        visited.append(vertex1)
        for vertex in self.adj[vertex1]:
            if vertex not in visited:
                self.dfs_util(vertex,visited)

    def dfs(self,vertex1):
        visited = []
        self.dfs_util(vertex1,visited)
        print(visited)


graphs = graph(4)
graphs.add_edges(0,1)
graphs.add_edges(0,2)
graphs.add_edges(1,3)  
graphs.add_edges(2,3)
print("This is the adjency list of the graph:")
print(graphs.adj)
print("This is the bfs order of the graph:")
graphs.bfs(0)
number = int(input("Type the number you will want to find the neighbour of: "))
graphs.neighbours(number)
print("This is the dfs order of the graph:")
graphs.dfs(0)


 