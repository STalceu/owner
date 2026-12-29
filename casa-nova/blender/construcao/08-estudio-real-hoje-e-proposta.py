# Estudio real, pelas fotos e pela trena (revisoes 93 a 98, 29/12/2026)
# Registro dos dois blocos de texto que estao dentro do casa-nova.blend:
#   LIB2  -> fim da CASA_lib (moveis, materiais, estudio(), planta(), so_luz())
#   BUILD -> ES_build (tabela MED no topo e constroi_estudio())

LIB2 = r'''
# ==== LIB2: estudio real (29/12) ====

import random
# ---------- referenciais e malhas com transformacao ----------
def fr2(o=(0.0,0.0,0.0), ang=0.0):
    c,s=math.cos(math.radians(ang)),math.sin(math.radians(ang))
    def f(p): return (o[0]+p[0]*c-p[1]*s, o[1]+p[0]*s+p[1]*c, o[2]+p[2])
    return f
def frm(Mx):
    def f(p):
        q=Mx@Vector(p); return (q[0],q[1],q[2])
    return f
def malha(nome,vs,fs,m,col,fr=None,bevel=None,suave=False):
    if fr: vs=[fr(v) for v in vs]
    return obj(nome,vs,fs,m,col,bevel=bevel,suave=suave)
_CX=[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)]
def cxr(nome,x0,x1,y0,y1,z0,z1,m,col,fr=None,bv=(0.002,2)):
    vs=[(x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0),(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)]
    return malha(nome,vs,list(_CX),m,col,fr,bevel=bv)
def tronco(nome,b,t,z0,z1,m,col,fr=None,bv=(0.004,2)):
    vs=[(b[0],b[2],z0),(b[1],b[2],z0),(b[1],b[3],z0),(b[0],b[3],z0),(t[0],t[2],z1),(t[1],t[2],z1),(t[1],t[3],z1),(t[0],t[3],z1)]
    return malha(nome,vs,list(_CX),m,col,fr,bevel=bv)
def tubor(nome,A,B,r,m,col,fr=None,segs=12,tampa=True):
    if fr: A=fr(A); B=fr(B)
    return tubo(nome,A,B,r,m,col,segs=segs,tampa=tampa)
def tubocr(nome,pts,r,m,col,fr=None,segs=8):
    if fr: pts=[fr(p) for p in pts]
    return tubo_c(nome,pts,r,m,col,segs=segs)
def tornor(nome,c,perfil,m,col,fr=None,segs=24):
    q=fr((c[0],c[1],0.0)) if fr else (c[0],c[1],0.0)
    return torno(nome,(q[0],q[1]),[(r,z+q[2]) for (r,z) in perfil],m,col,segs=segs)
def sqr(nome,c,dims,e1,e2,m,col,fr=None,nu=32,nv=16):
    def f(w,e): return math.copysign(abs(w)**e,w)
    vs=[]; fs=[]
    for j in range(1,nv):
        v=-math.pi/2+math.pi*j/nv
        cv=f(math.cos(v),e1); sv=f(math.sin(v),e1)
        for i in range(nu):
            u=2*math.pi*i/nu
            vs.append((c[0]+dims[0]*cv*f(math.cos(u),e2), c[1]+dims[1]*cv*f(math.sin(u),e2), c[2]+dims[2]*sv))
    b=len(vs); vs.append((c[0],c[1],c[2]-dims[2])); vs.append((c[0],c[1],c[2]+dims[2]))
    for j in range(nv-2):
        for i in range(nu):
            a=j*nu+i; a2=j*nu+(i+1)%nu
            fs.append((a,a2,a2+nu,a+nu))
    top=(nv-2)*nu
    for i in range(nu):
        fs.append((b,(i+1)%nu,i)); fs.append((b+1,top+i,top+(i+1)%nu))
    return malha(nome,vs,fs,m,col,fr,suave=True)
def painel_curvo(nome,w,h,z0,recl,raio,esp,m,col,fr=None,ybase=0.0,nu=14,nv=10):
    vs=[]; fs=[]; rr=math.radians(recl)
    for side in (0,1):
        for j in range(nv+1):
            tv=j/nv; z=z0+h*tv*math.cos(rr); yb=ybase-h*tv*math.sin(rr)
            kx=1.0-0.12*(abs(2*tv-1)**4)
            for i in range(nu+1):
                xx=w*(i/nu-0.5)*kx
                yy=yb+(raio-math.sqrt(max(raio*raio-xx*xx,1e-9)))-(esp if side else 0.0)
                vs.append((xx,yy,z))
    n1=(nu+1)*(nv+1)
    for j in range(nv):
        for i in range(nu):
            a=j*(nu+1)+i
            fs.append((a,a+1,a+nu+2,a+nu+1)); fs.append((n1+a,n1+a+nu+1,n1+a+nu+2,n1+a+1))
    for i in range(nu):
        a=i; b=nv*(nu+1)+i
        fs.append((a,n1+a,n1+a+1,a+1)); fs.append((b,b+1,n1+b+1,n1+b))
    for j in range(nv):
        a=j*(nu+1); b=a+nu
        fs.append((a,a+nu+1,n1+a+nu+1,n1+a)); fs.append((b,n1+b,n1+b+nu+1,b+nu+1))
    return malha(nome,vs,fs,m,col,fr,suave=True)
# ---------- materiais novos ----------
def _mn(nt,op,a=None,b=None):
    n=nt.nodes.new('ShaderNodeMath'); n.operation=op
    for i,v in enumerate((a,b)):
        if v is None: continue
        if isinstance(v,(int,float)): n.inputs[i].default_value=v
        else: nt.links.new(v,n.inputs[i])
    return n.outputs[0]
def mat_piso45(nome,lado,x0,y0,c_base,c_veio,c_rej,rmin=0.16,rmax=0.36,junta_l=0.007,novo=True):
    m,nt,bb=_base(nome,novo)
    if nt is None: return m
    mn=lambda op,a=None,b=None: _mn(nt,op,a,b)
    geo=nt.nodes.new('ShaderNodeNewGeometry'); sep=nt.nodes.new('ShaderNodeSeparateXYZ')
    nt.links.new(geo.outputs['Position'],sep.inputs[0])
    dx=mn('SUBTRACT',sep.outputs['X'],x0); dy=mn('SUBTRACT',sep.outputs['Y'],y0)
    k=1.0/(lado*math.sqrt(2.0))
    ua=mn('MULTIPLY',mn('ADD',dx,dy),k); ub=mn('MULTIPLY',mn('SUBTRACT',dy,dx),k)
    def junta(u):
        r=nt.nodes.new('ShaderNodeValToRGB'); nt.links.new(mn('FRACT',u),r.inputs[0])
        e=r.color_ramp.elements
        e[0].position=0.0; e[0].color=(0,0,0,1)
        e[1].position=junta_l; e[1].color=(1,1,1,1)
        r.color_ramp.elements.new(1.0-junta_l).color=(1,1,1,1)
        r.color_ramp.elements.new(1.0).color=(0,0,0,1)
        return r.outputs[0]
    jt=mn('MULTIPLY',junta(ua),junta(ub))
    hsh=mn('ADD',mn('MULTIPLY',mn('FLOOR',ua),12.9898),mn('MULTIPLY',mn('FLOOR',ub),78.233))
    rnd=mn('FRACT',mn('MULTIPLY',mn('SINE',hsh),43758.5453))
    cmb=nt.nodes.new('ShaderNodeCombineXYZ')
    nt.links.new(mn('ADD',mn('FRACT',ua),mn('MULTIPLY',rnd,37.0)),cmb.inputs[0])
    nt.links.new(mn('ADD',mn('FRACT',ub),mn('MULTIPLY',rnd,91.0)),cmb.inputs[1])
    nz=nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=4.6; nz.inputs['Detail'].default_value=9.0
    nz.inputs['Roughness'].default_value=0.62; nz.inputs['Distortion'].default_value=1.9
    nt.links.new(cmb.outputs[0],nz.inputs['Vector'])
    rm=nt.nodes.new('ShaderNodeValToRGB'); nt.links.new(nz.outputs[0],rm.inputs[0])
    el=rm.color_ramp.elements
    el[0].position=0.30; el[0].color=(c_veio[0],c_veio[1],c_veio[2],1)
    el[1].position=0.50; el[1].color=(c_base[0],c_base[1],c_base[2],1)
    mx=nt.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'
    mx.inputs[6].default_value=(c_rej[0],c_rej[1],c_rej[2],1)
    nt.links.new(jt,mx.inputs[0]); nt.links.new(rm.outputs[0],mx.inputs[7])
    nt.links.new(mx.outputs[2],bb.inputs['Base Color'])
    mr=nt.nodes.new('ShaderNodeMapRange'); mr.inputs['To Min'].default_value=rmin; mr.inputs['To Max'].default_value=rmax
    nt.links.new(nz.outputs[0],mr.inputs[0])
    rg=mn('ADD',mn('MULTIPLY',mr.outputs[0],jt),mn('MULTIPLY',mn('SUBTRACT',1.0,jt),0.85))
    nt.links.new(rg,bb.inputs['Roughness'])
    bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=0.25; bp.inputs['Distance'].default_value=0.001
    nt.links.new(jt,bp.inputs['Height']); nt.links.new(bp.outputs['Normal'],bb.inputs['Normal'])
    m.diffuse_color=(c_base[0],c_base[1],c_base[2],1)
    return m
def mat_circulos(nome,base=(0.115,0.115,0.12),claro=(0.20,0.20,0.205),ponto=(0.80,0.79,0.76),cel=0.20,novo=True):
    # tecido cinza mesclado com circulos de pontos brancos (cortina da janela lateral). padrao no plano YZ
    m,nt,b=_base(nome,novo)
    if nt is None: return m
    mn=lambda op,a=None,bb_=None: _mn(nt,op,a,bb_)
    geo=nt.nodes.new('ShaderNodeNewGeometry'); sep=nt.nodes.new('ShaderNodeSeparateXYZ')
    nt.links.new(geo.outputs['Position'],sep.inputs[0])
    sc=1.0/cel
    cmb=nt.nodes.new('ShaderNodeCombineXYZ')
    nt.links.new(mn('MULTIPLY',sep.outputs['Y'],sc),cmb.inputs[0]); nt.links.new(mn('MULTIPLY',sep.outputs['Z'],sc),cmb.inputs[1])
    vo=nt.nodes.new('ShaderNodeTexVoronoi'); vo.voronoi_dimensions='2D'; vo.feature='F1'
    vo.inputs['Scale'].default_value=1.0
    try: vo.inputs['Randomness'].default_value=0.85
    except Exception: pass
    nt.links.new(cmb.outputs[0],vo.inputs['Vector'])
    sb=nt.nodes.new('ShaderNodeVectorMath'); sb.operation='SUBTRACT'
    nt.links.new(cmb.outputs[0],sb.inputs[0]); nt.links.new(vo.outputs['Position'],sb.inputs[1])
    s2=nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(sb.outputs[0],s2.inputs[0])
    d=mn('SQRT',mn('ADD',mn('MULTIPLY',s2.outputs['X'],s2.outputs['X']),mn('MULTIPLY',s2.outputs['Y'],s2.outputs['Y'])))
    an=mn('ARCTAN2',s2.outputs['Y'],s2.outputs['X'])
    dr=0.052; sp=0.036
    kk=mn('FLOOR',mn('ADD',mn('DIVIDE',d,dr),0.5))
    rk=mn('MULTIPLY',kk,dr)
    anel=mn('LESS_THAN',mn('ABSOLUTE',mn('SUBTRACT',d,rk)),0.013)
    nd=mn('MAXIMUM',mn('FLOOR',mn('DIVIDE',mn('MULTIPLY',rk,6.2832),sp)),1.0)
    fa=mn('FRACT',mn('MULTIPLY',mn('DIVIDE',mn('ADD',an,3.14159),6.2832),nd))
    arco=mn('MULTIPLY',mn('ABSOLUTE',mn('SUBTRACT',fa,0.5)),mn('DIVIDE',mn('MULTIPLY',rk,6.2832),nd))
    pto=mn('LESS_THAN',arco,0.012)
    sp2=nt.nodes.new('ShaderNodeSeparateColor'); nt.links.new(vo.outputs['Color'],sp2.inputs[0])
    kmax=mn('ADD',3.0,mn('FLOOR',mn('MULTIPLY',sp2.outputs[0],4.0)))
    dentro=mn('MULTIPLY',mn('GREATER_THAN',kk,0.5),mn('LESS_THAN',kk,mn('ADD',kmax,0.5)))
    existe=mn('GREATER_THAN',sp2.outputs[1],0.28)
    msk=mn('MULTIPLY',mn('MULTIPLY',anel,pto),mn('MULTIPLY',dentro,existe))
    cm2=nt.nodes.new('ShaderNodeCombineXYZ')
    nt.links.new(mn('MULTIPLY',sep.outputs['Y'],6.0),cm2.inputs[0]); nt.links.new(mn('MULTIPLY',sep.outputs['Z'],260.0),cm2.inputs[1])
    nt.links.new(mn('MULTIPLY',sep.outputs['X'],6.0),cm2.inputs[2])
    nz=nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=1.0; nz.inputs['Detail'].default_value=3.0
    nt.links.new(cm2.outputs[0],nz.inputs['Vector'])
    m1=nt.nodes.new('ShaderNodeMix'); m1.data_type='RGBA'
    m1.inputs[6].default_value=(base[0],base[1],base[2],1); m1.inputs[7].default_value=(claro[0],claro[1],claro[2],1)
    nt.links.new(nz.outputs[0],m1.inputs[0])
    m2=nt.nodes.new('ShaderNodeMix'); m2.data_type='RGBA'
    m2.inputs[7].default_value=(ponto[0],ponto[1],ponto[2],1)
    nt.links.new(msk,m2.inputs[0]); nt.links.new(m1.outputs[2],m2.inputs[6])
    nt.links.new(m2.outputs[2],b.inputs['Base Color'])
    b.inputs['Roughness'].default_value=0.92
    for k_,v_ in (('Sheen Weight',0.35),('Sheen Roughness',0.5)):
        if k_ in b.inputs: b.inputs[k_].default_value=v_
    bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=0.25; bp.inputs['Distance'].default_value=0.0006
    nt.links.new(nz.outputs[0],bp.inputs['Height']); nt.links.new(bp.outputs['Normal'],b.inputs['Normal'])
    m.diffuse_color=(base[0]*1.6,base[1]*1.6,base[2]*1.6,1)
    return m
def mat_felpudo(nome,cor,novo=True):
    m,nt,b=_base(nome,novo)
    if nt is None: return m
    n1=nt.nodes.new('ShaderNodeTexNoise'); n1.inputs['Scale'].default_value=420.0; n1.inputs['Detail'].default_value=2.0
    n2=nt.nodes.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=38.0; n2.inputs['Detail'].default_value=4.0
    mx=nt.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'
    mx.inputs[6].default_value=(cor[0]*0.55,cor[1]*0.55,cor[2]*0.55,1); mx.inputs[7].default_value=(cor[0]*1.45,cor[1]*1.45,cor[2]*1.45,1)
    nt.links.new(n1.outputs[0],mx.inputs[0]); nt.links.new(mx.outputs[2],b.inputs['Base Color'])
    b.inputs['Roughness'].default_value=0.97
    for k_,v_ in (('Sheen Weight',0.9),('Sheen Roughness',0.55)):
        if k_ in b.inputs: b.inputs[k_].default_value=v_
    ad=_mn(nt,'ADD',n1.outputs[0],_mn(nt,'MULTIPLY',n2.outputs[0],0.6))
    bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=1.0; bp.inputs['Distance'].default_value=0.012
    nt.links.new(ad,bp.inputs['Height']); nt.links.new(bp.outputs['Normal'],b.inputs['Normal'])
    m.diffuse_color=(cor[0],cor[1],cor[2],1)
    return m
def mat_get(nome,fn):
    m=D.materials.get(nome)
    return m if m is not None else fn()
# ---------- estados e apoio de render do estudio ----------
def estudio(estado='proposta'):
    pr=(estado=='proposta')
    for o in D.objects:
        if o.name.startswith('EH_'): o.hide_render=pr; o.hide_viewport=pr
        elif o.name.startswith('EP_'): o.hide_render=(not pr); o.hide_viewport=(not pr)
    return estado
def so_luz(pre):
    for o in D.objects:
        if o.type=='LIGHT': o.hide_render=not o.name.startswith(pre)
def tampa(visivel):
    c=D.collections.get('ES_tampa')
    if c:
        for o in c.objects: o.visible_camera=visivel
def planta(on=True):
    # vista de cima: tira teto e viga do render (a luz entra por cima) e acende a luz de prancheta
    c=D.collections.get('ES_tampa')
    if c:
        for o in c.objects: o.hide_render=on
    l=D.objects.get('LGT_est_prancheta')
    if l: l.hide_render=not on
    for n in ('LGT_est_ent_rebote','LGT_est_fun_rebote'):
        o=D.objects.get(n)
        if o: o.hide_render=on
    o=D.objects.get('LGT_est_sol')
    if o: o.data.energy=1.6 if on else 4.2
def tapete_pelo(nome,x0,x1,y0,y1,h,m,col,passo=0.0085,seed=4):
    rnd=random.Random(seed); nx=int((x1-x0)/passo); ny=int((y1-y0)/passo); vs=[]; fs=[]
    for j in range(ny+1):
        for i in range(nx+1):
            borda=(i in (0,nx) or j in (0,ny))
            k=0.55 if borda else 1.0
            onda=0.10*math.sin(i*0.061+1.3*math.sin(j*0.043))+0.08*math.sin(j*0.083)
            vs.append((x0+(x1-x0)*i/nx+rnd.uniform(-k,k)*0.007,y0+(y1-y0)*j/ny+rnd.uniform(-k,k)*0.007,0.003 if borda else h*(0.62+onda+rnd.uniform(0.0,0.42))))
    for j in range(ny):
        for i in range(nx):
            a=j*(nx+1)+i; fs.append((a,a+1,a+nx+2,a+nx+1))
    return obj(nome,vs,fs,m,col,suave=True)
def limpa_nouveau():
    try: estado('atual')
    except Exception: pass
    n=0
    for o in list(D.objects):
        if o.name.startswith(('SNV_','QTN_','NVA_','NVC_','NVE_','NVL_','NVM_','NVP_')) or o.name in ('CAM_est_nv','CAM_qrt_nv'):
            apaga(o.name); n+=1
    return n

'''

BUILD = r'''

# Estudio real, pelas fotos de 29/12 (ladrilho de ~36 cm como regua) + medidas de trena do Alceu.
# Origem: canto da parede da porta com a parede esquerda (olhando da porta pro fundo). x = largura, y = profundidade.
MED=dict(W=2.88,L=5.10,Y1=2.75,PL=0.28,PPL=0.20,PPR=0.25,HE=3.15,HB=2.74,HV=2.40,TE=0.15,
         PX0=0.07,PX1=0.67,PH=2.10, JX0=0.76,JX1=1.94,JZ0=1.12,JZ1=2.44, AX0=2.15,AX1=2.70,AZ0=2.08,AZ1=2.46,
         BD0=0.23,BD1=0.85,BH=1.84, LY0=1.05,LY1=2.05,LZ0=1.36,LZ1=2.66, LADO=0.362)

def movel_mesa(pre,fr,col,m_aco,m_tampo):
    Lm,Pm,Hm,t=1.20,0.50,0.75,0.025
    cxr(pre+'_tampo',0.0,Pm,0.0,Lm,Hm-0.018,Hm,m_tampo,col,fr,(0.0025,2))
    k=0
    for x in (0.012,Pm-0.012-t):
        for y in (0.012,Lm-0.012-t):
            cxr('%s_pe_%d'%(pre,k),x,x+t,y,y+t,0.0,Hm-0.018,m_aco,col,fr,(0.002,2)); k+=1
    for i,y in enumerate((0.012,Lm-0.012-t)):
        cxr('%s_trav_s%d'%(pre,i),0.012+t,Pm-0.012-t,y,y+t,Hm-0.018-t,Hm-0.018,m_aco,col,fr,(0.002,2))
        cxr('%s_trav_i%d'%(pre,i),0.012+t,Pm-0.012-t,y,y+t,0.10,0.10+t,m_aco,col,fr,(0.002,2))
    for i,x in enumerate((0.012,Pm-0.012-t)):
        cxr('%s_long_s%d'%(pre,i),x,x+t,0.012+t,Lm-0.012-t,Hm-0.018-t,Hm-0.018,m_aco,col,fr,(0.002,2))
    cxr(pre+'_long_i',0.012,0.012+t,0.012+t,Lm-0.012-t,0.10,0.10+t,m_aco,col,fr,(0.002,2))

def obj_monitor(pre,fr,col,m_pl,m_tela):
    cxr(pre+'_base',-0.09,0.09,-0.12,0.12,0.0,0.012,m_pl,col,fr,(0.004,2))
    cxr(pre+'_haste',-0.040,-0.018,-0.028,0.028,0.012,0.31,m_pl,col,fr,(0.003,2))
    cxr(pre+'_corpo',-0.018,0.010,-0.272,0.272,0.125,0.455,m_pl,col,fr,(0.004,2))
    cxr(pre+'_tela',0.010,0.0112,-0.264,0.264,0.142,0.447,m_tela,col,fr,None)
    cxr(pre+'_webcam',-0.014,0.020,-0.04,0.04,0.457,0.486,m_pl,col,fr,(0.004,2))

def obj_caixa_som(pre,fr,col,m_pl,m_cone):
    cxr(pre+'_corpo',-0.065,0.065,-0.055,0.055,0.0,0.19,m_pl,col,fr,(0.005,2))
    tubor(pre+'_w',(0.065,0.0,0.07),(0.068,0.0,0.07),0.040,m_cone,col,fr,segs=20)
    tubor(pre+'_t',(0.065,0.0,0.145),(0.068,0.0,0.145),0.018,m_cone,col,fr,segs=16)

def obj_torre(pre,fr,col,m_pl,m_det):
    cxr(pre+'_corpo',0.0,0.44,0.0,0.20,0.012,0.44,m_pl,col,fr,(0.004,2))
    cxr(pre+'_frente',0.44,0.452,0.004,0.196,0.016,0.436,m_det,col,fr,(0.003,2))
    for k,(x,y) in enumerate(((0.03,0.02),(0.03,0.16),(0.38,0.02),(0.38,0.16))):
        cxr('%s_pe_%d'%(pre,k),x,x+0.03,y,y+0.02,0.0,0.012,m_det,col,fr,(0.002,1))

def movel_cadeira(pre,fr,col,m_tela,m_pl,m_tec,m_cr):
    for k in range(5):
        a=math.radians(90+72*k); c,s=math.cos(a),math.sin(a)
        f2=fr2((0.0,0.0,0.0),90+72*k)
        ff=(lambda p,f2=f2: fr(f2(p)))
        tronco('%s_braco_%d'%(pre,k),(0.04,0.31,-0.022,0.022),(0.04,0.31,-0.016,0.016),0.060,0.085,m_pl,col,ff,(0.004,2))
        tubor('%s_rod_%da'%(pre,k),(0.31,-0.030,0.028),(0.31,-0.006,0.028),0.028,m_pl,col,ff,segs=14)
        tubor('%s_rod_%db'%(pre,k),(0.31,0.006,0.028),(0.31,0.030,0.028),0.028,m_pl,col,ff,segs=14)
        tubor('%s_eixo_%d'%(pre,k),(0.31,0.0,0.03),(0.31,0.0,0.075),0.008,m_pl,col,ff,segs=8)
    tornor(pre+'_cubo',(0.0,0.0),[(0.05,0.055),(0.055,0.065),(0.055,0.095),(0.035,0.11),(0.03,0.20),(0.03,0.26)],m_pl,col,fr,segs=20)
    tubor(pre+'_gas',(0.0,0.0,0.24),(0.0,0.0,0.43),0.021,m_cr,col,fr,segs=14)
    cxr(pre+'_mec',-0.10,0.10,-0.12,0.10,0.42,0.455,m_pl,col,fr,(0.006,2))
    sqr(pre+'_assento',(0.0,0.02,0.495),(0.255,0.245,0.045),0.55,0.45,m_tec,col,fr,nu=36,nv=14)
    # encosto: moldura + tela
    painel_curvo(pre+'_encosto',0.47,0.56,0.62,9.0,0.62,0.012,m_tela,col,fr,ybase=-0.235)
    rr=math.radians(9.0)
    def pe(x,tv):
        return (x,-0.235-0.56*tv*math.sin(rr)+(0.62-math.sqrt(0.62*0.62-x*x))+0.004,0.62+0.56*tv*math.cos(rr))
    cont=[pe(-0.235,0.0),pe(-0.235,0.5),pe(-0.215,1.0),pe(0.0,1.0),pe(0.215,1.0),pe(0.235,0.5),pe(0.235,0.0),pe(0.0,0.0),pe(-0.235,0.0)]
    tubocr(pre+'_moldura',cont,0.011,m_pl,col,fr,segs=8)
    tubocr(pre+'_espinha',[(0.0,-0.10,0.44),(0.0,-0.24,0.47),(0.0,-0.285,0.62),(0.0,-0.31,0.90),(0.0,-0.355,1.16)],0.016,m_pl,col,fr,segs=8)
    painel_curvo(pre+'_cabeca',0.26,0.13,1.13,6.0,0.34,0.03,m_tec,col,fr,ybase=-0.335,nu=10,nv=5)
    for k,sx in enumerate((-1.0,1.0)):
        x=0.29*sx
        tubocr('%s_ap_%d'%(pre,k),[(0.12*sx,-0.02,0.44),(0.27*sx,-0.02,0.45),(x,-0.02,0.50),(x,-0.02,0.665)],0.014,m_pl,col,fr,segs=8)
        sqr('%s_apoio_%d'%(pre,k),(x,0.02,0.685),(0.042,0.125,0.016),0.6,0.5,m_pl,col,fr,nu=20,nv=8)

def movel_armario(pre,fr,col,m_mdf,m_cr,adesivos=True):
    Wa,Pa,Ha=0.70,0.45,1.85
    cxr(pre+'_base',0.02,Wa-0.02,0.02,Pa-0.03,0.0,0.07,m_mdf,col,fr,(0.002,2))
    cxr(pre+'_corpo',0.0,Wa,0.0,Pa-0.018,0.07,Ha,m_mdf,col,fr,(0.002,2))
    for k,(a,b) in enumerate(((0.002,Wa/2-0.0015),(Wa/2+0.0015,Wa-0.002))):
        cxr('%s_porta_%d'%(pre,k),a,b,Pa-0.016,Pa,0.075,Ha-0.003,m_mdf,col,fr,(0.002,2))
    for k,x in enumerate((Wa/2-0.035,Wa/2+0.035)):
        tubor('%s_pux_%d'%(pre,k),(x,Pa+0.028,0.86),(x,Pa+0.028,1.02),0.006,m_cr,col,fr,segs=12)
        for j,z in enumerate((0.875,1.005)):
            tubor('%s_pux_%d_s%d'%(pre,k,j),(x,Pa,z),(x,Pa+0.028,z),0.004,m_cr,col,fr,segs=8)
    if adesivos:
        ad=[((0.12,0.18,1.30,1.335),(0.42,0.05,0.04)),((0.125,0.175,1.43,1.50),(0.05,0.045,0.03)),((0.13,0.17,1.56,1.63),(0.06,0.06,0.06))]
        for k,((a,b,z0,z1),cr) in enumerate(ad):
            cxr('%s_ades_%d'%(pre,k),a,b,Pa,Pa+0.0006,z0,z1,mat_s('ES2_adesivo_%d'%k,cr,0.45,var=0.0,novo=True),col,fr,None)

def movel_estante(pre,fr,col,m_aco):
    We,Pe,He,c,t=0.92,0.30,2.00,0.032,0.002
    for k,(x,y,sx,sy) in enumerate(((0.0,0.0,1,1),(We,0.0,-1,1),(0.0,Pe,1,-1),(We,Pe,-1,-1))):
        cxr('%s_col_%da'%(pre,k),x,x+sx*c,y,y+sy*t,0.0,He,m_aco,col,fr,(0.0006,1))
        cxr('%s_col_%db'%(pre,k),x,x+sx*t,y,y+sy*c,0.0,He,m_aco,col,fr,(0.0006,1))
    zs=[]
    for i in range(6):
        z=0.05+i*(He-0.05-0.032)/5.0; zs.append(z+0.032)
        cxr('%s_prat_%d'%(pre,i),t,We-t,t,Pe-t,z,z+0.032,m_aco,col,fr,(0.0015,2))
    return zs

def obj_caixa_org(pre,fr,col,m_cx,m_tp):
    tronco(pre+'_corpo',(0.015,0.405,0.012,0.268),(0.0,0.42,0.0,0.28),0.0,0.245,m_cx,col,fr,(0.006,3))
    cxr(pre+'_tampa',0.0,0.42,0.0,0.28,0.245,0.27,m_tp,col,fr,(0.006,3))
    for k,x in enumerate((-0.006,0.412)):
        cxr('%s_trava_%d'%(pre,k),x,x+0.014,0.10,0.18,0.205,0.255,m_tp,col,fr,(0.003,2))

def obj_livros(pre,fr,col,x0,x1,y0,z,seed,mats):
    rnd=random.Random(seed); x=x0; k=0
    while x<x1-0.012:
        e=rnd.uniform(0.014,0.040); h=rnd.uniform(0.185,0.255); p=rnd.uniform(0.125,0.185)
        if x+e>x1: break
        cxr('%s_%02d'%(pre,k),x,x+e-0.001,y0,y0+p,z,z+h,mats[rnd.randrange(len(mats))],col,fr,(0.0015,2))
        x+=e; k+=1
    return k

def obj_caixa_pap(pre,fr,col,w,d,h,m,abas=(100.0,120.0,75.0,95.0),e=0.004,rot=None):
    cxr(pre+'_fundo',0,w,0,d,0,e,m,col,fr,(0.001,1))
    cxr(pre+'_l0',0,w,0,e,e,h,m,col,fr,(0.001,1)); cxr(pre+'_l1',0,w,d-e,d,e,h,m,col,fr,(0.001,1))
    cxr(pre+'_l2',0,e,e,d-e,e,h,m,col,fr,(0.001,1)); cxr(pre+'_l3',w-e,w,e,d-e,e,h,m,col,fr,(0.001,1))
    def aba(nome,p0,p1,nrm,lar,ang):
        a=math.radians(ang); dx,dy=nrm[0]*math.sin(a)*lar,nrm[1]*math.sin(a)*lar; dz=math.cos(a)*lar
        tx,ty,tz=nrm[0]*e*math.cos(a),nrm[1]*e*math.cos(a),-e*math.sin(a)
        vs=[(p0[0],p0[1],h),(p1[0],p1[1],h),(p1[0]+dx,p1[1]+dy,h+dz),(p0[0]+dx,p0[1]+dy,h+dz)]
        vs+=[(v[0]+tx,v[1]+ty,v[2]+tz) for v in vs]
        malha(nome,vs,list(_CX),m,col,fr)
    aba(pre+'_a0',(0,0),(w,0),(0,-1),d*0.5,abas[0]); aba(pre+'_a1',(0,d),(w,d),(0,1),d*0.5,abas[1])
    aba(pre+'_a2',(0,0),(0,d),(-1,0),w*0.5,abas[2]); aba(pre+'_a3',(w,0),(w,d),(1,0),w*0.5,abas[3])
    if rot is not None:
        cxr(pre+'_rot',w*0.14,w*0.86,-0.0006,0.0,h*0.30,h*0.56,rot,col,fr,None)

def obj_pedestal(pre,fr,col,m_pt,m_cr,m_tela):
    for k in range(3):
        a=math.radians(90+120*k)
        tubor('%s_pe_%d'%(pre,k),(0,0,0.17),(0.31*math.cos(a),0.31*math.sin(a),0.012),0.009,m_pt,col,fr,segs=10)
    tubor(pre+'_tubo',(0,0,0.11),(0,0,1.02),0.011,m_pt,col,fr,segs=12)
    tubor(pre+'_trava',(0,0,0.98),(0,0,1.05),0.017,m_pt,col,fr,segs=12)
    tubor(pre+'_tubo2',(0,0,1.02),(0,0,1.40),0.008,m_cr,col,fr,segs=12)
    tubor(pre+'_no',(-0.022,0,1.40),(0.022,0,1.40),0.02,m_pt,col,fr,segs=12)
    tubor(pre+'_boom',(0,0.24,1.33),(0,-0.31,1.52),0.007,m_cr,col,fr,segs=10)
    tubor(pre+'_peso',(0,0.20,1.344),(0,0.27,1.32),0.016,m_pt,col,fr,segs=12)
    tubor(pre+'_mic',(0,-0.30,1.52),(0,-0.43,1.50),0.022,m_pt,col,fr,segs=14)
    sqr(pre+'_grade',(0,-0.455,1.496),(0.027,0.032,0.027),1.0,1.0,m_cr,col,fr,nu=16,nv=10)
    tubor(pre+'_pop',(0,-0.545,1.494),(0,-0.549,1.494),0.075,m_tela,col,fr,segs=28)
    tubocr(pre+'_pop_h',[(0.0,-0.36,1.47),(0.03,-0.42,1.40),(0.05,-0.50,1.41),(0.02,-0.547,1.45)],0.003,m_pt,col,fr,segs=6)

def janela(pre,fr,w,h,nb,m_al,m_vd,m_gr,m_ped,col):
    e=0.035; v0,v1=0.055,0.105
    cxr(pre+'_cx_b',0,w,v0,v1,0,e,m_al,col,fr); cxr(pre+'_cx_t',0,w,v0,v1,h-e,h,m_al,col,fr)
    cxr(pre+'_cx_e',0,e,v0,v1,e,h-e,m_al,col,fr); cxr(pre+'_cx_d',w-e,w,v0,v1,e,h-e,m_al,col,fr)
    hw=w/2.0; s=0.032
    for k,(a,b,va) in enumerate(((e,hw+0.02,0.060),(hw-0.02,w-e,0.082))):
        cxr('%s_f%d_b'%(pre,k),a,b,va,va+0.02,e,e+s,m_al,col,fr); cxr('%s_f%d_t'%(pre,k),a,b,va,va+0.02,h-e-s,h-e,m_al,col,fr)
        cxr('%s_f%d_e'%(pre,k),a,a+s,va,va+0.02,e+s,h-e-s,m_al,col,fr); cxr('%s_f%d_d'%(pre,k),b-s,b,va,va+0.02,e+s,h-e-s,m_al,col,fr)
        cxr('%s_f%d_v'%(pre,k),a+s,b-s,va+0.008,va+0.012,e+s,h-e-s,m_vd,col,fr,None)
    for i in range(nb):
        u=w*(i+1)/(nb+1)
        tubor('%s_gr_%d'%(pre,i),(u,0.125,0.0),(u,0.125,h),0.006,m_gr,col,fr,segs=10)
    cxr(pre+'_gr_h',0,w,0.119,0.131,h*0.5-0.012,h*0.5+0.012,m_gr,col,fr,(0.001,1))
    cxr(pre+'_peitoril',-0.03,w+0.03,-0.035,0.052,-0.05,0.004,m_ped,col,fr,(0.004,2))

def constroi_estudio(MED=MED):
    global OX,OY
    OX,OY=40.0,-1.8
    g=MED; W,L,Y1=g['W'],g['L'],g['Y1']; Y2=Y1+g['PL']; PPL,PPR=g['PPL'],g['PPR']
    HE,HB,HV,TE=g['HE'],g['HB'],g['HV'],g['TE']
    PX0,PX1,PH=g['PX0'],g['PX1'],g['PH']; JX0,JX1,JZ0,JZ1=g['JX0'],g['JX1'],g['JZ0'],g['JZ1']
    AX0,AX1,AZ0,AZ1=g['AX0'],g['AX1'],g['AZ0'],g['AZ1']; BY0,BY1,BH=L-g['BD1'],L-g['BD0'],g['BH']
    LY0,LY1,LZ0,LZ1=g['LY0'],g['LY1'],g['LZ0'],g['LZ1']; LADO=g['LADO']
    nv=limpa_nouveau()
    velhos=('ESA_','ESB_ban','ESD_','ESJ_','ESL_','ESP_','ESR_','LGT_est','CAM_est','ES_','EH_','EP_')
    for o in list(D.objects):
        if o.name.startswith(velhos): apaga(o.name)
    if S.get('esx_dy') is None:
        for o in D.objects:
            if o.name.startswith('ESX_') and o.type=='MESH':
                o.data.transform(Matrix.Translation((0.0,1.5,0.0))); o.data.update()
        S['esx_dy']=1.5
    cas=colecao('ES_casca'); tam=colecao('ES_tampa'); abe=colecao('ES_aberturas'); mov=colecao('ES_moveis'); det=colecao('ES_detalhes'); ale=colecao('ES_alem')
    # ---------- materiais ----------
    m_par=mat_s('ES2_parede_creme',(0.80,0.755,0.635),0.88,var=0.05,esc=30.0,novo=True)
    m_teto=mat_s('ES2_teto',(0.88,0.87,0.84),0.90,var=0.04,novo=True)
    m_piso=mat_piso45('ES2_piso45',LADO,OX+W/2.0,OY+0.20,(0.83,0.81,0.78),(0.55,0.48,0.40),(0.40,0.35,0.29),junta_l=0.011)
    m_br=mat_s('ES2_branco',(0.84,0.84,0.82),0.40,var=0.05,novo=True)
    m_mdf=mat_s('ES2_mdf_branco',(0.83,0.83,0.81),0.34,var=0.05,esc=20.0,novo=True)
    m_al=mat_s('ES2_aluminio_br',(0.80,0.80,0.79),0.42,var=0.04,novo=True)
    m_aln=mat_s('ES2_aluminio_nat',(0.62,0.62,0.63),0.32,met=1.0,var=0.05,novo=True)
    m_cr=mat_s('ES2_cromado',(0.78,0.78,0.79),0.16,met=1.0,var=0.03,novo=True)
    m_ped=mat_s('ES2_marmore_br',(0.80,0.79,0.77),0.22,var=0.06,esc=14.0,novo=True)
    m_pt=mat_s('ES2_preto_aco',(0.014,0.014,0.015),0.42,var=0.05,novo=True)
    m_mdfp=mat_s('ES2_mdf_preto',(0.022,0.022,0.023),0.50,var=0.05,esc=25.0,novo=True)
    m_plp=mat_s('ES2_plastico_preto',(0.018,0.018,0.019),0.36,var=0.05,novo=True)
    m_tela_m=mat_s('ES2_tela_monitor',(0.008,0.008,0.010),0.07,var=0.0,novo=True)
    m_cone=mat_s('ES2_cone',(0.03,0.03,0.032),0.6,var=0.05,novo=True)
    m_tela=mat_tecido('ES2_tela_cadeira',(0.012,0.012,0.013),0.04)
    m_tec=mat_tecido('ES2_tecido_preto',(0.012,0.012,0.013),0.10)
    m_bando=mat_tecido('ES2_bando_cinza',(0.075,0.075,0.08),0.4)
    m_pers=mat_tecido('ES2_persiana',(0.15,0.15,0.155),0.3)
    m_circ=mat_circulos('ES2_cortina_circulos')
    m_mad=mat_madeira('ES2_madeira_ar',(0.16,0.09,0.05),(0.30,0.18,0.10))
    m_esp_m=mat_madeira('ES2_moldura_espelho',(0.13,0.10,0.08),(0.25,0.20,0.16),rug=0.5)
    m_esp=mat_s('ES2_espelho',(0.92,0.92,0.92),0.02,met=1.0,var=0.0,novo=True)
    m_pap=mat_s('ES2_papelao',(0.36,0.25,0.145),0.90,var=0.06,esc=12.0,novo=True)
    m_aco=mat_s('ES2_aco_cinza',(0.33,0.35,0.37),0.42,met=0.35,var=0.05,novo=True)
    m_org=mat_s('ES2_caixa_org',(0.72,0.75,0.78),0.22,coat=0.3,var=0.04,novo=True)
    m_orgt=mat_s('ES2_caixa_org_tampa',(0.83,0.83,0.82),0.32,var=0.04,novo=True)
    m_tap=mat_felpudo('ES2_tapete_felpudo',(0.33,0.33,0.34))
    m_vd=mat_get('EST_vidro',lambda: mat_s('EST_vidro',(0.9,0.95,0.95),0.02,var=0.0,novo=True))
    m_vdm=mat_get('EST_vidro_marrom',lambda: mat_s('EST_vidro_marrom',(0.20,0.11,0.05),0.25,var=0.0,novo=True))
    m_plc=mat_get('DET_placa_br',lambda: mat_s('DET_placa_br',(0.85,0.85,0.83),0.35,novo=True))
    m_glb=mat_get('VNT_globo',lambda: mat_s('VNT_globo',(0.9,0.9,0.88),0.3,novo=True))
    m_vmd=mat_get('VNT_madeira',lambda: mat_madeira('VNT_madeira',(0.12,0.06,0.03),(0.25,0.14,0.07)))
    m_lar=mat_s('ES2_ext_laranja',(0.72,0.24,0.06),0.85,var=0.05,novo=True)
    m_conc=mat_s('ES2_ext_cimento',(0.34,0.33,0.31),0.9,var=0.06,esc=8.0,novo=True)
    m_caib=mat_madeira('ES2_ext_caibro',(0.10,0.06,0.035),(0.20,0.12,0.07),rug=0.7)
    m_ban=mat_azulejo('ES2_ban_azulejo',0.30,0.30,cor=(0.09,0.09,0.10),rej=(0.22,0.22,0.22),rug=0.16,novo=True)
    m_lamp=mat_s('ES2_lampada',(0.90,0.90,0.88),0.30,var=0.0,novo=True)
    liv=[mat_s('ES2_livro_%d'%i,c,0.55,var=0.05,novo=True) for i,c in enumerate(((0.45,0.07,0.05),(0.05,0.12,0.30),(0.80,0.76,0.66),(0.03,0.03,0.035),(0.62,0.42,0.08),(0.08,0.25,0.16),(0.55,0.55,0.56),(0.30,0.10,0.24)))]
    # ---------- casca ----------
    parede('ES_pa_porta','y',-TE,0.0,-TE,W+TE,HE+0.12,[(PX0-0.035,PX1+0.035,0.0,PH+0.035)],m_par,cas)
    parede('ES_pa_fundo','y',L,L+TE,-TE,W+TE,HB+0.12,[(JX0,JX1,JZ0,JZ1),(AX0,AX1,AZ0,AZ1)],m_par,cas)
    parede('ES_pa_esq_a','x',-TE,0.0,0.0,Y2,HE+0.12,[],m_par,cas)
    parede('ES_pa_esq_b','x',-TE,0.0,Y2,L,HB+0.12,[],m_par,cas)
    parede('ES_pa_dir_a','x',W,W+TE,0.0,Y2,HE+0.12,[(LY0,LY1,LZ0,LZ1)],m_par,cas)
    parede('ES_pa_dir_b','x',W,W+TE,Y2,L,HB+0.12,[(BY0-0.03,BY1+0.03,0.0,BH+0.03)],m_par,cas)
    cx('ES_pilar_e',0.0,PPL,Y1,Y2,0.0,HV,m_par,cas)
    cx('ES_pilar_d',W-PPR,W,Y1,Y2,0.0,HV,m_par,cas)
    cx('ES_viga',0.0,W,Y1,Y2,HV,HE+0.12,m_par,tam)
    cx('ES_teto_ent',0.0,W,0.0,Y1,HE,HE+0.12,m_teto,tam)
    cx('ES_teto_fun',0.0,W,Y2,L,HB,HB+0.12,m_teto,tam)
    cx('ES_piso',-TE,W+TE,-TE,L+TE,-0.10,0.0,m_piso,cas)
    # rodape
    r,hr=0.012,0.08
    rods=[(0.0,r,0.0,Y1),(0.0,PPL+r,Y1-r,Y1),(PPL,PPL+r,Y1,Y2),(0.0,PPL+r,Y2,Y2+r),(0.0,r,Y2+r,L),
          (r,W-r,L-r,L),(W-r,W,BY1+0.03,L),(W-r,W,Y2+r,BY0-0.03),(W-PPR-r,W,Y2,Y2+r),(W-PPR-r,W-PPR,Y1,Y2),(W-PPR-r,W,Y1-r,Y1),
          (W-r,W,0.0,Y1-r),(PX1+0.10,W-r,0.0,r)]
    for i,(a,b,c,d) in enumerate(rods):
        cb('ES_rod_%02d'%i,a,b,c,d,0.0,hr,m_br,det)
    # ---------- porta de entrada ----------
    cb('ES_pt_bat_e',PX0-0.035,PX0,-TE,0.0,0.0,PH+0.035,m_br,abe); cb('ES_pt_bat_d',PX1,PX1+0.035,-TE,0.0,0.0,PH+0.035,m_br,abe)
    cb('ES_pt_bat_t',PX0,PX1,-TE,0.0,PH,PH+0.035,m_br,abe)
    for sfx,ya,yb in (('i',0.0,0.012),('o',-TE-0.012,-TE)):
        cb('ES_pt_gua_e'+sfx,0.004,PX0-0.022,ya,yb,0.0,PH+0.022,m_br,abe)
        cb('ES_pt_gua_d'+sfx,PX1+0.022,PX1+0.085,ya,yb,0.0,PH+0.022,m_br,abe)
        cb('ES_pt_gua_t'+sfx,0.004,PX1+0.085,ya,yb,PH+0.022,PH+0.085,m_br,abe)
    fp=fr2((PX0+0.002,0.004,0.0),88.0)
    cxr('ES_pt_folha',0.0,PX1-PX0-0.004,-0.035,0.0,0.006,PH-0.003,m_br,abe,fp,(0.002,2))
    lf=PX1-PX0-0.004
    for sfx,yf,sg in (('a',0.0,1.0),('b',-0.035,-1.0)):
        cxr('ES_pt_esp_'+sfx,lf-0.075,lf-0.035,yf,yf+sg*0.004,0.94,1.12,m_pt,abe,fp,(0.001,1))
        tubor('ES_pt_mac_e'+sfx,(lf-0.055,yf,1.07),(lf-0.055,yf+sg*0.045,1.07),0.008,m_pt,abe,fp,segs=10)
        tubor('ES_pt_mac_'+sfx,(lf-0.055,yf+sg*0.045,1.07),(lf-0.17,yf+sg*0.045,1.07),0.008,m_pt,abe,fp,segs=10)
    # ---------- janela do fundo + bando + persiana ----------
    janela('ES_jf',(lambda p: (JX0+p[0],L+p[1],JZ0+p[2])),JX1-JX0,JZ1-JZ0,8,m_al,m_vd,m_al,m_ped,abe)
    bx0,bx1,bz0,bz1=0.29,2.15,2.44,2.60
    cb('ES_bando_f',bx0,bx1,L-0.125,L-0.107,bz0,bz1,m_bando,abe); cb('ES_bando_t',bx0,bx1,L-0.107,L,bz1-0.014,bz1,m_bando,abe)
    cb('ES_bando_e',bx0,bx0+0.018,L-0.107,L,bz0,bz1-0.014,m_bando,abe); cb('ES_bando_d',bx1-0.018,bx1,L-0.107,L,bz0,bz1-0.014,m_bando,abe)
    for i in range(15):
        fs_=fr2((0.335+i*0.0225,L-0.062,0.0),68.0+((i*7)%5-2)*2.0)
        cxr('ES_pers_%02d'%i,-0.0445,0.0445,-0.0012,0.0012,1.02,2.46,m_pers,abe,fs_,None)
    tubo('ES_pers_trilho',(bx0+0.03,L-0.062,2.47),(bx1-0.03,L-0.062,2.47),0.012,m_al,abe,segs=10)
    # ---------- buraco do ar ----------
    for nome,(a,b,c,d) in (('b',(AX0,AX1,AZ0,AZ0+0.02)),('t',(AX0,AX1,AZ1-0.02,AZ1)),('e',(AX0,AX0+0.02,AZ0+0.02,AZ1-0.02)),('d',(AX1-0.02,AX1,AZ0+0.02,AZ1-0.02))):
        cb('ES_ar_'+nome,a,b,L-0.004,L+TE,c,d,m_mad,abe)
    cx('ES_ar_fundo',AX0,AX1,L+TE-0.012,L+TE,AZ0,AZ1,m_plp,abe)
    cb('ES_cx_alta',2.755,2.815,L-0.032,L,2.47,2.565,m_br,det)
    # ---------- porta do banheiro ----------
    bw=BY1-BY0
    cb('ES_bn_bat_a',W+0.03,W+0.08,BY0-0.03,BY0,0.0,BH+0.03,m_aln,abe); cb('ES_bn_bat_b',W+0.03,W+0.08,BY1,BY1+0.03,0.0,BH+0.03,m_aln,abe)
    cb('ES_bn_bat_t',W+0.03,W+0.08,BY0,BY1,BH,BH+0.03,m_aln,abe)
    cb('ES_bn_soleira',W-0.01,W+TE+0.01,BY0-0.03,BY1+0.03,-0.01,0.018,m_ped,abe,bv=(0.004,2))
    fb=fr2((W-0.002,BY1-0.004,0.0),177.0)
    sl=0.05
    cxr('ES_bn_f_e',0.0,sl,0.0,0.03,0.012,BH-0.004,m_aln,abe,fb); cxr('ES_bn_f_d',bw-sl-0.008,bw-0.008,0.0,0.03,0.012,BH-0.004,m_aln,abe,fb)
    for nome,z0,z1 in (('b',0.012,0.10),('m',0.93,0.99),('t',BH-0.064,BH-0.004)):
        cxr('ES_bn_f_'+nome,sl,bw-sl-0.008,0.0,0.03,z0,z1,m_aln,abe,fb)
    cxr('ES_bn_vd_0',sl,bw-sl-0.008,0.012,0.018,0.10,0.93,m_vdm,abe,fb,None); cxr('ES_bn_vd_1',sl,bw-sl-0.008,0.012,0.018,0.99,BH-0.064,m_vdm,abe,fb,None)
    tubor('ES_bn_mac',(bw-0.035,0.03,0.96),(bw-0.035,0.075,0.96),0.007,m_aln,abe,fb,segs=10)
    tubor('ES_bn_mac2',(bw-0.035,0.075,0.96),(bw-0.13,0.075,0.96),0.007,m_aln,abe,fb,segs=10)
    # banheiro (o que aparece pela porta)
    bxa,bxb,bya,byb=W+TE,W+TE+1.5,3.78,L+0.02
    cx('ES_ban_piso',bxa,bxb,bya,byb,-0.02,0.0,m_ban,ale); cx('ES_ban_teto',bxa,bxb,bya,byb,2.40,2.44,m_teto,ale)
    cx('ES_ban_p0',bxb,bxb+0.08,bya,byb,0.0,2.40,m_ban,ale); cx('ES_ban_p1',bxa,bxb,bya-0.08,bya,0.0,2.40,m_ban,ale)
    cx('ES_ban_p2',bxa,bxb,byb,byb+0.08,0.0,2.40,m_ban,ale)
    cx('ES_ban_p3',bxa-0.001,bxa,bya,BY0-0.03,0.0,2.40,m_ban,ale); cx('ES_ban_p4',bxa-0.001,bxa,BY0-0.03,byb,BH+0.03,2.40,m_ban,ale)
    cb('ES_ban_pia',bxb-0.42,bxb-0.02,4.30,4.78,0.74,0.86,m_br,ale,bv=(0.02,3))
    # ---------- janela lateral + bando + painel ----------
    janela('ES_jl',(lambda p: (W+p[1],LY0+p[0],LZ0+p[2])),LY1-LY0,LZ1-LZ0,7,m_al,m_vd,m_al,m_ped,abe)
    cy0,cy1,cz0,cz1=0.95,2.62,2.64,2.82
    cb('ES_bandl_f',W-0.125,W-0.107,cy0,cy1,cz0,cz1,m_circ,abe); cb('ES_bandl_t',W-0.107,W,cy0,cy1,cz1-0.014,cz1,m_circ,abe)
    cb('ES_bandl_a',W-0.107,W,cy0,cy0+0.018,cz0,cz1-0.014,m_circ,abe); cb('ES_bandl_b',W-0.107,W,cy1-0.018,cy1,cz0,cz1-0.014,m_circ,abe)
    cb('ES_painel',W-0.064,W-0.060,2.02,2.56,1.06,2.66,m_circ,abe,bv=(0.001,1))
    for i,z in enumerate((1.46,1.86,2.26)):
        cb('ES_painel_r%d'%i,W-0.070,W-0.064,2.02,2.56,z,z+0.014,m_circ,abe)
    tubo('ES_painel_barra',(W-0.062,2.015,1.055),(W-0.062,2.565,1.055),0.012,m_bando,abe,segs=12)
    for i,z in enumerate((1.02,0.99)):
        sqr('ES_painel_pingo%d'%i,(W-0.075,2.03+0.03*i,z),(0.012,0.012,0.012),1.0,1.0,m_br,abe,None,nu=12,nv=8)
    # exterior da janela lateral: area coberta de parede laranja
    ex0,ex1=W+TE,W+TE+1.75
    cx('ES_ext_parede',ex1,ex1+0.10,-1.2,4.4,-0.30,3.5,m_lar,ale); cx('ES_ext_chao',ex0,ex1,-1.2,4.4,-0.32,-0.30,m_conc,ale)
    cx('ES_ext_telhado',ex0-0.05,ex1+0.10,-1.2,4.4,3.42,3.46,m_caib,ale)
    for i in range(7):
        y=-0.9+i*0.8
        cb('ES_ext_caibro_%d'%i,ex0,ex1,y,y+0.06,3.30,3.42,m_caib,ale)
    cx('ES_ext_fim_a',ex0,ex1,-1.3,-1.2,-0.3,3.5,m_lar,ale); cx('ES_ext_fim_b',ex0,ex1,4.4,4.5,-0.3,3.5,m_lar,ale)
    # ---------- ventilador, lampada do fundo, placas ----------
    ventilador('ES_vent',(W/2.0,Y1/2.0),HE,HE-0.42,25.0,tam,m_br,m_br,m_glb,m_vmd)
    torno('ES_soquete',(W/2.0,4.07),[(0.036,HB),(0.036,HB-0.018),(0.024,HB-0.032),(0.019,HB-0.06)],m_br,tam,segs=20)
    sqr('ES_bulbo',(W/2.0,4.07,HB-0.105),(0.030,0.030,0.048),1.0,1.0,m_lamp,tam,None,nu=20,nv=12)
    placa('ES_int_porta','y',0.0,1,0.92,1.40,m_plc,det); placa('ES_tom_porta','y',0.0,1,0.95,0.37,m_plc,det)
    placa('ES_tom_dir','x',W,-1,0.92,0.50,m_plc,det); placa('ES_int_ban','x',W,-1,BY0-0.16,1.38,m_plc,det)
    placa('ES_tom_ban','x',W,-1,BY0-0.13,0.35,m_plc,det); placa('ES_tom_fundo','y',L,-1,0.20,1.25,m_plc,det)
    placa('ES_tom_mesa','x',0.0,1,4.45,0.35,m_plc,det)
    # ---------- mesa e o que fica nela (igual nos dois estados) ----------
    fm=fr2((0.02,3.72,0.0),0.0)
    movel_mesa('ES_mesa',fm,mov,m_pt,m_mdfp)
    obj_monitor('ES_monitor',fr2((0.02+0.16,3.72+0.80,0.75),0.0),mov,m_plp,m_tela_m)
    obj_caixa_som('ES_som_0',fr2((0.02+0.12,3.72+0.42,0.75),8.0),mov,m_plp,m_cone)
    obj_caixa_som('ES_som_1',fr2((0.02+0.12,3.72+1.12,0.75),-8.0),mov,m_plp,m_cone)
    fk=fr2((0.02,3.72,0.75),0.0)
    cxr('ES_teclado',0.30,0.435,0.58,1.02,0.0,0.016,m_plp,mov,fk,(0.004,2)); cxr('ES_teclas',0.308,0.427,0.588,1.012,0.016,0.021,m_cone,mov,fk,(0.002,1))
    sqr('ES_mouse',(0.37,1.10,0.016),(0.055,0.032,0.016),0.9,0.8,m_plp,mov,fk,nu=20,nv=8)
    cxr('ES_bandeja',0.07,0.40,0.04,0.40,0.118,0.130,m_plp,mov,fk,(0.004,2))
    for k,(x,y) in enumerate(((0.08,0.05),(0.38,0.05),(0.08,0.38),(0.38,0.38))):
        cxr('ES_bandeja_pe%d'%k,x,x+0.012,y,y+0.012,0.0,0.118,m_plp,mov,fk,(0.002,1))
    cxr('ES_livro_mesa',0.28,0.45,0.42,0.55,0.0,0.022,liv[4],mov,fk,(0.002,2))
    obj_torre('ES_torre',fr2((0.06,3.72+0.56,0.0),0.0),mov,m_plp,m_cone)
    cxr('ES_regua',0.0,0.26,0.0,0.055,0.0,0.035,m_plp,mov,fr2((0.60,4.02,0.0),28.0),(0.006,2))
    tubocr('ES_cabo_0',[(0.70,4.06,0.012),(0.86,4.16,0.008),(0.80,4.34,0.008),(0.60,4.40,0.008),(0.45,4.34,0.02),(0.40,4.30,0.12)],0.004,m_plp,mov,None,segs=6)
    tubocr('ES_cabo_1',[(0.62,4.03,0.012),(0.52,3.92,0.008),(0.36,3.96,0.008),(0.22,4.20,0.008),(0.10,4.44,0.10),(0.02,4.45,0.33)],0.004,m_plp,mov,None,segs=6)
    tubocr('ES_cabo_2',[(0.74,4.10,0.012),(0.95,4.02,0.008),(1.02,3.86,0.008),(0.90,3.74,0.008)],0.0035,m_plp,mov,None,segs=6)
    # espelho encostado na parede esquerda
    Me=Matrix.Translation((0.215,1.26,0.0))@Matrix.Rotation(math.radians(-90.0),4,'Z')@Matrix.Rotation(math.radians(7.5),4,'X')
    fe=frm(Me)
    cxr('ES_esp_me',0.0,0.035,-0.028,0.0,0.0,1.52,m_esp_m,mov,fe); cxr('ES_esp_md',0.425,0.46,-0.028,0.0,0.0,1.52,m_esp_m,mov,fe)
    cxr('ES_esp_mb',0.035,0.425,-0.028,0.0,0.0,0.035,m_esp_m,mov,fe); cxr('ES_esp_mt',0.035,0.425,-0.028,0.0,1.485,1.52,m_esp_m,mov,fe)
    cxr('ES_esp_vidro',0.035,0.425,-0.012,-0.008,0.035,1.485,m_esp,mov,fe,None)
    cxr('ES_esp_fundo',0.03,0.43,-0.028,-0.022,0.03,1.49,m_esp_m,mov,fe,None)
    # ---------- HOJE ----------
    fa=fr2((0.02,2.68,0.0),-90.0)
    movel_armario('EH_arm',fa,mov,m_mdf,m_cr)
    torno('EH_lata',(0.20,2.52),[(0.031,1.85),(0.033,1.853),(0.033,2.04),(0.026,2.065),(0.012,2.075),(0.012,2.10)],mat_s('ES2_lata',(0.80,0.25,0.04),0.35,var=0.03,novo=True),mov,segs=20)
    movel_cadeira('EH_cad',fr2((1.22,4.08,0.0),205.0),mov,m_tela,m_plp,m_tec,m_cr)
    obj_caixa_pap('EH_cx0',fr2((2.40,2.18,0.0),4.0),mov,0.45,0.40,0.42,m_pap,(100.0,128.0,70.0,96.0),rot=mat_s('ES2_rot_azul',(0.10,0.12,0.36),0.6,var=0.0,novo=True))
    obj_caixa_pap('EH_cx1',fr2((2.32,1.58,0.0),-3.0),mov,0.52,0.42,0.52,m_pap,(92.0,110.0,84.0,118.0),rot=m_plp)
    obj_caixa_pap('EH_cx2',fr2((2.22,0.98,0.0),6.0),mov,0.60,0.42,0.28,m_pap,(125.0,98.0,112.0,80.0))
    fx2=fr2((2.22,0.98,0.0),6.0)
    cxr('EH_cx2_i0',0.05,0.30,0.05,0.34,0.01,0.19,m_plp,mov,fx2,(0.01,2)); cxr('EH_cx2_i1',0.33,0.55,0.06,0.30,0.01,0.24,liv[2],mov,fx2,(0.006,2))
    cxr('EH_cx2_i2',0.34,0.54,0.08,0.28,0.24,0.27,liv[1],mov,fx2,(0.004,2))
    fbn=fr2((1.66,0.62,0.0),-12.0)
    tronco('EH_bau',(0.02,0.56,0.02,0.40),(0.0,0.58,0.0,0.42),0.0,0.30,m_plp,mov,fbn,(0.012,3))
    cxr('EH_bau_tampa',-0.012,0.592,-0.012,0.432,0.30,0.335,m_plp,mov,fbn,(0.012,3))
    cxr('EH_bau_i0',0.10,0.34,0.08,0.26,0.335,0.36,liv[2],mov,fbn,(0.003,2)); cxr('EH_bau_i1',0.36,0.50,0.12,0.30,0.335,0.40,liv[5],mov,fbn,(0.01,2))
    m_sac=mat_tecido('ES2_sacola',(0.42,0.42,0.40),0.1); fsa=fr2((1.92,1.42,0.0),18.0)
    tronco('EH_sacola',(-0.16,0.16,-0.09,0.09),(-0.21,0.21,-0.07,0.07),0.0,0.29,m_sac,mov,fsa,(0.03,4))
    for k,yy in enumerate((-0.075,0.075)): tubocr('EH_sacola_alca%d'%k,[(-0.10,yy,0.24),(-0.09,yy*1.1,0.36),(0.0,yy*1.2,0.42),(0.09,yy*1.1,0.36),(0.10,yy,0.24)],0.010,m_tec,mov,fsa,segs=6)
    sqr('EH_mala',(2.36,0.36,0.15),(0.30,0.16,0.15),0.7,0.7,mat_tecido('ES2_mala',(0.10,0.065,0.04),0.3),mov,fr2((0.0,0.0,0.0),0.0),nu=28,nv=12)
    tubocr('EH_mala_alca',[(2.20,0.36,0.27),(2.26,0.36,0.37),(2.46,0.36,0.37),(2.52,0.36,0.27)],0.009,m_tec,mov,None,segs=6)
    sqr('EH_bolsa',(2.60,0.66,0.14),(0.20,0.15,0.14),0.75,0.75,m_tec,mov,None,nu=24,nv=12)
    sqr('EH_pano',(2.00,0.76,0.36),(0.15,0.12,0.030),1.0,1.1,mat_tecido('ES2_pano_vermelho',(0.42,0.03,0.03),0.4),mov,None,nu=24,nv=10)
    # ---------- PROPOSTA ----------
    movel_armario('EP_arm',fr2((0.80,0.02,0.0),0.0),mov,m_mdf,m_cr)
    fes=fr2((1.56,0.02,0.0),0.0)
    zs=movel_estante('EP_est',fes,mov,m_aco)
    obj_caixa_org('EP_org_0',fr2((1.56+0.032,0.02+0.010,zs[0]),0.0),mov,m_org,m_orgt)
    obj_caixa_org('EP_org_1',fr2((1.56+0.468,0.02+0.010,zs[0]),0.0),mov,m_org,m_orgt)
    obj_caixa_org('EP_org_2',fr2((1.56+0.032,0.02+0.010,zs[1]),0.0),mov,m_org,m_orgt)
    sqr('EP_bolsa_cam',(1.56+0.69,0.02+0.15,zs[1]+0.10),(0.17,0.11,0.10),0.6,0.6,m_tec,mov,None,nu=24,nv=12)
    obj_livros('EP_liv_a',fes,mov,0.05,0.56,0.03,zs[2],11,liv)
    for k in range(3):
        cxr('EP_cad_%d'%k,0.62,0.83,0.05,0.26,zs[2]+k*0.019,zs[2]+k*0.019+0.017,liv[(k*3+1)%8],mov,fes,(0.002,2))
    obj_livros('EP_liv_b',fes,mov,0.34,0.86,0.03,zs[3],23,liv)
    cxr('EP_cam_corpo',0.08,0.21,0.08,0.15,zs[3],zs[3]+0.095,m_plp,mov,fes,(0.008,3))
    tubor('EP_cam_lente',(0.145,0.15,zs[3]+0.05),(0.145,0.23,zs[3]+0.05),0.034,m_plp,mov,fes,segs=20)
    cxr('EP_cam_visor',0.115,0.175,0.085,0.14,zs[3]+0.095,zs[3]+0.125,m_plp,mov,fes,(0.006,2))
    cxr('EP_cx_cabos',0.07,0.37,0.04,0.26,zs[4],zs[4]+0.16,mat_s('ES2_caixa_fibra',(0.30,0.29,0.27),0.8,var=0.05,novo=True),mov,fes,(0.008,3))
    obj_livros('EP_liv_c',fes,mov,0.48,0.80,0.03,zs[4],37,liv)
    tapete_pelo('EP_tapete',0.78,2.28,0.68,2.68,0.034,m_tap,mov)
    obj_pedestal('EP_ped',fr2((1.15,1.56,0.0),0.0),mov,m_pt,m_cr,m_tela)
    movel_cadeira('EP_cad',fr2((0.97,4.32,0.0),96.0),mov,m_tela,m_plp,m_tec,m_cr)
    for k,z in enumerate((1.38,1.72)):
        cb('EP_prat_%d'%k,0.0,0.20,3.88,4.68,z,z+0.018,m_mdf,mov)
        for j,y in enumerate((4.00,4.56)):
            cb('EP_prat_%d_s%d'%(k,j),0.0,0.16,y,y+0.018,z-0.018,z,m_al,mov)
    obj_livros('EP_liv_p',fr2((0.02,3.92,0.0),90.0),mov,0.0,0.34,-0.16,1.398,5,liv)
    cxr('EP_cx_prat',0.03,0.17,4.38,4.62,1.738,1.85,m_orgt,mov,None,(0.006,2))
    # ---------- luzes ----------
    luz('LGT_est_sol','SUN',4.2,(1.4,7.5,4.5),rot=(55.0,0.0,190.0),cor=(1.0,0.93,0.82),ang=1.2)
    luz('LGT_est_ceu_f','AREA',95.0,(1.35,L+0.50,1.85),rot=(-90.0,0.0,0.0),tam=(1.3,1.4),cor=(0.90,0.95,1.0))
    luz('LGT_est_ceu_l','AREA',70.0,(W+0.50,1.55,2.05),rot=(0.0,90.0,0.0),tam=(1.3,1.1),cor=(1.0,0.93,0.84))
    luz('LGT_est_jardim','AREA',140.0,(1.4,L+1.7,3.9),tam=(4.0,2.6),cor=(1.0,0.97,0.92))
    luz('LGT_est_ext_l','AREA',160.0,(W+TE+0.9,1.6,3.2),tam=(1.5,4.0),cor=(1.0,0.95,0.88))
    luz('LGT_est_ent_rebote','AREA',26.0,(W/2.0,1.35,HE-0.2),tam=(1.9,1.9),cor=(1.0,0.94,0.84))
    luz('LGT_est_fun_rebote','AREA',20.0,(W/2.0,4.05,HB-0.16),tam=(1.8,1.4),cor=(1.0,0.95,0.87))
    luz('LGT_est_corredor','AREA',12.0,(0.45,-1.4,2.7),tam=(0.8,0.8),cor=(1.0,0.86,0.66))
    luz('LGT_est_banheiro','AREA',5.0,(W+TE+0.75,4.45,2.30),tam=(0.5,0.5),cor=(1.0,0.92,0.80))
    luz('LGT_est_prancheta','AREA',80.0,(W/2.0,L/2.0,6.0),tam=(5.0,7.0),cor=(1.0,0.98,0.95)); D.objects['LGT_est_prancheta'].hide_render=True
    # ---------- cameras ----------
    c=camera('CAM_est_planta',(W/2.0,L/2.0,8.0),0.0,rx=0.0); c.data.type='ORTHO'; c.data.ortho_scale=5.78
    camera('CAM_est_entrada',(2.28,0.42,1.45),13.0,lente=20.0,shift_y=0.0)
    camera('CAM_est_fundo',(2.42,4.86,1.45),163.0,lente=19.0,shift_y=0.04)
    camera('CAM_est_porta',(1.50,4.92,1.45),180.0,lente=20.0,shift_y=0.03)
    camera('CAM_est_mesa',(2.58,2.30,1.40),49.0,lente=22.0,shift_y=0.02)
    estudio('proposta')
    return {'nouveau_apagados':nv,'ES':sum(1 for o in D.objects if o.name.startswith('ES_')),'EH':sum(1 for o in D.objects if o.name.startswith('EH_')),'EP':sum(1 for o in D.objects if o.name.startswith('EP_')),'objs':len(D.objects)}

'''
