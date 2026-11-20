import argparse

from .predict import load_model, suggest


def main():
    parser = argparse.ArgumentParser(description="Suggest the next word in a recipe step.")
    parser.add_argument("step", nargs="*", help="Partial recipe instruction")
    parser.add_argument("-k", type=int, default=3, help="Number of suggestions")
    args = parser.parse_args()
    if args.k < 1:
        parser.error("-k must be positive")
    model = load_model()

    def display(step):
        print(", ".join(suggest(model, step, args.k)))

    if args.step:
        display(" ".join(args.step))
        return
    print("Enter a recipe step. Submit an empty line to quit.")
    while True:
        try:
            step = input("> ").strip()
        except EOFError:
            break
        if not step:
            break
        display(step)


if __name__ == "__main__":
    main()
