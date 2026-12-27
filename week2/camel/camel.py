def main():
    prompt = input("camelCase: ")
    snake = ""

    for i in prompt:
        if i.isupper():
            snake = snake + "_" + i.lower()
        else:
            snake = snake + i
    print(snake)


main()
