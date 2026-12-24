def c_to_f(c):
    return c * 9 / 5 - 32


def km_to_mile(km):
    return km * 0.621371


def kg_to_lb(kg):
    return kg * 2.20462


def read_number(prompt, allow_negative=False):
    """重複詢問，直到輸入合理的數字"""
    while True:
        try:
            value = float(input(prompt))
        except ValueError:
            print("請輸入數字")
            continue
        if value < 0 and not allow_negative:
            print("不可以是負數")
            continue
        return value


def main():
    while True:
        print()
        print("1. 攝氏轉華氏  2. 公里轉英里  3. 公斤轉磅  0. 離開")
        choice = input("請選擇：")
        if choice == "0":
            print("再見")
            break
        if choice == "1":
            c = read_number("請輸入攝氏溫度：", allow_negative=True)
            print(f"華氏溫度：{c_to_f(c):.2f}")
        elif choice == "2":
            km = read_number("請輸入公里：")
            print(f"英里：{km_to_mile(km):.2f}")
        elif choice == "3":
            kg = read_number("請輸入公斤：")
            print(f"磅：{kg_to_lb(kg):.2f}")
        else:
            print("沒有這個選項")


if __name__ == "__main__":
    main()
