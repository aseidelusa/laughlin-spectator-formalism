"""Exact coefficients transcribed from Appendix A of Gap_of_gaps-7(1).pdf.

The seven coefficient columns following residue r are W0,W1,o,A0,A1,theta+,theta-. All values below are literal integers.
read_record() returns two dictionaries indexed as specified by their key names.
"""
from fractions import Fraction as F

TABLE = [
    [2647004,1638993,-535602,71279605,113600714,31467916,81110125],
    [184391,-943635,375231,71279605,49946680,78434687,118872825],
    [-17627965,2079825,1918276,93818728,171469736,70032377,146494565],
    [2721894,-13513666,-18780953,71279605,213909876,20972648,149885205],
    [8037784,6133223,-4737967,142340072,229137637,0,70677787],
    [7583457,4643333,1783128,148337085,49946680,0,98012739],
    [6067030,4702761,743215,96723757,116105546,56862024,121846652],
    [5600073,2533599,-112852,184326811,112415372,0,143994980]
]
ELL = [
    [1507824,1058864],[1573944,1105196],[942740,662064],[547844,384960],
    [374888,263288],[379772,266712],[560008,393484],[916896,643952]
]
def read_record():
    """W[j,r], alpha[j,t], theta[plus/minus,t], o[r], h[j], ell[j,r]."""
    V=[[F(v,2**26) for v in col] for col in zip(*TABLE)]
    l=[[F(v,2**26) for v in col] for col in zip(*ELL)]
    primary=dict(d=8,x=5,K=8,R0=38,W=V[:2],o=V[2],alpha=V[3:5],
                 theta=V[5:7],ell=l,h=[F(7125665,2**24),F(2501917,2**23)],
                 amin=[F(71279605,2**26),F(6243335,2**23)],v=1)
    u=[F(v,2**24) for v in (5754,5497,5599)]
    a=[F(v,2**24) for v in (8824,8494,9265)]
    z=[F(0)]*3
    small=dict(d=3,x=16,K=5,R0=5,W=[u],o=z,alpha=[a],
               theta=[z[:],z[:]],ell=[z[:]],h=[F(16971,2**24)],
               amin=[min(a)],v=3)
    return [primary,small]

def heat():
    return [(F(37,50),F(707,2**26)),(F(19,20),F(1,2**26))]
