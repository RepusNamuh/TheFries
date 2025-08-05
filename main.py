from typing import List, Tuple
from time import sleep
import regex as re
import threading, time
from Fries import Fries

thefries = Fries()

def main():
    """Main function to run the fries serving system."""
    all_orders = []
    Serving = True
    while Serving or all_orders:
        if Serving:
            new_order = []
            new_order, Serving = thefries.getOrders()
            all_orders += new_order

        # Try to serve the orders 
        all_orders = thefries.friesServe(all_orders)
        
        # Bagging the fries
        thefries.queueUpdate(all_orders)
        thefries.friesPrep()

        # Cook the fries
        if not (Serving or all_orders):
            break
        thefries.friesCook()

if __name__ == "__main__":
    main()