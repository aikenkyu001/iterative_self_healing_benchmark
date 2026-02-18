import json
import heapq

def len(list):
    return len(list)

def get_element(list, index):
    return list[index]

def append_to_list(list, item):
    list.append(item)
    return list

def make_priority_queue():
    return []

def pq_push(pq, item):
    heapq.heappush(pq, item)

def pq_pop(pq):
    return heapq.heappop(pq)

def pq_is_empty(pq):
    return not pq

class Node:
    def __init__(self, val=None, children=None):
        self.val = val
        self.children = children if children is not None else []

def get_children(node):
    return node.children

def get_value(node):
    return node.val

def fractional_knapsack(weights, values, capacity):
    n = len(weights)
    items = []
    for i in range(n):
        w = get_element(weights, i)
        v = get_element(values, i)
        if w > 0:
            items.append([v/w, w, v])
        else:
            continue
    sorted_items = sorted(items, key=lambda x: x[0], reverse=True)
    max_value = 0.0
    current_capacity = capacity
    for item in sorted_items:
        vpu, weight, value = item
        if weight <= current_capacity:
            max_value += value
            current_capacity -= weight
        else:
            fraction = current_capacity / weight
            max_value += value * fraction
            current_capacity = 0
            break
    return json.dumps(max_value)