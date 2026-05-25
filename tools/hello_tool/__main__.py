from common.paths import ensure_output_dir


def main() -> None:
    output_dir = ensure_output_dir()
    print("Automation tools project is ready.")
    print("Output directory:", output_dir)


if __name__ == "__main__":
    main()
