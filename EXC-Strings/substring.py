def count_substring(string, sub_string):
    count = 0
    for i in range(len(string) - len(sub_string) + 1): # el 1 es para poder tener el ultimo indice utilizable 0,1 -> +1= 0,1,2, posiciones utilizables donde caben n veces el subtring en el string orignal
        if string[i:i +  len(sub_string)] == sub_string:
            print(string[i:i +  len(sub_string)])
            count += 1
    return count
if __name__ == '__main__':
    string = input().strip()
    sub_string = input().strip()
    
    count = count_substring(string, sub_string)
    print(count)