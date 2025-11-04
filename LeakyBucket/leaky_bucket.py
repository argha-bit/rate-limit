from collections import deque
from threading import Lock,Thread
from datetime import datetime
import random
import time

#declaring capacity as 20 for the bucket
CAPACITY = 20
request_queue = deque()

#adds request to the bucket for processing based on bucket size
def add_request():
    if len(request_queue)>=CAPACITY:
        print("Request Rejected, Capacity Reached")
        return False
    with Lock():
        request_queue.append(datetime.now())
        return True
def process_request():
    if len(request_queue)<=0:
        return None
    with Lock():
        return request_queue.popleft()

def generateRequest():
    while True:
    # Randomly choose burst size from the array
        burst_count = random.choice([10,50,20,30])
        print(f'{datetime.now()}/ Sending burst of {burst_count} requests')
        
        for i in range(burst_count):
            add_request()
        # Waiting before next burst
        time.sleep(5)

def consume():
    while True:
        req = process_request()
        if req:
            print(f'{datetime.now()} Request processed , which was received at {req}')

ratelimit_thread = Thread(target = consume)
ratelimit_thread.start()

sendrequest_thread = Thread(target = generateRequest)
sendrequest_thread.start()
