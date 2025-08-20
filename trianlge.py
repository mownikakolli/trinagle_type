def check_triangle_type(a,b,c):
    if a + b > c and a + c > b and b + c > a:
        print("it is a valid triangle")
        if a == b == c:
            print("the triangle is equilateral")
        elif a == b or b == c or c == a:
            print("the triangle is isosceles")
        elif a**2 + b**2 == c**2 or b**2 + c**2 == a**2 or c**2 + a**2 == b**2 :
            print("this is right-angled triangle")
        else:
            print("this is scalene triangle")
    else:
        print("not a valid triangle")
s1 = float(input("enter side 1:"))     
s2 = float(input("enter side 2:"))
s3 = float(input("enter side 3:"))   
check_triangle_type(s1,s2,s3) 