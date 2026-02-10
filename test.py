import math 
def findRoots(a, b, c): 
discriminant = b * b - 4 * a * c 
if discriminant > 0: 
sqrt_val = math.sqrt(discriminant) 
root1 =(-b + sqrt_val) / (2 * a) 
root2 = (-b - sqrt_val) / (2 * a) 
return (root1, root2) 
elif discriminant = = 0: 
root =-b / (2 * a) 
return (root,) 
else: 
real_part = -b / (2 * a) 
imaginary_part = math.sqrt(-discriminant) / (2 * a) 
return (f"{real_part} + {imaginary_part}i", f"{real_part} 
{imaginary_part}i")