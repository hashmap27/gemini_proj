
def get_sum(num1, num2):
    return num1 + num2

if __name__ == "__main__":
    try:
        num1 = float(input("첫 번째 숫자를 입력하세요: "))
        num2 = float(input("두 번째 숫자를 입력하세요: "))
        total_sum = get_sum(num1, num2)
        print(f"두 숫자의 합은: {total_sum} 입니다.")
    except ValueError:
        print("유효한 숫자를 입력해주세요.")
