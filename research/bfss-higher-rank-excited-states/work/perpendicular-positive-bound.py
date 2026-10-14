from flint import arb,ctx
ctx.prec=120
N=8192;pi=arb.pi();h=pi/(2*N)
S0=arb(0);S1=arb(0);S2=arb(0)
for i in range(1,N):
 u=h*i;z=u.sin()**2;f=1/(1+z).sqrt()
 S0+=f;S1+=z*f;S2+=z.acos()**2*f/4
fend=1/arb(2).sqrt()
I0=(h*(S0+fend)).union(h*(S0+1))
I1=(h*S1).union(h*(S1+fend))
I2=(h*S2).union(h*(S2+pi*pi/16))
mu=I1/I0;kappa=arb(1)/4+3*I2/(2*I0);beta=(kappa-arb(4)/7)/4
print('N',N,'I0',I0,'I1',I1,'I2',I2)
print('mu',mu,'kappa',kappa,'beta',beta)
lam={'s0':2*kappa/beta,'s2':4/(3*beta),'s1':(arb(1)/3+3*kappa/4)/beta,'c3':12*mu*mu/(5*beta),'a':24*mu*mu/(25*beta),'b_noncommuting':1+arb(8)/(21*beta)}
for name,val in lam.items():print(name,val)
