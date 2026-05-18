#Sort Dictionary by Key and Value
def sort_dict_by_key_value(d):
    for i in sorted(d.keys()):
        print(f"{i}: {d[i]}")   
dic={"apple": 3, "banana": 1, "orange": 2}
sort_dict_by_key_value(dic)