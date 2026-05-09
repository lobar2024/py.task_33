def call_counter(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.count += 1
        return func(*args, **kwargs)
    wrapper.count = 0
    return wrapper

@call_counter
def salom():
    return "Salom!"

salom(); salom(); salom()
print(salom.count)  # 3
