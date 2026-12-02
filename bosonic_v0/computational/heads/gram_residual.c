/* This file is used by check_heads.py. All verification operations are integer. */
#include <stdint.h>
#include <stddef.h>

typedef __int128 I;
static I iabs(I a){return a<0?-a:a;}

/* Certify the minimum Gershgorin row lower bound for 2^50 T-Y Y^t.
   The input-pointer contract is enforced using numpy.ctypeslib in Python.
   Transmit a signed value by storing its sign and two base-2^63 pieces. */
int gram_lower(const int64_t *t, const int64_t *y, int n, uint64_t *out) {
    if (n<=0 || n>4096) return 1;
    for (int i=0; i<n; ++i) for (int j=0; j<n; ++j) {
        size_t u=(size_t)n*i+j;
        if (t[u]!=t[(size_t)n*j+i] || iabs((I)t[u])>=((I)1<<52) ||
            iabs((I)y[u])>=((I)1<<49) || (i<j && y[u]!=0)) return 2;
    }
    I rows[4096]={0};
    for (int i=0;i<n;++i) {
        const int64_t *yi=y+(size_t)i*n;
        for (int j=0;j<=i;++j) {
            const int64_t *yj=y+(size_t)j*n;
            I gram=0;
            for (int k=0;k<=j;++k) gram+=(I)yi[k]*yj[k];
            I rem=(I)t[(size_t)i*n+j]*((I)1<<50)-gram;
            if (i==j) rows[i]+=rem;
            else {I loss=iabs(rem); rows[i]-=loss;rows[j]-=loss;}
        }
    }
    I g=rows[0];
    for (int i=1;i<n;++i) if (rows[i]<g) g=rows[i];
    out[0]=(uint64_t)(g<0);I mag=iabs(g);
    out[1]=(uint64_t)(mag>>63);out[2]=(uint64_t)(mag&(((I)1<<63)-1));
    return 0;
}
