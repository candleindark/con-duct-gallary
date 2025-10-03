#!/usr/bin/env python3
"""Simple task for custom output format demo."""

import time

def main():
    print("Running task...")
    
    # Allocate some memory
    data = [i for i in range(1000000)]
    
    # Do some work
    result = sum(data) / len(data)
    
    time.sleep(1)
    
    print(f"Task complete. Result: {result}")

if __name__ == "__main__":
    main()
