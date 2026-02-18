def lru_cache(capacity):
    cache = {}  # Map key to node
    head = {'key': None, 'value': None, 'prev': None, 'next': None}  # Dummy head
    tail = {'key': None, 'value': None, 'prev': None, 'next': None}  # Dummy tail
    head['next'] = tail
    tail['prev'] = head
    count = 0

    def _add_node(node):
        node['next'] = head['next']
        node['prev'] = head
        head['next']['prev'] = node
        head['next'] = node

    def _remove_node(node):
        prev = node['prev']
        next_node = node['next']
        prev['next'] = next_node
        next_node['prev'] = prev

    def _move_to_front(node):
        _remove_node(node)
        _add_node(node)

    def _pop_tail():
        res = tail['prev']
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
            node['value'] = value
            _move_to_front(node)
        else:
            new_node = {'key': key, 'value': value, 'prev': None, 'next': None}
            cache[key] = new_node
            _add_node(new_node)
            count += 1

            if count > capacity:
                tail_node = _pop_tail()
                del cache[tail_node['key']]
                count -= 1

        return None  # No return value needed

    return [["get", get], ["put", put]]