import fire

def hello(name="World"):
    return f"Helloow {name}!"

if __name__ == "__main__":
    fire.Fire(hello)
