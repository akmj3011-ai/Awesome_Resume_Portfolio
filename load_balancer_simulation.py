import threading
import time
import random

class Server:
    def __init__(self, name, capacity):
        self.name = name
        self.capacity = capacity
        self.load = 0
        self.lock = threading.Lock()

    def process_request(self, processing_time):
        with self.lock:
            self.load += 1

        if self.load / self.capacity > 0.8:
            print(f"ALERT: {self.name} is approaching 100% CPU load!")

        time.sleep(processing_time)

        with self.lock:
            self.load -= 1

    def get_load(self):
        with self.lock:
            return self.load

class LoadBalancer:
    def __init__(self, servers):
        self.servers = servers

    def select_server(self):
        min_load = float('inf')
        selected_server = None
        for server in self.servers:
            load = server.get_load()
            if load < min_load:
                min_load = load
                selected_server = server
        return selected_server

    def route_request(self, processing_time):
        server = self.select_server()
        if server:
            print(f"Routing request to {server.name}")
            server.process_request(processing_time)
        else:
            print("No servers available to handle the request.")

def simulate_request(load_balancer, request_id):
    processing_time = random.uniform(0.1, 2.0)
    print(f"Request {request_id} with processing time {processing_time:.2f}s")
    load_balancer.route_request(processing_time)

if __name__ == "__main__":
    servers = [
        Server("Server-1", 10),
        Server("Server-2", 10),
        Server("Server-3", 10)
    ]

    load_balancer = LoadBalancer(servers)

    threads = []
    for i in range(50):
        thread = threading.Thread(target=simulate_request, args=(load_balancer, i + 1))
        threads.append(thread)
        thread.start()

    for thread in threads:
        thread.join()

    print("Simulation complete.")
