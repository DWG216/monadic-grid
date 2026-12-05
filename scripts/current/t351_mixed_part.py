"""t351: the interaction (mixed) part of the class-sum matrix M_ij and its moments.
M_ij = r_i + c_j + m_ij with zero row and column sums of m; A_ab (a, b != 0) depend only on m.
Leading terms: A_11 ~ lambda^2 sum ij m_ij, A_12 ~ lambda^2 sum C(i+2j,2) m_ij, A_22 ~ lambda^2 sum C(2i+2j,2) m_ij."""
import sys, random
exec(open('t350_lifted_sums.py').read().split("if __name__=='__main__':")[0])
random.seed(7)
for pp in [int(x) for x in sys.argv[1:]]:
    out=run(pp); R=out['R']; M=out['M']
    # interaction part needs division by 3 (means): work with 9*m = 9M - 3*rowsum - 3*colsum + total
    tot=R.zero(); rows=[R.zero()]*3; cols=[R.zero()]*3
    for i in range(3):
        for j in range(3):
            tot=R.add(tot,M[i][j]); rows[i]=R.add(rows[i],M[i][j]); cols[j]=R.add(cols[j],M[i][j])
    m9=[[R.add(R.sub(R.sub(R.smul((9,0),M[i][j]),R.smul((3,0),rows[i])),R.smul((3,0),cols[j])),tot) for j in range(3)] for i in range(3)]
    vm=[[R.val(m9[i][j]) for j in range(3)] for i in range(3)]
    B=R.zero()
    for i in range(3):
        for j in range(3):
            if i*j: B=R.add(B,R.smul((i*j,0),m9[i][j]))
    print(pp,'v(9 m_ij)',vm,'v(9 B)',R.val(B),'v(A11)',out['vA'][1][1],'v(A12)',out['vA'][1][2],'v(A22)',out['vA'][2][2],'v(rowsums)',[R.val(r) for r in rows],'v(colsums)',[R.val(c) for c in cols],flush=True)
