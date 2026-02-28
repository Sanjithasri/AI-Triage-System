def assign_token(count):
    batch = (count // 5) + 1
    rank = (count % 5) + 1
    return batch * 100 + rank