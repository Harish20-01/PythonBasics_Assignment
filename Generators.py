def even_number(num):
    for i in range(num):
        if i%2==0:
            yield i

print("Even Numbers from 1 to 10")
gen=even_number(10)
for i in gen:
    print(i)