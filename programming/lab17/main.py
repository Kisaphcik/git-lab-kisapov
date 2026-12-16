def to_base(n, base=2):
    if n == 0:
        return "0"
    digits = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    result = ""
    while n > 0:
        result = digits[n % base] + result
        n //= base
    return result


def filter_users(users, **kwargs):
    res = []
    for user in users:
        match = True
        for key, value in kwargs.items():
            if user.get(key) != value:
                match = False
                break
        if match:
            res.append(user)
    return res


def flat(lst):
    return [item for sublist in lst for item in sublist]
