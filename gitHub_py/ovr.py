#Cette code est de determiner ton OVR et ton poste de football dans le rectangle vert  
Pac=int(input("donner ton vitess"))
Sho=int(input("donner ton frape"))
Pas=int(input("donner ton passe"))
Dri=int(input("donner ton drible"))
Def=int(input("donner ton defense"))
Phy=int(input("donner ton fort physique"))
foot=input("saiser L pour gauche et R pour droit ")

OVR=0
post=""
ST=(0.20*Pac)+(0.35*Sho)+(0.05*Pas)+(0.25*Dri)+(0.15*Phy)
CF=(0.15*Pac)+(0.3*Sho)+(0.15*Pas)+(0.3*Dri)+(0.1*Phy)
LW=(0.30*Pac)+(0.2*Sho)+(0.15*Pas)+(0.3*Dri)+(0.05*Phy)
RW=LW
CAM=(0.10*Pac)+(0.2*Sho)+(0.3*Pas)+(0.3*Dri)+(0.1*Phy)
CM=(0.15*Pac)+(0.1*Sho)+(0.3*Pas)+(0.2*Dri)+(0.05*Phy)+(0.2*Def)
CDM=(0.10*Pac)+(0.05*Sho)+(0.25*Pas)+(0.1*Dri)+(0.15*Phy)+(0.35*Def)
LM=(0.3*Pac)+(0.15*Sho)+(0.2*Pas)+(0.25*Dri)+(0.05*Phy)+(0.05*Def)
RM=LM
LWB=(0.30*Pac)+(0.05*Sho)+(0.2*Pas)+(0.15*Dri)+(0.10*Phy)+(0.2*Def)
RWB=LWB
LB=(0.20*Pac)+(0.2*Pas)+(0.1*Dri)+(0.15*Phy)+(0.35*Def)
RB=LB
CB=(0.05*Pac)+(0.1*Pas)+(0.05*Dri)+(0.3*Phy)+(0.5*Def)
if OVR<ST:
    OVR=ST
    post="ST"
if OVR<CF:
    OVR=CF
    post="CF"
if OVR<LW:
    OVR=LW
    if foot=="L":
        post="LW"
    else:
        post="RW"
if OVR<CAM:
    OVR=CAM
    post="CAM"
if OVR<CM:
    OVR=CM
    post="CM"
if OVR<CDM:
    OVR=CDM
    post="CDM"
if OVR<RM:
    OVR=RM
    if foot=="L":
         post="LM"
    else:
        post="RM"
if OVR<LWB:
    OVR=LWB
    if foot=="L":
        post="LWB"
    else:
        post="RWB"
if OVR<LB:
    OVR=LB
    if foot=="L":
        post="LB"
    else:
        post="RB"
if OVR<CB:
    OVR=CB
    post="CB"
OVR=int(OVR)
print(f"Votre post est : {post}  avec une OVR : {OVR} et son foot est {foot}")