def swap1(z,d):
    z = z ^ d
    d = z ^ d
    z = z ^ d
    print("After swaping : z = ",z, "d = ", d)

def swap2(a,b):
    a = (a & b) + (a | b)
    b = a + (~b) + 1
    a = a + (~b) + 1
    print("After Swaping : a = ", a, "b = ", b)

swap1(2000,5920592)
swap2(52433,950235)