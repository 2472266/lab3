import math
#convert polar coordinates (r,theta) into cartesien cordinates (x,y)
def polar_to_cartesien(r,theta):
 
 x= r*math.cos((theta))   
 y= r*math.sin((theta))

 return(round(x,5), round(y,5) )

r= float(input("what is the radius in the cartesian plan"))
theta=float(input("what is the angle(in degres) in the polar plan"))
print(f"the coordinates {r, theta} in the polar plane represents the coordinates{polar_to_cartesien} in the cartesian plan ")



#function 2 converting cartesian to polar coordinates
def cartesien_to_polar(x,y):
  r= math.sqrt(x**2+y**2)
  theta=(math.atanh(y/x))

  return(round(r,5), round(theta,5))
x= float(input("enter r"))
y= float(input("enter y"))
print (f"the coordinates in the cartesian plan {x,y} represent the coordinates {cartesien_to_polar} in the polar plan ")



#function 3 calculate the position of a pendulum 
def pendulum_position(A,omega,phi, t):
   phi_rad= math.radiants(phi)
   x_t= A*math.cos(omega*t+ phi_rad)
   return(round(x_t,5))
A=float(input("enter amplitude A"))
omega= float(input("enter omega"))
phi= float(input("enter phi(degrees)"))
t=float(input("enter time t"))
print(f"the position is {pendulum_position} when the set up is {A,omega,phi, t}")
