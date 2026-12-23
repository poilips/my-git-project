def c_to_f(c):
    return c * 9 / 5 + 32


def km_to_mile(km):
    return km * 0.621371


def main():
    print("1. 攝氏轉華氏  2. 公里轉英里")
    choice = input("請選擇：")
    if choice == "1":
        c = float(input("請輸入攝氏溫度："))
        print(f"華氏溫度：{c_to_f(c):.2f}")
    elif choice == "2":
        km = float(input("請輸入公里："))
        print(f"英里：{km_to_mile(km):.2f}")


if __name__ == "__main__":
    main()
