def main():
    str = input("Input: ")
    output = ""
    for i in str:
        if i not in "aeiouAEIOU":
            output = output + i
    print(f"Output: {output}")


main()
