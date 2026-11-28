def aa(a,b=0,v=" "):
    if b==len(a):
        return v
    if len(a[b])>len(v):
        
        v=a[b]
    return aa(a,b+1,v)
str=input("enter:")
s=str.split( )
vp=aa(a=s)
print(vp)
sp=len(vp)
print(sp)