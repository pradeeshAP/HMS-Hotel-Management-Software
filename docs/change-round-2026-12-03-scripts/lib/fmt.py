def inr(n, sym='₹', dec=False):
    """Indian digit grouping: 1234567 -> ₹12,34,567"""
    neg = n < 0
    n = abs(int(round(n)))
    s = str(n)
    if len(s) > 3:
        head, tail = s[:-3], s[-3:]
        parts = []
        while len(head) > 2:
            parts.insert(0, head[-2:])
            head = head[:-2]
        if head:
            parts.insert(0, head)
        s = ','.join(parts) + ',' + tail
    return ('−' if neg else '') + sym + s + ('.00' if dec else '')
