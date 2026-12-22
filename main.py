import argparse
import secrets
import string


GROUPS = {
    "lower": string.ascii_lowercase,
    "upper": string.ascii_uppercase,
    "digits": string.digits,
    "symbols": "!@#$%^&*+-_=.?",
}
AMBIGUOUS = frozenset("Il1O0o")


def bounded_int(minimum: int, maximum: int):
    def parse(text: str) -> int:
        try:
            value = int(text)
        except ValueError as error:
            raise argparse.ArgumentTypeError("нужно целое число") from error
        if not minimum <= value <= maximum:
            raise argparse.ArgumentTypeError(f"допустимо от {minimum} до {maximum}")
        return value
    return parse


def generate(length: int, groups: list[str]) -> str:
    alphabet = "".join(groups)
    while True:
        password = "".join(secrets.choice(alphabet) for _ in range(length))
        if all(any(symbol in password for symbol in group) for group in groups):
            return password


def main() -> int:
    parser = argparse.ArgumentParser(description="Генератор случайных паролей.")
    parser.add_argument("--length", type=bounded_int(1, 256), default=20)
    parser.add_argument("--count", type=bounded_int(1, 100), default=1)
    parser.add_argument("--only", nargs="+", choices=tuple(GROUPS), default=list(GROUPS),
                        help="группы символов, которые должны быть в пароле")
    parser.add_argument("--no-ambiguous", action="store_true", help="исключить похожие I, l, 1, O, 0, o")
    args = parser.parse_args()

    selected = list(dict.fromkeys(args.only))
    if args.length < len(selected):
        parser.error("длина должна быть не меньше числа выбранных групп")
    excluded = AMBIGUOUS if args.no_ambiguous else frozenset()
    groups = ["".join(symbol for symbol in GROUPS[name] if symbol not in excluded) for name in selected]

    for _ in range(args.count):
        print(generate(args.length, groups))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
