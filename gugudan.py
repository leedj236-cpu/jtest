def get_gugudan():
    result = ""
    for i in range(2, 10):
        result += f"--- {i}단 ---\n"
        for j in range(1, 10):
            result += f"{i} x {j} = {i * j}\n"
        result += "\n"
    return result

def main():
    print(get_gugudan())

if __name__ == "__main__":
    main()
