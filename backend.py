import matplotlib.pyplot as plt
import numpy as np
 #input
L=6.0


#for point load information. 
# It is list of dictionaries.
# x gives distance from left support and P gives magnitude of point load (+ve downwards)
point_loads=[
    {"x":4.5,"P":5.0},
    
]
#for udl
udls=[
    {"a":0.0,"b":1.5,"w":-4.0},
    {"a":3.0,"b":6.0,"w":2.0}

    #(a gives start, b gives end,w gives weight per unit length)
]

uvls=[
    {"a":0.0,"b":0.0,"w1":0.00,"w2":00.0}
    #(a gives start, b gives end,w1 gives inital weight and w2 gives final weight)

]

#functions defined for conversion of udl, uvl to point loads 
def convert_udl_to_point_load(udl):
    a,b,w=udl["a"],udl["b"],udl["w"]
    L=b-a
    W=w*L
    x=a+(L/2)

    return {"x":x ,"P":W}

def convert_uvl_to_point_load(uvl):

    a,b,w1,w2=uvl["a"],uvl["b"],uvl["w1"],uvl["w2"]
    L=b-a
    W=0.5*L*(w1+w2)

    x_from_a=0
    if w1==w2:
        x_from_a=L/2
    else:
        x_from_a=(L*(w1+2*w2))/(3*(w1+w2))
    x=a+x_from_a

    return {"x":x ,"P":W}

#adding of point loads to all loads 

all_loads=point_loads.copy()

## converting udl to point loads

for udl in udls:
    all_loads.append(convert_udl_to_point_load(udl))

## converting uvl to point loads
for uvl in uvls:
    all_loads.append(convert_uvl_to_point_load(uvl))

# finding the support reacntions a and b 

total_load=sum([load["P"] for load in all_loads])
moment_about_A=sum([load["P"]*load["x"] for load in all_loads])

R_a=moment_about_A/L
R_b=total_load-R_a

print(f"Reaction at support RA:{R_a:.2f} kN ,RB= {R_b:.2f} kN")

##calculation of shear force and bending moment 

nx=500
x_vals=np.linspace(0,L,nx) # this a numpy array of nx values from 0 to L.
SF=np.zeros(nx)    # this makes numpy array of length nx with all values zero
BM=np.zeros(nx)

for i,x in enumerate(x_vals):     # x_vals is array defined above
    shear=R_a
    moment=R_a*x
    for load in all_loads:
        if x>=load["x"]:
            shear-=load["P"]
            moment-=load["P"]*(x-load["x"])
    SF[i]+=shear
    BM[i]+=moment


#max bending moment
max_BM = np.max(BM)    # numpy function it gives largest value in BM array.
max_BM_x = x_vals[np.argmax(BM)]   #np.argmax is numpy function it gives index position of largest value in BM array.  

print(f"Maximum Bending Moment = {max_BM:.2f} kNm at x = {max_BM_x:.2f} m")


# plotting shear force and bending moment diagrams
plt.figure(figsize=(12,8))
# Shear Force Diagram
plt.subplot(2,1,1)
plt.plot(x_vals, SF, label="Shear Force", color="blue")
plt.axhline(0, color="darkgreen", linewidth=1, linestyle="-")
plt.title("Shear Force Diagram (SFD)")
plt.xlabel("Beam length (m)")
plt.ylabel("Shear Force (kN)")
plt.legend()
plt.grid(True,color="orange")

# Bending Moment Diagram
plt.subplot(2,1,2)
plt.plot(x_vals, BM, label="Bending Moment", color="red")
plt.axhline(0, color="darkgreen", linewidth=1, linestyle="-")

plt.scatter(max_BM_x, max_BM, color="purple", s=60, label="Max B.M.")
plt.text(max_BM_x, max_BM, f"  Max = {max_BM:.2f} kNm\n  at x={max_BM_x:.2f} m", color="purple")

plt.title("Bending Moment Diagram (BMD)")

plt.xlabel("Beam length (m)")
plt.ylabel("Bending Moment (kN·m)")
plt.legend()
plt.grid(True,color="orange")

plt.tight_layout()
plt.show()
