def mutate_string(string,position,character):
    divide = list(string)
    divide[position] = character
    return "".join(divide)
if __name__ == "__main__":
    s = input()
    p,c = input().split()
    s_new = mutate_string(s,int(p),c)
    print(s_new)