def add(a, b):
    return a + b

def sub(a, b):
    return a - b

def mul(a, b):
    return a * b

def div(a, b):
    if b == 0:
        raise ValueError("division by zero")
    return a / b


def main():
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("op", choices=["add", "sub", "mul", "div", "expr"])
    parser.add_argument("a")
    parser.add_argument("b", nargs="?")
    args = parser.parse_args()

    if args.op == "expr":
        print(eval(args.a))
    else:
        a = float(args.a)
        b = float(args.b)
        print({"add": add, "sub": sub, "mul": mul, "div": div}[args.op](a, b))


if __name__ == "__main__":
    main()
