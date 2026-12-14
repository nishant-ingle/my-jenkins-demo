import fire

def hello(name="World"):
    return f"Hellow {name}!"

if __name__ == "__main__":
    fire.Fire(hello)
