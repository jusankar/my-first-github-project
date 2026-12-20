def build_greeting(name: str) -> str:
    clean_name = name.strip() or "Developer"
    return f"Welcome to GitHub Actions and PRs, {clean_name}!"


def main() -> None:
    user_name = "Junior Dev"
    message = build_greeting(user_name)
    print(message)


if __name__ == "__main__":
    main()