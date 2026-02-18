import json

def lru_cache(capacity):
    cache = {}
    head = {'key': None, 'value': None, 'prev': None, 'next': None}
    tail = {'key': None, 'value': None, 'prev': None, 'next': None}
    put_in_hash_map(head, "next", tail)
    put_in_hash_map(tail, "prev", head)
    count = 0

    def _add_node(node):
        nonlocal cache
        nonlocal head
        nonlocal tail
        nonlocal count
        put_in_hash_map(node, "next", get_from_hash_map(head, "next"))
        put_in_hash_map(node, "prev", head)
        put_in_hash_map(get_from_hash_map(head, "next"), "prev", node)
        put_in_hash_map(head, "next", node)

    def _remove_node(node):
        nonlocal cache
        nonlocal head
        nonlocal tail
        prev = get_from_hash_map(node, "prev")
        next = get_from_hash_map(node, "next")
        put_in_hash_map(prev, "next", next)
        put_in_hash_map(next, "prev", prev)

    def _move_to_front(node):
        _remove_node(node)
        _add_node(node)

    def _pop_tail():
        nonlocal cache
        nonlocal head
        nonlocal tail
        res = get_from_hash_map(tail, "prev")
        _remove_node(res)
        return res

    def get(key):
        if key in cache:
            node = cache[key]
            _move_to_front(node)
            return node['value']
        return -1  # Not found

    def put(key, value):
        nonlocal count
        if key in cache:
            node = cache[key]
            put_in_hash_map(node, "value", value)
            _move_to_front(node)
        else:
            new_node = {'key': key, 'value': value, 'prev': None, 'next': None}
            cache[key] = new_node
            _add_node(new_node)
            count += 1
            if count > capacity:
                tail_node = _pop_tail()
                del cache[get_from_hash_map(tail_node, "key")]
                count -= 1

        return None  # No return value needed

    return [["get", get], ["put", put]]

def make_node(key, value, prev, next):
    return {'key': key, 'value': value, 'prev': prev, 'next': next}

def node_key(node):
    return node['key']

def node_value(node):
    return node['value']

def node_prev(node):
    return node['prev']

def node_next(node):
    return node['next']

def make_hash_map():
    return {}

def has_key(hash_map, key):
    return key in hash_map

def get_from_hash_map(hash_map, key, default=None):
    return hash_map.get(key, default)

def put_in_hash_map(hash_map, key, value):
    hash_map[key] = value

def remove_from_hash_map(hash_map, key):
    del hash_map[key]

def list(item):
    return [item]

def dict(**kwargs):
    return kwargs

def progn(expr1, expr2):
    expr1
    expr2

def setf(variable, value):
    variable = value

def json_dumps(data):
    import json
    return json.dumps(data)