def sort(a, mode):
    c = s = 0
    n = len(a)

    for i in range(n):
        if mode == "Bubble":
            for j in range(n-i-1):
                c += 1
                if a[j] > a[j+1]:
                    a[j], a[j+1] = a[j+1], a[j]
                    s += 1

        elif mode == "Selection":
            m = i
            for j in range(i+1, n):
                c += 1
                if a[j] < a[m]:
                    m = j
            if m != i:
                a[i], a[m] = a[m], a[i]
                s += 1

        else:
            j = i
            while j > 0:
                c += 1
                if a[j-1] <= a[j]:
                    break
                a[j], a[j-1] = a[j-1], a[j]
                s += 1
                j -= 1

    print(mode, a, c, s)

for m in ["Bubble", "Selection", "Insertion"]:
    sort([3, 1, 2], m)

a = [1, 2, 3]
l, r = 0, 2

while l <= r:
    m = (l+r)//2
    if a[m] == 2:
        print("Found at:", m)
        break
    elif a[m] < 2:
        l = m+1
    else:
        r = m-1