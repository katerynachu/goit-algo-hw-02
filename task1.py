import queue
import time


requests_queue = queue.Queue()
request_counter = 0


def generate_request():
    global request_counter
    request_counter += 1
    id = f"REQ-{request_counter:02d}"
    requests_queue.put(id)
    print(f"Request {id} created ")


def process_request():
    if not requests_queue.empty():
        processed_id = requests_queue.get()
        print(f"Request {processed_id} completed ")
    else:
        print("Request queue is empty")


while True:
    generate_request()
    time.sleep(2)  # delay imitation
    process_request()
    time.sleep(3)
