def split_and_join(line):
    sep = line.split(" ")
    return "-".join(sep)

if __name__ == '__main__':
    line = input()
    result = split_and_join(line)
    print(result)