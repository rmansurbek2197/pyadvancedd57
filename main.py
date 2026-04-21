class EdgeCache:
    def __init__(self):
        self.cache = {}

    def get(self, key):
        if key in self.cache:
            return self.cache[key]
        else:
            return None

    def set(self, key, value):
        self.cache[key] = value

    def delete(self, key):
        if key in self.cache:
            del self.cache[key]

class CDN:
    def __init__(self):
        self.edges = {}

    def add_edge(self, edge_id, edge_cache):
        self.edges[edge_id] = edge_cache

    def get_from_edge(self, edge_id, key):
        if edge_id in self.edges:
            return self.edges[edge_id].get(key)
        else:
            return None

    def set_to_edge(self, edge_id, key, value):
        if edge_id in self.edges:
            self.edges[edge_id].set(key, value)

    def delete_from_edge(self, edge_id, key):
        if edge_id in self.edges:
            self.edges[edge_id].delete(key)

class Request:
    def __init__(self, key, value):
        self.key = key
        self.value = value

class Simulator:
    def __init__(self):
        self.cdn = CDN()
        self.requests = []

    def add_request(self, request):
        self.requests.append(request)

    def run(self):
        for request in self.requests:
            edge_id = hash(request.key) % 5
            if request.value is not None:
                self.cdn.set_to_edge(edge_id, request.key, request.value)
            else:
                value = self.cdn.get_from_edge(edge_id, request.key)
                if value is None:
                    print(f"Key {request.key} not found in edge cache")
                else:
                    print(f"Key {request.key} found in edge cache with value {value}")

simulator = Simulator()
simulator.cdn.add_edge(0, EdgeCache())
simulator.cdn.add_edge(1, EdgeCache())
simulator.cdn.add_edge(2, EdgeCache())
simulator.cdn.add_edge(3, EdgeCache())
simulator.cdn.add_edge(4, EdgeCache())

request1 = Request("key1", "value1")
request2 = Request("key2", None)
request3 = Request("key1", None)
request4 = Request("key3", "value3")
request5 = Request("key2", None)

simulator.add_request(request1)
simulator.add_request(request2)
simulator.add_request(request3)
simulator.add_request(request4)
simulator.add_request(request5)

simulator.run()