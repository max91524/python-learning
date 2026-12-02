def split(string, sep):
    if sep == '':
        raise ValueError

    string_len = len(string)
    sep_len = len(sep)

    result = []
    s = ''
    i = 0

    while i < string_len:
        if string[i:i+sep_len] != sep:
            s += string[i]
            i += 1
        else:
            result.append(s)
            s = ''
            i += sep_len

    result.append(s)
    return result

string = '1//2//3'
sep = '//'
result = split(string, sep)
print(result)
