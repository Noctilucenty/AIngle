_memo = {}
def singleton(key, factory):
    if key not in _memo:
        _memo[key] = factory()
    return _memo[key]
