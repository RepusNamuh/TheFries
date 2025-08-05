from typing import List, Tuple
from time import sleep
import regex as re
import threading, time
import asyncio

class Fries:
    """A class to manage the fries serving, ordering, preparing and cooking processes
    as I usually perform at a McDonald's store."""

    def __init__(self):
        # Some global constants denoting sizes, max count per size, and cooking time
        self.LARGE = "L"
        self.MEDIUM = "M"
        self.SMALL = "S"
        self.SKIPPING_PREPING = "N/A"
        self.MAX_COUNT_PER_SIZE = 3
        self.FRIES_COOK_PER_BATCH = 12
        self.LOWEST_FRIES_RESERVE = 6
        self.COOKING_TIME = 5 # in seconds
        self.PREP_TIME = 0.5 # in seconds

        # this number denote total number of fries (size insensitive)
        # that have been cooked
        self.total_fries = 0
        self.friesPerSize = {
            self.LARGE: 3,
            self.MEDIUM: 2,
            self.SMALL: 1
        }

        # A dictionary to keep track of the number of fries per size 
        # currently available
        self.countPerSize = {
            self.LARGE: 0,
            self.MEDIUM: 0,
            self.SMALL: 0
        }

        # The queue operates on a least count, first prep basis.
        # and larger fries is prioritized.
        # So, if countPerSize["size"] < MaX_COUNT_PER_SIZE,
        # then the size will be added to the queue.
        self.prepingQueue = []

    def queueUpdate(self, orders:List[Tuple[int, str]]):
            """A function that updates preping queue for fries after 
            fries of any sizes are served."""

            # Sort the queue first base on count of fries for each size
            prepOrder = sorted(self.countPerSize.items(),
                            key=lambda x: (x[1], x[0]))
            
            # Get a list of only sizes.
            prepOrder = [size for size, count in prepOrder 
                            if count < self.MAX_COUNT_PER_SIZE]
            
            # Sort by index of the list "orders" to prioritize serving over
            # preparing.
            if orders:
                num, size = orders[0]
                for i in range(min(num, self.MAX_COUNT_PER_SIZE)):
                    # insert the size priotized by index of orders
                    prepOrder.insert(i, size)

                    # Remove last element to maintain the size of the queue
                    # with respect to MAX_COUNT_PER_SIZE
                    prepOrder.pop()

            
            self.prepingQueue = prepOrder
    
    def friesPrep(self):
            """A function to prepare fries: In this instance, 
            it will create new fries of require size base on a
            queue."""

            for size in self.prepingQueue:
                if self.countPerSize[size] < self.MAX_COUNT_PER_SIZE:
                    if self.total_fries > self.friesPerSize[size]:

                        self.total_fries -= self.friesPerSize[size]
                        self.countPerSize[size] += 1
                        sleep(self.PREP_TIME)
                    else:
                        print(f"Insufficient fries to prepare {size} fries")

    def friesCook(self):
        """It simply cooks the fries for a certain amount of time.
        and add the cook fries to the tally of total fries."""
        
        if self.total_fries < self.LOWEST_FRIES_RESERVE:
            sleep(self.COOKING_TIME)
            
            self.total_fries += self.FRIES_COOK_PER_BATCH

    def friesServe(self, orders: List[Tuple[int, str]]):
        """A function that will serve the fries based on the size and number
        of fries of that size requested.
        num = [n1, n2, n3]
        size = [L, M, S]
        num and size length must be equal and the corresponding index is
        treated as a pair. 
        For example, n1 is number of fries of size L"""

        not_completed_orders = []
        for require_num, require_size in orders:
            if self.countPerSize[require_size] >= require_num:
                self.countPerSize[require_size] -= require_num

            elif self.countPerSize[require_size] < require_num:
                require_num -= self.countPerSize[require_size]
                not_completed_orders.append((require_num, require_size))

                self.countPerSize[require_size] = 0
        
        if not_completed_orders:
            print(f"Waiting for the following orders to be cook and prepaped: {not_completed_orders}")
        return not_completed_orders
    
    def getOrders(self):
        """A function to get orders from the user"""
        orders = input("Enter the number of fries you want as num/size pairs such as 2/L, 3/M, 1/S: ")

        new_orders = input("Is this the final order? [Y/n]:")
        if new_orders.lower() == "y":
            new_orders = False
        else:
            new_orders = True

        output = []
        if len(orders) > 0:
            orders = re.split(r',\s*', orders)
            for order in orders:
                require_number, size = order.split("/")
                output.append((int(require_number), size.upper()))

        return output, new_orders      