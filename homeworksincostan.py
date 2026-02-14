import math

#Taking the input from the user
angle=float(input("Please enter an angle in degrees: "))

#Converting degrees to radians
angle_radians=math.radians(angle)

#Calculate sin, cos and tan
sin_val=math.sin(angle_radians)
cos_val=math.cos(angle_radians)
tan_val=math.tan(angle_radians)

# Printing the results clearly
print(f"\nResults for {angle}°:")
print(f"Sine: {sin_val:.4f}")
print(f"Cosine: {cos_val:.4f}")
print(f"Tangent: {tan_val:.4f}")



