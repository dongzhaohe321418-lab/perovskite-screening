# point-charge estimate of dKRA and dE for a +1 dopant, periodic (neutralising background) and isolated, eps = 1 (divide by eps)
from lib import *
from scipy.special import erfc
def psi(cell,r,eta=.25):
    c=np.array(cell);V=abs(np.linalg.det(c));G=2*np.pi*np.linalg.inv(c).T;g=np.mgrid[-4:5,-4:5,-4:5].reshape(3,-1).T
    R=np.linalg.norm(r+g@c,axis=1);k=g[np.any(g!=0,1)]@G;k2=(k**2).sum(1)
    return 14.3996e3*((erfc(eta*R)/R).sum()+4*np.pi/V*(np.exp(-k2/4/eta**2)/k2*np.cos(k@r)).sum()-np.pi/V/eta**2)
for hop in PATHS:
    s=path(hop);h=read(HF[s['P']['host']]);b=read(f'{B}{hop}/host_band_f64.extxyz',index=3);S=b.positions[s['h_i']];I=h.positions[s['P']['i']];J=I+s['d']
    for k in('S2','F','Ei','Ej'):
        x=h.positions[s['host233'][k]];out=[]
        for f in(lambda r:psi(h.cell,mic(h.cell,r)[0]),lambda r:14.3996e3/np.linalg.norm(mic(h.cell,r)[0])):
            a,c,m=f(I-x),f(J-x),f(S-x);out+=[(a+c)/2-m,a-c]      # start: vacancy at j, end: vacancy at i
        print(hop,k,'d %.1f %.1f'%s['dist'][k],'eps=6: periodic dKRA %+.0f dE %+.0f | isolated %+.0f %+.0f'%tuple(np.array(out)/6),' eps=25 isolated dKRA %+.0f dE %+.0f'%(out[2]/25,out[3]/25))
