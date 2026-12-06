import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from load import *
from rowcol import planes
from scipy.ndimage import gaussian_filter, uniform_filter
for i in (4,2):
    P=planes(raw(i)); R={k:P[k]-gaussian_filter(P[k],3) for k in P}
    e=uniform_filter(R['Gr00']**2,15); m=e<np.percentile(e,40)
    def c(a,b): x=R[a][m]; y=R[b][m]; return np.corrcoef(x,y)[0,1]
    print(i,'in-cell G: 00-01 %.3f 00-10 %.3f 00-11 %.3f | Gr00-Gb00 (other cell) %.3f | R00-Gr00 %.3f'%(c('Gr00','Gr01'),c('Gr00','Gr10'),c('Gr00','Gr11'),c('Gr00','Gb00'),c('R00','Gr00')))
