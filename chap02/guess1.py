import random

secret_number = random.randint(1, 20)
guess = 0

for i in range(1, 7):
    guess = int(input("1〜20の数を入力してください: "))

    if guess < secret_number:
        print("あなたの推定値は小さいです")
    elif guess > secret_number:
        print("あなたの推定値は大きいです")
    else:
        break

if guess == secret_number:
        print(f"当たり！ {i}回で当てました！")
else:
    print(f"残念！ 正解は{secret_number}でした")
