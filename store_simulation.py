import threading
import time
import random

# Global configuration
# 1 simulated minute = 0.5 real seconds
TIME_SCALE = 0.5

class DressingRooms:
    def __init__(self, num_rooms=3):
        self.semaphore = threading.Semaphore(num_rooms)

    def requestRoom(self):
        self.semaphore.acquire()

    def releaseRoom(self):
        self.semaphore.release()

class Customer(threading.Thread):
    def __init__(self, customer_id, dressing_room_manager, NumberOfItems):
        super().__init__()
        self.customer_id = customer_id
        self.manager = dressing_room_manager
        self.wait_time = 0.0
        self.usage_time = 0.0

        # Determine number of clothing items
        if NumberOfItems == 0:
            self.items = random.randint(1, 6)
        else:
            self.items = NumberOfItems

    def run(self):
        # Time when customer requests a room
        request_start_time = time.time()

        # Wait for a dressing room
        self.manager.requestRoom()

        # Enter dressing room
        entry_time = time.time()
        self.wait_time = entry_time - request_start_time

        # Try on clothing items
        total_minutes = 0
        for _ in range(self.items):
            total_minutes += random.randint(1, 3)

        time.sleep(total_minutes * TIME_SCALE)

        # Exit dressing room
        exit_time = time.time()
        self.usage_time = exit_time - entry_time
        self.manager.releaseRoom()

class Scenario:
    def __init__(self, rooms, customers, items):
        self.num_rooms = rooms
        self.num_customers = customers
        self.items_request = items
        self.customer_threads = []

    def scenario(self):
        print(f"\n--- Starting Simulation ---")
        print(f"Configuration: {self.num_customers} Customers, "
              f"{self.num_rooms} Rooms, "
              f"Items Setting: {self.items_request}")

        # Create one DressingRooms instance
        room_manager = DressingRooms(self.num_rooms)

        # Create customers
        for i in range(self.num_customers):
            customer = Customer(i, room_manager, self.items_request)
            self.customer_threads.append(customer)

        # Start timing
        start_time = time.time()

        # Start customers
        for customer in self.customer_threads:
            customer.start()

        # Wait for all customers to finish
        for customer in self.customer_threads:
            customer.join()

        # End timing
        end_time = time.time()
        total_elapsed = end_time - start_time

        self.display_stats(total_elapsed)

    def display_stats(self, total_elapsed):
        total_items = 0
        total_wait = 0.0
        total_usage = 0.0

        for customer in self.customer_threads:
            total_items += customer.items
            total_wait += customer.wait_time
            total_usage += customer.usage_time

        if self.num_customers > 0:
            avg_items = total_items / self.num_customers
            avg_wait = total_wait / self.num_customers
            avg_usage = total_usage / self.num_customers
        else:
            avg_items = avg_wait = avg_usage = 0

        print("\nResults:")
        print(f"Number of Customers: {self.num_customers}")
        print(f"Total Elapsed Time: {total_elapsed:.2f} seconds")
        print(f"Average Items per Customer: {avg_items:.2f}")
        print(f"Average Usage Time (In Room): {avg_usage:.2f} seconds")
        print(f"Average Wait Time (Queueing): {avg_wait:.2f} seconds")
        print("-" * 50)

if __name__ == "__main__":
    try:
        print("\nConfigure Simulation Parameters:")
        rooms_input = int(input("Enter number of rooms available: "))
        cust_input = int(input("Enter number of customers: "))
        items_input = int(input("Enter number of clothing items (0 for random): "))

        # Run scenario
        sim = Scenario(rooms_input, cust_input, items_input)
        sim.scenario()

        print("\nSimulation Complete.")

    except ValueError:
        print("Invalid input. Please enter integers only.")