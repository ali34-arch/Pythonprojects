list = ["Apple", "Banana", "Cherry"]
num_list = [1, 2 ,3 ,4 ,5 ,6 ,7 ,8 ,9 ,10]
def linear_search(needle,haystack):
    for searchcount in range(len(haystack)):
        if haystack[searchcount] == needle:
            return searchcount
    return -1
print(linear_search(21, [7, 14, 21, 28]))

low = 0
high = len(num_list) - 1
found = 0
while low <= high and found == False:
    mid = (low + high) // 2
    if num_list[mid] == "4":
        low = mid + 1
    elif num_list[mid] == "Banana":
        low = mid + 1
