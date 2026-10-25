"""New cubic tensor class and full connection-partner algebra, batch 098."""

import importlib.util
import json
from pathlib import Path

import numpy as np
import sympy as sp

from binary_fermion_frame_basis import cc, column, cross_block, cross_matrix, gamma_matrix, tensor_basis

BASE = Path(__file__).resolve().parent


def comm(a, b):
    return a @ b - b @ a


def cubic_basis(b, gamma):
    h, v = b[8], b[:8]
    eye = np.eye(16, dtype=np.int64)
    ie = np.eye(3, dtype=np.int64)
    ge = gamma[8]
    a = int(h @ h)
    q = sum(np.outer(x, x) for x in v)
    t = int(np.trace(q))
    scalar_vector = [('h_a', h*a), ('h_t', h*t), ('Qh', q@h)]
    vector_vector = [('v_a', v*a), ('h_hv', np.array([h*int(h@x) for x in v])),
                     ('v_t', v*t), ('Qv', np.array([q@x for x in v]))]
    label, output = [], []

    def add(name, matrix):
        label.append(name)
        output.append(matrix)

    def sym(x, y):
        return np.outer(x, y) + np.outer(y, x)

    for spin_name, spin in [('I', eye), ('e', ge)]:
        for name, x in scalar_vector:
            add(f'child_E_{name}_{spin_name}', cc(np.kron(cross_matrix(x), spin)))
    for name, vectors in vector_vector:
        add(f'child_E_{name}_i', cc(sum(np.kron(cross_matrix(x), gamma[i])
                                               for i, x in enumerate(vectors))))
    add('child_S_h_hcrossv_ei', cc(sum(np.kron(sym(h, np.cross(h, v[i])), ge@gamma[i])
                                      for i in range(8))))
    add('child_S_v_vcrossv_ei', cc(sum(np.kron(sym(v[j], np.cross(v[j], v[i])), ge@gamma[i])
                                      for i in range(8) for j in range(8))))
    for spin_name, leading in [('ij', eye), ('eij', ge)]:
        add(f'child_trace_det_hvv_{spin_name}', cc(sum(
            np.kron(int(h@np.cross(v[i],v[j]))*ie, leading@gamma[i]@gamma[j])
            for i in range(8) for j in range(i+1,8))))
        add(f'child_S_h_vcrossv_{spin_name}', cc(sum(
            np.kron(sym(h,np.cross(v[i],v[j])), leading@gamma[i]@gamma[j])
            for i in range(8) for j in range(i+1,8))))
    add('child_trace_det_vvv_ijk', cc(sum(
        np.kron(int(v[i]@np.cross(v[j],v[k]))*ie, gamma[i]@gamma[j]@gamma[k])
        for i in range(8) for j in range(i+1,8) for k in range(j+1,8))))

    for spin_name, spin in [('I',eye), ('e',ge)]:
        for name, x in scalar_vector:
            add(f'cross_{name}_{spin_name}',cross_block(column(x,spin)))
    for spin_name, leading in [('i',eye), ('ei',ge)]:
        for name, vectors in vector_vector:
            add(f'cross_{name}_{spin_name}',cross_block(sum(column(x,leading@gamma[i])
                                                         for i,x in enumerate(vectors))))
    for spin_name, leading in [('ij',eye), ('eij',ge)]:
        add(f'cross_v_hv_{spin_name}',cross_block(sum(
            column(v[i]*int(h@v[j])-v[j]*int(h@v[i]),leading@gamma[i]@gamma[j])
            for i in range(8) for j in range(i+1,8))))

    for spin_name, leading in [('ij',eye), ('eij',ge)]:
        m=np.zeros((64,64),dtype=np.int64)
        m[48:,48:]=sum(int(h@np.cross(v[i],v[j]))*leading@gamma[i]@gamma[j]
                       for i in range(8) for j in range(i+1,8))
        add(f'center_det_hvv_{spin_name}',m)
    m=np.zeros((64,64),dtype=np.int64)
    m[48:,48:]=sum(int(v[i]@np.cross(v[j],v[k]))*gamma[i]@gamma[j]@gamma[k]
                   for i in range(8) for j in range(i+1,8) for k in range(j+1,8))
    add('center_det_vvv_ijk',m)
    return label,np.array(output)


def sample_data(b,p,gamma,connection,coefficient):
    d,_,quadratic=tensor_basis(b,gamma)
    conn_labels,conn=connection.basis(b,p,gamma)
    act=sum((coefficient[label]*sp.Matrix(m.tolist()) for label,m in zip(conn_labels,conn)),sp.zeros(64))
    h,u=b[8],p[8]
    dh=cc(np.kron(cross_matrix(h),gamma[8])); dv=d-dh
    du=cc(np.kron(cross_matrix(u),gamma[8]))
    dw=cc(sum(np.kron(cross_matrix(p[i]),gamma[i]) for i in range(8)))
    cf=sp.Matrix((-comm(dh+3*dv,du)+comm(3*dh+dv,dw)).tolist())/8
    le=np.cross(h,u); lp=sum(np.cross(b[i],p[i]) for i in range(8))
    gauss=sp.Matrix(cc(np.kron(cross_matrix(9*le-lp),np.eye(16,dtype=np.int64))).tolist())/8
    _,_,pplus=tensor_basis(b+p,gamma)
    _,_,pminus=tensor_basis(b-p,gamma)
    gradient=sp.Matrix((2*(pplus[0]-pminus[0])-(pplus[1]-pminus[1])).tolist())/16
    assert act-cf-gauss-gradient==sp.zeros(64)

    # All cubic partners are expressed after dividing by the common s sqrt(2).
    qmat=sp.Matrix((dh-dv).tolist())/8
    ds=sp.Matrix(d.tolist())
    g2=sp.Matrix((2*quadratic[0]-quadratic[1]).tolist())/8
    assert g2==-sp.Matrix(comm(dh,dv).tolist())/8
    q=sum(np.outer(x,x) for x in b[:8]); a=int(h@h); t=int(np.trace(q))
    g=np.zeros((9,3),dtype=object)
    g[8]=[-int(x)*a+sp.Rational(7,4)*int(x)*t-sp.Rational(1,4)*int(y)
          for x,y in zip(h,q@h)]
    for i in range(8):
        g[i]=[int(x)*(sp.Rational(3,2)*a-sp.Rational(3,8)*t) for x in b[i]]
    total_q=sum(np.outer(x,x) for x in b)
    total_t=int(np.trace(total_q))
    grad_u=np.array([2*(total_t*x-total_q@x) for x in b])

    def d_of(vectors):
        result=sp.zeros(64)
        for i in range(9):
            for c in range(3):
                e=np.eye(3,dtype=np.int64)[c]
                result+=vectors[i,c]*sp.Matrix(cc(np.kron(cross_matrix(e),gamma[i])).tolist())
        return result

    weighted=sp.Matrix(grad_u.tolist())
    for i in range(9):
        for c in range(3):
            weighted[i,c]*=sp.Rational(1 if i==8 else -1,8)
    d_weighted=d_of(np.array(weighted.tolist(),dtype=object))
    comm_nested=ds*(ds*qmat-qmat*ds)-(ds*qmat-qmat*ds)*ds
    cubic_target=-d_of(g)-d_weighted/2+comm_nested+g2*ds-ds*g2

    bq=int(h@q@h); cq=int(np.trace(q@q)); dq=int(h@q@q@h)
    scalar=-sum(g[i,c]*int(grad_u[i,c]) for i in range(9) for c in range(3))
    scalar_formula=(-a*a*t-sp.Rational(23,4)*a*t*t+a*bq+3*a*cq
                    +sp.Rational(13,4)*t*bq-sp.Rational(1,2)*dq
                    +sp.Rational(3,4)*t*t*t-sp.Rational(3,4)*t*cq)
    assert sp.expand(scalar-scalar_formula)==0
    return [comm(a,d) for a in quadratic],cubic_target


def main():
    gamma=gamma_matrix()
    rng=np.random.default_rng(9836)
    samples=[(rng.integers(-2,3,(9,3),dtype=np.int64),
              rng.integers(-2,3,(9,3),dtype=np.int64)) for _ in range(2)]
    spec=importlib.util.spec_from_file_location('connection_basis',BASE/'binary-linear-connection-basis.py')
    connection=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(connection)
    actual=json.loads((BASE/'binary-mixed-child-connection.json').read_text())
    coefficient={r['basis']:sp.Rational(r['total']) for r in actual['coefficient']}
    coefficient.update({k:sp.Rational(v) for k,v in actual['inherited_coefficients_not_rerun'].items()})
    cubic_samples=[]
    data=[]
    for b,p in samples:
        labels,cubic=cubic_basis(b,gamma)
        assert len(labels)==36
        assert np.array_equal(cubic.transpose(0,2,1),-cubic)
        cubic_samples.append(cubic)
        data.append(sample_data(b,p,gamma,connection,coefficient))
    gram=sp.zeros(36)
    for cubic in cubic_samples:
        flat=cubic.reshape((36,-1))
        gram+=sp.Matrix((flat@flat.T).tolist())
    assert gram.rank()==36
    inverse=gram.inv()

    def expand(matrices):
        vector=sp.zeros(36,1)
        sources=[]
        for cubic,matrix in zip(cubic_samples,matrices):
            m=sp.Matrix(matrix.tolist()) if isinstance(matrix,np.ndarray) else matrix
            sources.append(m)
            vector+=sp.Matrix([sum(int(cubic[k,i,j])*m[i,j] for i in range(64)
                                   for j in range(64) if cubic[k,i,j]) for k in range(36)])
        c=inverse*vector
        for cubic,m in zip(cubic_samples,sources):
            residual=m-sum((c[k]*sp.Matrix(cubic[k].tolist()) for k in range(36)),sp.zeros(64))
            assert residual==sp.zeros(64)
        return c

    maps=sp.Matrix.hstack(*[expand([entry[0][j] for entry in data]) for j in range(8)])
    assert maps.rank()==7
    assert maps[:,7]==sp.zeros(36,1)
    target=expand([entry[1] for entry in data])
    result={'status':'PASS','cubic_basis_dimension':36,'block_dimension':[17,16,3],
            'sample_count':2,
            'quadratic_frame_commutator_rank':7,'kernel':'P7 (center block)',
            'full_connection_comparison_residual':0,
            'quadratic_removing_frame':'(2 P0 - P1)/8',
            'cubic_basis_label':labels,
            'frame_commutator_map':[[str(maps[i,j]) for j in range(8)] for i in range(36)],
            'required_cubic_multiplier':[{ 'basis':label,'coefficient':str(c)}
                                          for label,c in zip(labels,target) if c],
            'scalar_sextic':'-a^2 t -23 a t^2/4 +a b +3 a c +13 t b/4 -d/2 +3 t^3/4 -3 t c/4',
            'scope':'Exact consequence of computed connection and known metric/quartic; static physical coefficients remain uncomputed.'}
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k not in ['cubic_basis_label','frame_commutator_map']},indent=2))


if __name__=='__main__':
    main()
