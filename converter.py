def c_to_f(c):
    return c * 9 / 5 + 32


def main():
    c = float(input("請輸入攝氏溫度："))
    print(f"華氏溫度：{c_to_f(c):.2f}")


if __name__ == "__main__":
    main()
