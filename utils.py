def str_to_list(str, sep=None, cast_method=None):
    l = str.split(sep=sep)
    if cast_method:
        return [cast_method(e) for e in l]
    else:
        return l

def elem_counts(l):
    elem_counts_dict = {} # mapping of element to number of times it appears in arr
    for e in l:
        if e in elem_counts_dict:
            elem_counts_dict[e] += 1
        else:
            elem_counts_dict[e] = 1

    return elem_counts_dict