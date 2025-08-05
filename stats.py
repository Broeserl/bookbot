def count_words_in_string(text):
    return len(text.split())

def sort_on(items):
    return items["num"]

def count_symbols_in_string(text):
    ret = {}
    for character in text.lower():
        if not character in ret:
            ret[character] = 1
        else:
            ret[character] += 1
    return ret

def temp(input_dict):
    ret = []
    for ele in input_dict:
        temp = dict()
        temp["char"] = ele
        temp["num"] = input_dict[ele]
        ret.append(temp)

    ret.sort(reverse=True, key=sort_on)
    return ret
