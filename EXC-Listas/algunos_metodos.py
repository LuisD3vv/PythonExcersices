if __name__ == '__main__':
    N = int(input())
    # print(N, input())
    l = []
    commands = []
    for x in range(N):
        commands.append(input().split(' '))
    for i in range(len(commands)):
        if commands[i][0] == 'insert':
            l.insert(int(commands[i][1]), int(commands[i][2]))
        elif commands[i][0] == 'print':
            print(l)
        elif commands[i][0] == 'remove':
            l.remove(int(commands[i][1]))
        elif commands[i][0] == 'append':
            l.append(int(commands[i][1]))
        elif commands[i][0] == 'sort':
            l.sort()
        elif commands[i][0] == 'pop':
            l.pop()
        elif commands[i][0] == 'reverse':
            l.reverse()
        else:
            print("enter valid input")    