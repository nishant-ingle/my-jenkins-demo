import fire

def hello(name="World"):
    return f"Hellloow {name}!"

if __name__ == "__main__":
    fire.Fire(hello)
