tasks = []

while True:
    print("\n=== タスク管理 ===")
    print("1. タスク追加")
    print("2. 一覧表示")
    print("3. 終了")

    choice = input("選択してください: ")

    if choice == "1":
        task = input("タスクを入力: ")
        tasks.append(task)
        print("追加しました！")

    elif choice == "2":
        for i, t in enumerate(tasks):
            print(f"{i+1}: {t}")

    elif choice == "3":
        print("終了します")
        break

    else:
        print("無効な入力")