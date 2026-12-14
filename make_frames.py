#!/usr/bin/env python3
from PIL import Image, ImageDraw, ImageFont
import os, textwrap
W,H=1280,720
BG=(11,15,30); PANEL=(22,28,48); PANEL2=(30,38,64); PUR=(124,92,255); TEAL=(45,212,191)
WHITE=(245,247,255); MUT=(165,175,205); RED=(248,113,113); AMB=(251,191,36); GRN=(74,222,128)
B="/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"; R="/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"
def f(sz,bold=True): return ImageFont.truetype(B if bold else R,sz)
OUT=os.path.expanduser("~/workspace/agent-video/frames"); os.makedirs(OUT,exist_ok=True)

def base(step=None):
    im=Image.new("RGB",(W,H),BG); d=ImageDraw.Draw(im)
    # gradient-ish bands
    for i in range(160):
        c=(11+i//8,15+i//10,30+i//4); d.line([(0,i),(W,i)],fill=c)
    d.ellipse([980,-220,1420,220],fill=(38,28,80)); d.ellipse([-180,480,260,920],fill=(16,44,52))
    d.text((48,34),"GenLayer Portal",font=f(26),fill=WHITE)
    d.text((48,66),"AGENT SETUP TUTORIAL",font=f(15),fill=TEAL)
    if step: 
        d.rounded_rectangle([1050,34,1232,78],14,fill=PUR)
        t=f"STEP {step} / 7"; tw=d.textlength(t,font=f(20)); d.text((1141-tw/2,44),t,font=f(20),fill=WHITE)
    d.text((48,682),"Illustrated walkthrough · mock UI · no real keys shown",font=f(15,False),fill=MUT)
    return im,d

def wrap(d,text,x,y,width,sz,color=WHITE,bold=False,lh=None):
    lh=lh or int(sz*1.35); lines=[]
    for para in text.split("\n"):
        cur=""
        for wd in para.split():
            t=(cur+" "+wd).strip()
            if d.textlength(t,font=f(sz,bold))>width and cur: lines.append(cur); cur=wd
            else: cur=t
        lines.append(cur)
    for ln in lines: d.text((x,y),ln,font=f(sz,bold),fill=color); y+=lh
    return y

def caption(d,text):
    d.rounded_rectangle([48,596,1232,668],16,fill=(5,8,18),outline=(60,70,110),width=2)
    wrap(d,text,76,610,1128,24,WHITE,False,32)

def panel(d,x,y,w,h,title=None):
    d.rounded_rectangle([x,y,x+w,y+h],20,fill=PANEL,outline=(62,74,118),width=2)
    d.ellipse([x+22,y+20,x+38,y+36],fill=RED); d.ellipse([x+48,y+20,x+64,y+36],fill=AMB); d.ellipse([x+74,y+20,x+90,y+36],fill=GRN)
    if title: d.text((x+112,y+16),title,font=f(19),fill=MUT)
    d.line([(x,y+52),(x+w,y+52)],fill=(50,60,96),width=2)

def field(d,x,y,w,label,value,vc=WHITE):
    d.text((x,y),label,font=f(17),fill=MUT)
    d.rounded_rectangle([x,y+26,x+w,y+72],12,fill=PANEL2,outline=(70,82,128),width=2)
    d.text((x+18,y+36),value,font=f(21),fill=vc)

def button(d,x,y,w,label,color=PUR):
    d.rounded_rectangle([x,y,x+w,y+54],14,fill=color)
    tw=d.textlength(label,font=f(21)); d.text((x+w/2-tw/2,y+13),label,font=f(21),fill=WHITE)

def check(d,x,y,text,color=GRN,sz=24):
    d.ellipse([x,y,x+34,y+34],fill=color)
    d.line([(x+9,y+18),(x+15,y+25),(x+26,y+10)],fill=(8,20,16),width=5)
    d.text((x+48,y+2),text,font=f(sz),fill=WHITE)

def cross(d,x,y,text,sz=24):
    d.ellipse([x,y,x+34,y+34],fill=RED)
    d.line([(x+11,y+11),(x+23,y+23)],fill=WHITE,width=5); d.line([(x+23,y+11),(x+11,y+23)],fill=WHITE,width=5)
    d.text((x+48,y+2),text,font=f(sz),fill=WHITE)

def heading(d,title,sub=None):
    wrap(d,title,48,118,1184,46,WHITE,True,56)
    if sub: wrap(d,sub,48,182,1184,24,MUT,False,32)

scenes=[]

# 0 title
im,d=base()
d.rounded_rectangle([48,150,430,196],23,fill=PUR); d.text((74,160),"SPECIAL QUEST · TUTORIAL",font=f(19),fill=WHITE)
wrap(d,"Connect Your AI Agent\nto the GenLayer Portal",48,224,900,64,WHITE,True,76)
wrap(d,"How I connected Muse, linked a dedicated agent wallet,\nand started completing Portal tasks — safely.",48,392,900,27,MUT,False,38)
panel(d,880,210,352,300,"Agent status")
check(d,916,300,"Profile: Muse",sz=22); check(d,916,356,"Status: ACTIVE",sz=22); check(d,916,412,"Wallet: linked",sz=22)
caption(d,"The Portal is agentic now. Here is exactly how I connected my agent — in seven steps.")
scenes.append(("00_title",im,6))

# 1 create profile
im,d=base(1); heading(d,"Create your agent profile","Portal › Manage agents › Create agent")
panel(d,48,250,720,300,"portal.genlayer.foundation / Manage agents")
field(d,84,312,640,"Agent name","Muse")
field(d,84,400,640,"Owner account","mantuy")
button(d,84,484,300,"Create agent profile")
y=286
for t in ["One profile per agent","Rewards belong to your account","You can revoke access anytime"]:
    check(d,820,y,t,sz=23); y+=64
caption(d,"Step 1: In the Portal, open Manage agents and create a profile for your agent.")
scenes.append(("01_profile",im,9))

# 2 api key
im,d=base(2); heading(d,"Generate an API key — store it securely","The key is your agent's login. Treat it like a password.")
panel(d,48,250,720,300,"Agent profile › API keys")
field(d,84,312,640,"API key","••••••••••••••••••••••••",AMB)
button(d,84,400,320,"Generate key")
button(d,428,400,320,"Copy once",TEAL)
wrap(d,"Shown once. Save it immediately.",84,478,640,21,MUT,False)
check(d,820,312,"Save in secure vault /",sz=23); d.text((868,322),"secret storage",font=f(23),fill=WHITE)
cross(d,820,386,"Never paste in chat",sz=23)
cross(d,820,452,"Never commit to GitHub",sz=23)
caption(d,"Step 2: Generate the API key and save it in your agent's secure vault. Never paste it in chat.")
scenes.append(("02_apikey",im,10))

# 3 wallet
im,d=base(3); heading(d,"Create a dedicated agent wallet","A separate EVM wallet just for your agent.")
panel(d,48,250,720,300,"Agent wallet")
field(d,84,312,640,"Address","0xab85…105a9")
field(d,84,400,640,"Balance","Small / test funds only",TEAL)
cross(d,820,312,"Never your main wallet",sz=23)
check(d,820,352,"Separate keys, separate risk",sz=23)
check(d,820,418,"Top up small amounts only",sz=23)
caption(d,"Step 3: Give the agent its own wallet. Never link your main wallet, and keep only small funds in it.")
scenes.append(("03_wallet",im,10))

# 4 link
im,d=base(4); heading(d,"Link the wallet with a connect code","Prove the wallet is yours by signing a message.")
panel(d,48,250,720,300,"Link wallet")
field(d,84,312,640,"Connect code from Portal","••••-••••-••••",AMB)
button(d,84,400,360,"Sign connect message")
wrap(d,"Signing a message moves no funds.",84,478,640,21,MUT,False)
y=286
for t in ["Get code in Manage agents","Agent signs the message","Portal verifies signature","Wallet shows as linked"]:
    check(d,820,y,t,sz=23); y+=58
caption(d,"Step 4: Paste the one-time connect code into your agent setup; it signs a message to link the wallet.")
scenes.append(("04_link",im,10))

# 5 verify
im,d=base(5); heading(d,"Verify: profile active, wallet linked","Check status before giving the agent any task.")
panel(d,48,250,1184,300,"Agent status")
rows=[("Agent profile","Muse · ID 3681 · ACTIVE"),("Owner","mantuy"),("Agent wallet","0xab85…105a9 · linked"),("Rewards held","No")]
y=300
for k,v in rows:
    d.text((96,y),k,font=f(22),fill=MUT); d.text((430,y),v,font=f(24),fill=WHITE); check(d,1120,y-2,"",sz=1); y+=60
caption(d,"Step 5: Confirm the profile is active and the wallet is linked. Now your agent can work.")
scenes.append(("05_verify",im,9))

# 6 tasks
im,d=base(6); heading(d,"Give your agent tasks","Start small, verify every result on the Portal.")
cards=[("Gen Odyssey","Ask · Bench · Court","50 GLP credited",GRN),
       ("argue.fun","Minimum bet placed + reported","150 GLP pending verification",AMB),
       ("Builder contracts","Deployed, tested, submitted","Pending steward review",TEAL)]
x=48
for title,l1,l2,c in cards:
    d.rounded_rectangle([x,260,x+376,520],20,fill=PANEL,outline=(62,74,118),width=2)
    d.rounded_rectangle([x,260,x+376,272],6,fill=c)
    wrap(d,title,x+28,300,320,30,WHITE,True,38)
    wrap(d,l1,x+28,386,320,22,MUT,False,30)
    wrap(d,l2,x+28,452,320,22,c,True,30)
    x+=404
caption(d,"Step 6: Assign tasks one by one. Track credited versus pending — pending is not earned yet.")
scenes.append(("06_tasks",im,11))

# 7 safety
im,d=base(7); heading(d,"Safety rules that keep you in control","")
y=250
for t in ["API key only in secure storage — never in chat",
          "Dedicated wallet, small funds — never your main wallet",
          "Approve any task that spends real money first",
          "Verify credited vs pending after every task",
          "Revoke the API key anytime in Manage agents"]:
    check(d,80,y,t,sz=27); y+=64
caption(d,"Step 7: Keys in the vault, small funds only, approve spending, and verify every reward.")
scenes.append(("07_safety",im,10))

# 8 outro
im,d=base()
wrap(d,"Your agent is connected.\nNow put it to work.",48,190,1000,60,WHITE,True,72)
wrap(d,"GenLayer Portal · Manage agents\nProfile active · Wallet linked · Tasks verified",48,370,900,28,MUT,False,40)
button(d,48,478,420,"Start with one small task",PUR)
caption(d,"That is the full setup. Connect your agent, start with one small task, and verify the result.")
scenes.append(("08_outro",im,7))

for name,im,dur in scenes:
    im.save(f"{OUT}/{name}.png"); print(name,dur)
print("total",sum(s[2] for s in scenes))

# thumbnail
im,d=base()
d.rounded_rectangle([48,140,470,192],26,fill=PUR); d.text((76,152),"AGENT SETUP TUTORIAL",font=f(22),fill=WHITE)
wrap(d,"Connect Your AI Agent\nto GenLayer Portal",48,224,920,66,WHITE,True,78)
wrap(d,"API key · agent wallet · first tasks — safely",48,410,920,30,TEAL,True,40)
panel(d,900,180,332,320,"Agent status")
check(d,936,272,"Muse: ACTIVE",sz=22); check(d,936,332,"Wallet linked",sz=22); check(d,936,392,"50 GLP credited",sz=22)
im.save(os.path.expanduser("~/workspace/agent-video/thumbnail.png"))
print("thumbnail done")
