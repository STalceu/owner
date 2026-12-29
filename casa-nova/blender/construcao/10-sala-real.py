# Sala com as coisas de verdade, hoje e proposta (29/12/2026). E o bloco SA_build do casa-nova.blend.
# Sala real, pelas fotos e pela trena de 29/12 (parede da TV 2,95+0,85; lateral 3,30; teto 3,62 -> 3,00).
# Referencial da CASA_lib: x=-0.72 parede da TV/escada, x=+2.57 parede da janela, y=0 vao da copa, y=YB parede do fundo.
# SH_ = so no estado hoje | SP_ = so na proposta | SA_ = sempre

def fios(nome,polis,r,m,col,fr=None,segs=6,fechado=False):
    # varias curvas viram uma malha so (grade de ventilador, arabesco da estante plastica)
    vs=[]; fs=[]
    for pts in polis:
        P=[Vector(fr(p)) if fr else Vector(p) for p in pts]; n=len(P); b0=len(vs); up=None
        for i,p in enumerate(P):
            t=(P[(i+1)%n]-P[i-1]) if fechado else (P[min(i+1,n-1)]-P[max(i-1,0)])
            t.normalize()
            u=t.orthogonal().normalized() if up is None else (up-t*up.dot(t)).normalized()
            up=u; v=t.cross(u)
            for k in range(segs):
                a=2*math.pi*k/segs; q=p+u*(r*math.cos(a))+v*(r*math.sin(a)); vs.append(tuple(q))
        for i in range(n if fechado else n-1):
            j=(i+1)%n
            for k in range(segs):
                k2=(k+1)%segs; fs.append((b0+i*segs+k,b0+i*segs+k2,b0+j*segs+k2,b0+j*segs+k))
    return obj(nome,vs,fs,m,col,suave=True)

def mat_vitral(nome,esc=13.0,forca=0.55,novo=True):
    m,nt,b=_base(nome,novo)
    if nt is None: return m
    g=nt.nodes.new('ShaderNodeNewGeometry'); sp=nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(g.outputs['Position'],sp.inputs[0])
    cb_=nt.nodes.new('ShaderNodeCombineXYZ'); nt.links.new(sp.outputs['Y'],cb_.inputs[0]); nt.links.new(sp.outputs['Z'],cb_.inputs[1])
    v1=nt.nodes.new('ShaderNodeTexVoronoi'); v1.voronoi_dimensions='2D'; v1.inputs['Scale'].default_value=esc
    v2=nt.nodes.new('ShaderNodeTexVoronoi'); v2.voronoi_dimensions='2D'; v2.feature='DISTANCE_TO_EDGE'; v2.inputs['Scale'].default_value=esc
    nt.links.new(cb_.outputs[0],v1.inputs['Vector']); nt.links.new(cb_.outputs[0],v2.inputs['Vector'])
    sc=nt.nodes.new('ShaderNodeSeparateColor'); nt.links.new(v1.outputs['Color'],sc.inputs[0])
    rp=nt.nodes.new('ShaderNodeValToRGB'); rp.color_ramp.interpolation='CONSTANT'; nt.links.new(sc.outputs[0],rp.inputs[0])
    pal=[(0.72,0.24,0.07),(0.80,0.62,0.40),(0.62,0.72,0.52),(0.82,0.42,0.22),(0.55,0.70,0.74),(0.85,0.80,0.68),(0.62,0.30,0.30),(0.74,0.52,0.18)]
    el=rp.color_ramp.elements; el[0].color=(*pal[0],1); el[1].position=1/8; el[1].color=(*pal[1],1)
    for i in range(2,8): el.new(i/8).color=(*pal[i],1)
    ln=nt.nodes.new('ShaderNodeMath'); ln.operation='GREATER_THAN'; ln.inputs[1].default_value=0.022; nt.links.new(v2.outputs['Distance'],ln.inputs[0])
    mx=nt.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.inputs[6].default_value=(0.05,0.045,0.04,1)
    nt.links.new(ln.outputs[0],mx.inputs[0]); nt.links.new(rp.outputs[0],mx.inputs[7])
    nt.links.new(mx.outputs[2],b.inputs['Base Color']); nt.links.new(mx.outputs[2],b.inputs['Emission Color'])
    b.inputs['Emission Strength'].default_value=forca; b.inputs['Roughness'].default_value=0.22
    nz=nt.nodes.new('ShaderNodeTexVoronoi'); nz.inputs['Scale'].default_value=95.0
    bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=0.35; bp.inputs['Distance'].default_value=0.002
    nt.links.new(nz.outputs['Distance'],bp.inputs['Height']); nt.links.new(bp.outputs['Normal'],b.inputs['Normal'])
    m.diffuse_color=(0.8,0.55,0.35,1); return m

def mat_tigre(nome,novo=True):
    m,nt,b=_base(nome,novo)
    if nt is None: return m
    g=nt.nodes.new('ShaderNodeTexCoord')
    w=nt.nodes.new('ShaderNodeTexWave'); w.wave_type='BANDS'; w.bands_direction='Y'
    w.inputs['Scale'].default_value=4.6; w.inputs['Distortion'].default_value=9.0; w.inputs['Detail'].default_value=2.0; w.inputs['Detail Scale'].default_value=1.4
    nt.links.new(g.outputs['Object'],w.inputs['Vector'])
    r=nt.nodes.new('ShaderNodeValToRGB'); nt.links.new(w.outputs[0],r.inputs[0]); e=r.color_ramp.elements
    e[0].position=0.30; e[0].color=(0.022,0.014,0.010,1); e[1].position=0.44; e[1].color=(0.40,0.23,0.10,1); e.new(0.9).color=(0.58,0.43,0.25,1)
    nt.links.new(r.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=0.95
    if 'Sheen Weight' in b.inputs: b.inputs['Sheen Weight'].default_value=0.4
    nz=nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=380.0
    bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=0.5; bp.inputs['Distance'].default_value=0.003
    nt.links.new(nz.outputs[0],bp.inputs['Height']); nt.links.new(bp.outputs['Normal'],b.inputs['Normal'])
    m.diffuse_color=(0.4,0.25,0.12,1); return m

def movel_rack(pre,fr,col,m):
    # rack em zigue-zague das fotos: 5 nichos, 3 altos e 2 baixos. x' = comprimento, y' = profundidade (0 = parede)
    w,p,t,HA,HB_=0.350,0.30,0.015,0.72,0.50
    for i in range(6):
        cxr('%s_div_%d'%(pre,i),i*w-t/2,i*w+t/2,0.0,p,0.0,HA,m,col,fr,(0.001,2))
    for i in range(5):
        a,b=i*w+t/2,(i+1)*w-t/2
        if i%2==0:
            cxr('%s_topo_%d'%(pre,i),i*w-t/2-0.004,(i+1)*w+t/2+0.004,0.0,p+0.004,HA,HA+t,m,col,fr,(0.001,2))
            cxr('%s_prat_%d'%(pre,i),a,b,0.0,p-0.002,0.17,0.17+t,m,col,fr,(0.001,2))
            cxr('%s_trav_%d'%(pre,i),a,b,0.0,t,0.40,0.53,m,col,fr,(0.001,2))
        else:
            cxr('%s_topo_%d'%(pre,i),a,b,0.0,p-0.002,HB_-t,HB_,m,col,fr,(0.001,2))
            cxr('%s_base_%d'%(pre,i),a,b,0.0,p-0.002,0.004,0.004+t,m,col,fr,(0.001,2))
            cxr('%s_trav_%d'%(pre,i),a,b,0.0,t,0.36,HB_-t,m,col,fr,(0.001,2))
    return w,HA+t,HB_

def movel_estante_plastica(pre,fr,col,m):
    # estante de plastico preta com lateral de arabesco: 0,45 x 0,30 x 0,80
    W_,P_=0.45,0.30
    for k,(x,y) in enumerate(((0.02,0.02),(W_-0.02,0.02),(0.02,P_-0.02),(W_-0.02,P_-0.02))):
        tubor('%s_pe_%d'%(pre,k),(x,y,0.0),(x,y,0.79),0.0135,m,col,fr,segs=14)
        for j,z in enumerate((0.075,0.405,0.735)): tubor('%s_lv_%d%d'%(pre,k,j),(x,y,z),(x,y,z+0.068),0.019,m,col,fr,segs=14)
    for j,z in enumerate((0.08,0.41,0.74)):
        cxr('%s_band_%d'%(pre,j),0.012,W_-0.012,0.012,P_-0.012,z+0.030,z+0.042,m,col,fr,(0.002,2))
        for n_,(a,b,c,d) in enumerate(((0.02,W_-0.02,0.006,0.012),(0.02,W_-0.02,P_-0.012,P_-0.006),(0.006,0.012,0.02,P_-0.02),(W_-0.012,W_-0.006,0.02,P_-0.02))):
            cxr('%s_aba_%d%d'%(pre,j,n_),a,b,c,d,z,z+0.052,m,col,fr,(0.002,2))
        for k in range(6):
            x=0.055+k*0.068
            tubor('%s_gomo_%d%d'%(pre,j,k),(x,P_-0.007,z+0.028),(x,P_-0.002,z+0.028),0.019,m,col,fr,segs=16)
    polis=[]
    def esp(cy,cz,r0,sy,sz,x):
        pts=[]
        for i in range(22):
            a=i/21.0*math.pi*2.5; r=r0*(1.0-0.78*i/21.0); pts.append((x,cy+sy*r*math.cos(a),cz+sz*r*math.sin(a)))
        return pts
    for x in (0.010,W_-0.010):
        for z0 in (0.132,0.462):
            h=0.278
            for sy in (1,-1):
                for iz,(cz,sz) in enumerate(((0.17,1),(0.5,-1),(0.83,1))):
                    polis.append(esp(P_/2+sy*0.062,z0+h*cz,0.050,-sy,sz,x))
                polis.append([(x,P_/2+sy*(0.118-0.10*abs(math.sin(math.pi*2*q/20.0))),z0+h*q/20.0) for q in range(21)])
            polis.append([(x,P_/2,z0),(x,P_/2,z0+h/2),(x,P_/2,z0+h)])
    fios(pre+'_arab',polis,0.0032,m,col,fr,segs=5)

def obj_vent_piso(pre,fr,col,m_cr,m_pa):
    # ventilador de chao cromado, olhando pra +y'
    R=0.225; cz=0.27; polis=[]
    N=48
    for r,y in ((R,0.0),(R,0.09),(R*0.86,0.115),(R*0.70,0.128),(R*0.54,0.136),(R*0.38,0.140),(R*0.24,0.142),(R*0.70,-0.03),(R*0.40,-0.045)):
        polis.append([(r*math.cos(2*math.pi*k/N),y,cz+r*math.sin(2*math.pi*k/N)) for k in range(N)])
    fios(pre+'_aros',polis,0.0022,m_cr,col,fr,segs=5,fechado=True)
    polis=[]
    for k in range(36):
        a=2*math.pi*k/36; c,s=math.cos(a),math.sin(a)
        polis.append([(r*c,y,cz+r*s) for r,y in ((R,0.0),(R,0.09),(R*0.86,0.115),(R*0.54,0.136),(R*0.2,0.142))])
        if k%2==0: polis.append([(r*c,y,cz+r*s) for r,y in ((R,0.0),(R*0.70,-0.03),(R*0.25,-0.048))])
    fios(pre+'_raios',polis,0.0013,m_cr,col,fr,segs=4)
    tubor(pre+'_motor',(0,-0.13,cz),(0,0.03,cz),0.062,m_cr,col,fr,segs=24)
    tubor(pre+'_miolo',(0,0.140,cz),(0,0.147,cz),0.045,m_cr,col,fr,segs=24)
    for k in range(3):
        a0=math.radians(90+120*k); vs=[]
        for t_ in range(9):
            u=t_/8.0; r=0.05+u*(R*0.80)
            for sg in (-1,1):
                an=a0+sg*(0.30+0.16*math.sin(u*math.pi))*(1.0-0.25*u); vs.append((r*math.cos(an),0.055+sg*0.022,cz+r*math.sin(an)))
        fs=[(2*i,2*i+1,2*i+3,2*i+2) for i in range(8)]
        malha('%s_pa_%d'%(pre,k),vs,fs,m_pa,col,fr,suave=True)
    for k,sx in enumerate((-1,1)):
        fios('%s_pe_%d'%(pre,k),[[(sx*0.235,0.03,cz),(sx*0.242,0.03,0.12),(sx*0.235,0.08,0.02),(sx*0.225,0.15,0.012)],[(sx*0.242,0.03,0.12),(sx*0.235,-0.05,0.02),(sx*0.225,-0.13,0.012)]],0.010,m_cr,col,fr,segs=10)
    fios(pre+'_base',[[(-0.225,0.15,0.012),(0.225,0.15,0.012)],[(-0.225,-0.13,0.012),(0.225,-0.13,0.012)]],0.010,m_cr,col,fr,segs=10)

def obj_tv(pre,fr,col,m_pl,m_tela):
    # TV de 40": x' = largura (centro em 0), y' = pra dentro da sala, z' = base
    cxr(pre+'_corpo',-0.40,0.40,0.045,0.085,0.06,0.50,m_pl,col,fr,(0.02,3))
    cxr(pre+'_mold',-0.47,0.47,0.080,0.112,0.0,0.56,m_pl,col,fr,(0.008,3))
    cxr(pre+'_tela',-0.443,0.443,0.1121,0.1128,0.040,0.537,m_tela,col,fr,None)
    cxr(pre+'_sup',-0.10,0.10,0.0,0.05,0.18,0.38,m_pl,col,fr,(0.003,2))

def obj_ps5(pre,fr,col,m_br,m_pt):
    cxr(pre+'_nucleo',-0.028,0.028,0.012,0.205,0.004,0.348,m_pt,col,fr,(0.008,3))
    for k,sx in enumerate((-1,1)):
        vs=[]; fs=[]; nu,nv=8,10
        for lado in (0,1):
            for j in range(nv+1):
                v=j/nv
                for i in range(nu+1):
                    u=i/nu; bo=0.010*(abs(2*u-1)**3+abs(2*v-1)**3)
                    vs.append((sx*(0.047-bo-(0.004 if lado else 0.0)),0.216*u,0.358*v))
        n1=(nu+1)*(nv+1)
        for j in range(nv):
            for i in range(nu):
                a=j*(nu+1)+i; fs.append((a,a+1,a+nu+2,a+nu+1)); fs.append((n1+a,n1+a+nu+1,n1+a+nu+2,n1+a+1))
        for i in range(nu): a=i; b=nv*(nu+1)+i; fs+= [(a,n1+a,n1+a+1,a+1),(b,b+1,n1+b+1,n1+b)]
        for j in range(nv): a=j*(nu+1); b=a+nu; fs+= [(a,a+nu+1,n1+a+nu+1,n1+a),(b,n1+b,n1+b+nu+1,b+nu+1)]
        malha('%s_tampa_%d'%(pre,k),vs,fs,m_br,col,fr,suave=True)
        cxr('%s_risco_%d'%(pre,k),sx*0.0455-0.002,sx*0.0455+0.002,0.003,0.213,0.215,0.221,m_pt,col,fr,None)

def movel_livreiro(pre,fr,col,m):
    # estante de livros 60,5 x 34 x 188 cm, 5 prateleiras (a do link)
    W_,P_,H_,t=0.605,0.34,1.88,0.015
    cxr(pre+'_lat_e',0,t,0,P_,0,H_,m,col,fr,(0.001,2)); cxr(pre+'_lat_d',W_-t,W_,0,P_,0,H_,m,col,fr,(0.001,2))
    cxr(pre+'_fundo',t,W_-t,0.0,0.004,0.06,H_-t,m,col,fr,None)
    cxr(pre+'_topo',t,W_-t,0,P_,H_-t,H_,m,col,fr,(0.001,2)); cxr(pre+'_rod',t,W_-t,P_-0.03,P_-0.015,0,0.06,m,col,fr,(0.001,2))
    zs=[]
    for i in range(5):
        z=0.06+i*0.358; cxr('%s_prat_%d'%(pre,i),t,W_-t,0.004,P_-0.004,z,z+t,m,col,fr,(0.001,2)); zs.append(z+t)
    return zs

def manta(nome,x0,x1,y0,y1,z,cai,m,col,seed=3):
    # manta esticada no assento e caindo na frente (x0 = frente do sofa)
    rnd=random.Random(seed); nx,ny=40,70; vs=[]; fs=[]
    L1=(x1-x0); T=L1+cai
    for j in range(ny+1):
        v=j/ny; y=y0+(y1-y0)*v; cq=cai*(0.82+0.18*math.sin(v*7.0+0.6))
        for i in range(nx+1):
            s=T*i/nx; rip=0.004*math.sin(v*37+s*5)+0.003*math.sin(s*31+v*11)
            if s<L1: p=(x1-s,y,z+rip+0.004)
            else:
                d=(s-L1)/cai*cq; a=min(d/0.03,1.0)
                p=(x0-0.022*a+0.010*math.sin(v*33.0)*d/cai,y,z+0.004-d)
            vs.append(p)
    for j in range(ny):
        for i in range(nx):
            a=j*(nx+1)+i; fs.append((a,a+1,a+nx+2,a+nx+1))
    o=obj(nome,vs,fs,m,col,suave=True); md=o.modifiers.new('Esp','SOLIDIFY'); md.thickness=0.006; md.offset=1.0
    return o

def planta_sala(on=True):
    for n in ('SAL_teto','COP_teto','COR_teto'):
        o=D.objects.get(n)
        if o: o.hide_render=on
    for o in D.objects:
        if o.name.startswith(('VNT_sala','VNT_copa')): o.hide_render=on
    l=D.objects.get('LGT_sal_prancheta')
    if l: l.hide_render=not on
    for n in ('LGT_sal_teto','LGT_sal_reb','LGT_sal_vent','LGT_cop_vent'):
        o=D.objects.get(n)
        if o: o.hide_render=on or n in ('LGT_sal_vent','LGT_cop_vent')
LUZ_SALA=('LGT_sal_','LGT_cop','LGT_cor','LGT_coz','LGT_are')

def constroi_sala():
    global OX,OY
    OX,OY=60.37,-1.23
    cC=colecao('SC_casca'); cP=colecao('SC_pintura'); cA=colecao('SC_aberturas'); mov=colecao('SA_moveis'); cB=colecao('SC_alem')
    for o in list(D.objects):
        if o.name.startswith(('SA_','SH_','SP_','ATU_','CAM_sala','CAM_sal_')): apaga(o.name)
    M=D.materials; m_estr=M['ARE_estrutura']; m_bran=M['ARE_branco']; m_bi=M['SAL_bicolor']; m_tsal=M['SAL_teto']
    # ---------- casca nas medidas da trena ----------
    parede('SAL_e_esc','x',XL-REV,XL,YB,YF,zc(XL)+0.10,[(AY0-PL,AY1,AZ0,AZ1+PL)],m_estr,cC)
    parede('SAL_e_jan','x',XR,XR+TE,YB,YF,zc(XR)+0.10,[(JY0-JF,JY1+JF,JZ0-0.045,JZ1+JF),(PY0-JF,PY1+JF,0.0,PZ1+JF)],m_estr,cC)
    parede('SAL_e_fun','y',YB-TE,YB,XL-REV,XR+TE,lambda x: zc(x)+0.10,[],m_estr,cC)
    parede('SAL_e_vao','y',YF,YF+TF,XL-REV,XR+TE,lambda x: zc(x)+0.10,[(VX0-PL,VX1,0.0,VZ+PL)],m_estr,cC)
    x0,x1=XL-REV,XR+TE; y0,y1=YB-TE,YF+TF
    obj('SAL_teto',[(x0,y0,zc(x0)),(x1,y0,zc(x1)),(x1,y1,zc(x1)),(x0,y1,zc(x0)),(x0,y0,zc(x0)+0.12),(x1,y0,zc(x1)+0.12),(x1,y1,zc(x1)+0.12),(x0,y1,zc(x0)+0.12)],
        [(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)],m_tsal,cC)
    cx('SAL_piso',XL-REV,XR+TE,YB-TE,YF,-0.05,0.0,M['CSA_piso61'],cC)
    parede('SAL_p_esc','x',XL,XL+PL,YB,YF,zc(XL+PL),[(AY0,AY1,AZ0,AZ1)],m_bi,cP)
    parede('SAL_p_jan','x',XR-PL,XR,YB,YF,zc(XR-PL),[(JY0,JY1,JZ0-0.045,JZ1),(PY0,PY1,0.0,PZ1)],m_bi,cP)
    parede('SAL_p_fun','y',YB,YB+PL,XL,XR,zc,[],m_bi,cP)
    parede('SAL_p_vao','y',YF-PL,YF,XL,XR,zc,[(VX0,VX1-PL,0.0,VZ)],m_bi,cP)
    parede('SAL_r_esc','x',XL,XL+BT,YB,EY,RD,[],m_bran,cP)
    parede('SAL_r_jan','x',XR-BT,XR,YB,YF,RD,[(PY0,PY1,0.0,RD)],m_bran,cP)
    parede('SAL_r_fun','y',YB,YB+BT,XL,XR,RD,[],m_bran,cP)
    parede('SAL_r_vao','y',YF-BT,YF,VX1,XR,RD,[],m_bran,cP)
    cx('EXT_sala_frente',XR+TE,XR+TE+0.004,YB-TE,YF+TF,-0.33,3.90,M['EXT_laranja'],cB) if False else None
    if S.get('sala_trena') is None:
        for o in D.objects:
            if o.type!='MESH': continue
            dy=-0.10 if o.name.startswith('SAD_') else -0.05 if o.name.startswith('SAJ_') else -0.075 if o.name.startswith(('DET_camp','DET_tom_jan')) else -0.20 if o.name.startswith('SOF_') else None
            if dy is not None: o.data.transform(Matrix.Translation((0.0,dy,0.0))); o.data.update()
            if o.name=='EXT_sala_frente':
                ym=min(v.co.y for v in o.data.vertices)
                for v in o.data.vertices:
                    if v.co.y<ym+0.01: v.co.y-=0.25
                o.data.update()
        S['sala_trena']=1
    # cor da foto: salmao, menos laranja; piso polido puxando pro bege
    bc=m_bi.node_tree.nodes['BICOLOR'].inputs[6]; bc.default_value=(0.53,0.215,0.14,1); m_bi.diffuse_color=(0.53,0.215,0.14,1)
    for n in M['CSA_piso61'].node_tree.nodes:
        if n.type=='VALTORGB' and len(n.color_ramp.elements)==3:
            for e,c in zip(sorted(n.color_ramp.elements,key=lambda e:e.position),((0.54,0.48,0.41),(0.70,0.635,0.555),(0.80,0.74,0.66))): e.color=(*c,1)
    # soleira do alto da escada no mesmo plano da parede dava faixa preta: sobe 2 mm
    if S.get('soleira_fix') is None:
        o=D.objects.get('ESC_piso_3b'); zt=max(v.co.z for v in o.data.vertices)
        for v in o.data.vertices:
            if v.co.z>zt-0.001: v.co.z+=0.002
        S['soleira_fix']=1
    # pecas do caixilho que se sobrepoem no mesmo plano davam canto preto: afasta as travessas 0,6 mm
    if S.get('caixilho_fix') is None:
        for o in D.objects:
            if o.type=='MESH' and o.name.startswith(('SAJ_marco_inf','SAJ_marco_sup','SAJ_f0_i','SAJ_f0_s','SAJ_f1_i','SAJ_f1_s','SAD_marco_t','SAD_f_i','SAD_f_m','SAD_f_s')):
                for v in o.data.vertices:
                    v.co.x+=-0.0006 if v.co.x<sum(w.co.x for w in o.data.vertices)/len(o.data.vertices) else 0.0006
                o.data.update()
        S['caixilho_fix']=1
    # ---------- materiais ----------
    m_vt=mat_vitral('SAD_vitral')
    for n in ('SAD_vidro_0','SAD_vidro_1'): D.objects[n].data.materials[0]=m_vt
    m_mdf=mat_madeira('SA_mdf_tabaco',(0.010,0.008,0.007),(0.024,0.019,0.016),rug=0.42,esc=9.0)
    m_plp=mat_s('SA_plastico_preto',(0.016,0.016,0.017),0.34,var=0.07,novo=True)
    m_tela=mat_s('SA_tela_tv',(0.006,0.006,0.008),0.06,var=0.0,novo=True)
    m_cr=mat_s('SA_cromado',(0.74,0.74,0.75),0.18,met=1.0,var=0.05,novo=True)
    m_brp=mat_s('SA_branco_plast',(0.82,0.82,0.83),0.32,var=0.05,novo=True)
    m_kr=mat_s('SA_kraft',(0.40,0.26,0.13),0.88,var=0.05,esc=14.0,novo=True)
    m_lj=mat_s('SA_cesto_laranja',(0.42,0.085,0.035),0.40,var=0.05,novo=True)
    m_am=mat_s('SA_fita_amarela',(0.70,0.52,0.02),0.25,var=0.04,novo=True)
    m_cz=mat_s('SA_pote_cinza',(0.33,0.34,0.35),0.40,var=0.05,novo=True)
    m_fr=mat_madeira('SA_freijo',(0.30,0.17,0.085),(0.46,0.29,0.155),rug=0.46,esc=6.0)
    m_tg=mat_tigre('SA_manta_tigre'); m_pre=mat_tecido('SA_tecido_preto',(0.013,0.012,0.013),0.15)
    liv=[M.get('ES2_livro_%d'%i) for i in range(8)]
    # ---------- parede da TV ----------
    # referencial da parede: x' corre pra +y (da parede do fundo pra escada), y' = pra dentro da sala
    X0=XL+PL
    def fp(p,ys=-2.86): return (X0+BT+0.002+p[1],ys+p[0],p[2])
    w,HA,HBx=movel_rack('SA_rack',fp,mov,m_mdf)
    ftv=lambda p: (X0+p[1],-1.86+p[0],1.18+p[2])
    obj_tv('SA_tv',ftv,mov,m_plp,m_tela)
    placa('SA_tom_tv','x',X0,1,-1.93,0.32,M['DET_placa_br'],mov)
    # ---------- estante plastica do canto do sofa (roteador), fica nos dois estados ----------
    f2=lambda p: (2.09+p[0],-0.33+p[1],p[2])
    f2=fr2((2.53,-0.03,0.0),180.0)
    movel_estante_plastica('SA_epl2',f2,mov,m_plp)
    cxr('SA_rot',0.06,0.28,0.06,0.20,0.783,0.812,m_plp,mov,f2,(0.006,3))
    for k,x in enumerate((0.08,0.17,0.26)): cxr('SA_rot_ant%d'%k,x-0.006,x+0.006,0.062,0.070,0.80,0.985,m_plp,mov,f2,(0.003,2))
    # ---------- ventilador de chao ----------
    obj_vent_piso('SA_vp',fr2((-0.36,-3.44,0.0),-42.0),mov,m_cr,m_cr)
    fios('SA_vp_fio',[[(-0.42,-3.55,0.10),(-0.40,-3.66,0.012),(-0.15,-3.62,0.008),(0.05,-3.52,0.008),(0.10,-3.60,0.008),(-0.05,-3.68,0.008),(-0.30,-3.72,0.008)]],0.004,m_plp,mov)
    def caixinha(pre,f,x,y,z,a,b,h,m,abre=True):
        g=lambda p: f((x+p[0],y+p[1],z+p[2]))
        obj_caixa_pap(pre,g,mov,a,b,h,m,(25.0,150.0,140.0,60.0) if abre else (90.0,90.0,90.0,90.0),e=0.003) if abre else cxr(pre,0,a,0,b,0,h,m,mov,g,(0.003,2))
    # ---------- HOJE: rack como esta ----------
    def nic(i): return i*w
    obj_ps5('SA_ps5',(lambda p: fp((nic(0)+0.10-p[0]*1.0,0.03+p[1],HA+p[2]))),mov,m_brp,m_plp)
    fe=lambda p: fp((nic(2)+0.24+p[0],0.12+p[1],HA+p[2]))
    caixinha('SH_kit',fp,nic(0)+0.21,0.10,HA,0.10,0.07,0.115,m_kr,False)
    caixinha('SH_cxk',fp,nic(1)+0.14,0.06,HBx,0.15,0.17,0.11,m_kr)
    caixinha('SH_bau',fp,nic(2)+0.04,0.05,HA,0.075,0.06,0.06,m_mdf,False)
    tubor('SH_ring_b',(nic(2)+0.12,0.16,HA),(nic(2)+0.12,0.16,HA+0.012),0.038,m_plp,mov,fp,segs=20)
    tubor('SH_ring_h',(nic(2)+0.12,0.16,HA+0.01),(nic(2)+0.12,0.16,HA+0.22),0.006,m_plp,mov,fp,segs=10)
    tubor('SH_ring_c',(nic(2)+0.12,0.165,HA+0.245),(nic(2)+0.12,0.185,HA+0.25),0.036,m_plp,mov,fp,segs=24)
    def tambor(pre,x,y,z):
        q=fp((x,y,z)); torno(pre+'_b',(q[0],q[1]),[(0.078,q[2]),(0.081,q[2]+0.004),(0.081,q[2]+0.022)],m_plp,mov,segs=36)
        torno(pre+'_c',(q[0],q[1]),[(0.082,q[2]+0.022),(0.082,q[2]+0.098),(0.076,q[2]+0.105)],m_brp,mov,segs=36)
    tambor('SH_som',nic(2)+0.255,0.16,HA)
    def cesto(pre,x,y,z):
        g=lambda p: fp((x+p[0],y+p[1],z+p[2]))
        tronco(pre,(0.012,0.188,0.012,0.128),(0.0,0.20,0.0,0.14),0.0,0.075,m_lj,mov,g,(0.006,3))
        cxr(pre+'_bd',-0.004,0.204,-0.004,0.144,0.075,0.082,m_lj,mov,g,(0.003,2))
    cesto('SH_cesto',nic(3)+0.09,0.08,HBx)
    cxr('SH_carr',nic(3)+0.13,nic(3)+0.24,0.10,0.18,HBx+0.082,HBx+0.115,m_plp,mov,fp,(0.006,2)); cxr('SH_carr2',nic(3)+0.17,nic(3)+0.21,0.12,0.16,HBx+0.115,HBx+0.155,m_brp,mov,fp,(0.006,2))
    def controle(pre,x,y,z,ang=0.0):
        g0=fr2((x,y,z),ang); g=lambda p: fp(g0(p))
        sqr(pre+'_c',(0,0,0.026),(0.058,0.032,0.020),0.7,0.8,m_brp,mov,g,nu=24,nv=10)
        for k,sx in enumerate((-1,1)): sqr('%s_g%d'%(pre,k),(sx*0.060,0.030,0.020),(0.020,0.045,0.018),0.9,0.9,m_brp,mov,g,nu=16,nv=8)
        for k,sx in enumerate((-1,1)): tubor('%s_a%d'%(pre,k),(sx*0.024,0.008,0.040),(sx*0.024,0.008,0.053),0.008,m_plp,mov,g,segs=12)
    controle('SH_ctl',nic(4)+0.09,0.14,HA,12.0)
    cxr('SH_liv4',nic(4)+0.18,nic(4)+0.32,0.08,0.22,HA,HA+0.02,m_brp,mov,fp,(0.002,2)); q=fp((nic(4)+0.25,0.15,HA+0.02)); torno('SH_fita',(q[0],q[1]),[(0.055,q[2]),(0.055,q[2]+0.045)],m_am,mov,segs=32)
    caixinha('SH_cx0',fp,nic(0)+0.05,0.02,0.186,0.26,0.24,0.13,m_kr)
    cxr('SH_cx0b',nic(0)+0.02,nic(0)+0.045,0.02,0.26,0.186,0.40,m_plp,mov,fp,(0.003,2))
    sqr('SH_saco',(nic(1)+0.21,0.20,0.13),(0.075,0.055,0.11),0.8,0.7,m_kr,mov,fp,nu=20,nv=10)
    # vaso-cabeca com flores (dela/dele): nos dois estados, muda de lugar
    m_pele=mat_s('SA_vaso_pele',(0.028,0.014,0.009),0.30,coat=0.3,var=0.04,novo=True); m_rosa=mat_s('SA_vaso_rosa',(0.60,0.16,0.26),0.35,var=0.05,novo=True)
    m_flo=[mat_s('SA_flor_%d'%i,c,0.7,var=0.05,novo=True) for i,c in enumerate(((0.75,0.28,0.03),(0.65,0.06,0.09),(0.72,0.55,0.08),(0.08,0.20,0.05)))]
    def vaso(pre,x,y,z):
        g=lambda p: fp((x+p[0],y+p[1],z+p[2]))
        sqr(pre+'_b',(0,0,0.022),(0.050,0.040,0.022),0.8,0.9,m_brp,mov,g,nu=20,nv=8); sqr(pre+'_r',(0,0.003,0.088),(0.042,0.044,0.056),0.95,0.95,m_pele,mov,g,nu=28,nv=16)
        sqr(pre+'_t',(0,-0.002,0.140),(0.050,0.050,0.030),0.9,0.9,m_rosa,mov,g,nu=24,nv=10)
        rn=random.Random(8)
        for i in range(16):
            a=rn.uniform(0,6.28); r=rn.uniform(0,0.045); s=rn.uniform(0.010,0.017); sqr('%s_f%02d'%(pre,i),(r*math.cos(a),r*math.sin(a),0.178+rn.uniform(0,0.045)),(s,s,s*0.8),1,1,m_flo[i%4],mov,g,nu=10,nv=6)
    vaso('SH_vaso',nic(2)+0.09,0.16,0.186)
    # fios soltos e o rolo de cabo na parede
    pw=lambda y,z,d=0.010: (X0+d,y,z)
    fios('SH_fios',[[pw(-2.12,1.22,0.05),pw(-2.17,1.05),pw(-2.13,0.92),pw(-2.22,0.80),pw(-2.40,0.74,0.10),pw(-2.62,0.76,0.12)],
        [pw(-1.98,1.22,0.05),pw(-1.96,1.02),pw(-2.02,0.85),pw(-2.00,0.62),pw(-1.96,0.36)],
        [pw(-1.60,1.22,0.05),pw(-1.57,1.0),pw(-1.63,0.82),pw(-1.60,0.66,0.12),pw(-1.55,0.60,0.18)],
        [pw(-1.48,1.22,0.05),pw(-1.50,0.98),pw(-1.44,0.80),pw(-1.50,0.62,0.10),pw(-1.60,0.58,0.16)]],0.0035,m_plp,mov)
    rl=[]
    for k in range(7):
        rr=0.082+0.004*(k%4); dz=0.004*(k%3)
        rl.append([pw(-1.78+rr*math.cos(2*math.pi*i/40),0.985+dz+1.12*rr*math.sin(2*math.pi*i/40),0.010+0.0055*k) for i in range(40)])
    fios('SH_rolo',rl,0.0042,m_brp,mov,None,6,True); cb('SH_rolo_laco',X0,X0+0.05,-1.80,-1.755,1.05,1.11,mat_s('SA_laco',(0.5,0.03,0.03),0.6,novo=True),mov)
    # estante plastica 1 na parede do fundo
    f1=fr2((0.85,YB+PL+BT+0.004,0.0),0.0)
    movel_estante_plastica('SH_epl1',f1,mov,m_plp)
    cxr('SH_epl1_a',0.05,0.24,0.06,0.22,0.452,0.475,m_am,mov,f1,(0.003,2)); cxr('SH_epl1_b',0.26,0.41,0.08,0.22,0.452,0.50,m_brp,mov,f1,(0.004,2))
    fios('SH_fone',[[(0.27+0.13*i/16.0,0.16+0.02*math.sin(i),0.51+0.075*math.sin(math.pi*i/16.0)) for i in range(17)]],0.008,m_plp,mov,f1,8)
    q=f1((0.23,0.15,0.783)); torno('SH_pote',(q[0],q[1]),[(0.030,q[2]),(0.038,q[2]+0.02),(0.036,q[2]+0.05)],mat_s('SA_pote_est',(0.70,0.36,0.28),0.4,novo=True),mov,segs=28)
    cb('SH_cx_chao',0.98,1.13,-3.28,-3.17,0.0,0.05,m_lj,mov)
    # bagunca da estante do sofa
    q=f2((0.36,0.10,0.783)); torno('SH_spray',(q[0],q[1]),[(0.036,q[2]),(0.038,q[2]+0.10),(0.020,q[2]+0.15),(0.014,q[2]+0.17)],m_brp,mov,segs=24); cxr('SH_spray_g',0.33,0.40,0.09,0.11,0.95,0.985,m_brp,mov,f2,(0.006,2))
    cxr('SH_creme',0.32,0.38,0.19,0.23,0.783,0.95,mat_s('SA_creme',(0.16,0.07,0.03),0.3,novo=True),mov,f2,(0.016,4))
    cxr('SH_papeis',0.06,0.20,0.215,0.285,0.783,0.800,m_brp,mov,f2,(0.002,2))
    # sofa: manta de onca/tigre
    manta('SH_manta',1.500,2.13,-2.30,-0.72,0.445,0.26,m_tg,mov)
    # ---------- PROPOSTA ----------
    tambor('SP_som',nic(4)+0.175,0.15,HA); vaso('SP_vaso',nic(2)+0.175,0.15,HA)
    cesto('SP_cesto',nic(3)+0.075,0.08,HBx); controle('SP_ctl',nic(3)+0.175,0.155,HBx+0.045,8.0)
    for k,(i,z) in enumerate(((0,0.186),(4,0.186),(1,0.020),(3,0.020))):
        a=nic(i)+0.030; cxr('SP_cx%d'%k,a,a+0.29,0.02,0.27,z,z+0.185,m_kr,mov,fp,(0.004,2)); cxr('SP_cx%d_t'%k,a-0.004,a+0.294,0.016,0.274,z+0.15,z+0.19,m_kr,mov,fp,(0.003,2))
    cb('SP_canaleta',X0,X0+0.010,-1.87,-1.85,HA+0.002,1.25,m_brp,mov); cb('SP_canaleta2',X0,X0+0.010,-1.87,-1.85,0.385,HA-0.02,m_brp,mov)
    fl=fr2((0.62,YB+PL+BT+0.004,0.0),0.0)
    zs=movel_livreiro('SP_liv',fl,mov,m_fr)
    obj_livros('SP_l1',fl,mov,0.02,0.40,0.03,zs[1],3,liv); obj_livros('SP_l2',fl,mov,0.02,0.57,0.03,zs[2],14,liv); obj_livros('SP_l3',fl,mov,0.16,0.585,0.03,zs[3],27,liv); obj_livros('SP_l4',fl,mov,0.02,0.33,0.03,zs[4],31,liv)
    for k in range(4): cxr('SP_lh%d'%k,0.42,0.58-0.008*k,0.05,0.27,zs[1]+0.022*k,zs[1]+0.022*k+0.020,liv[(k*3)%8],mov,fl,(0.002,2))
    for k in range(3): cxr('SP_lk%d'%k,0.38,0.57-0.01*k,0.05,0.26,zs[4]+0.024*k,zs[4]+0.024*k+0.022,liv[(k*2+1)%8],mov,fl,(0.002,2))
    for k,a in enumerate((0.025,0.312)): cxr('SP_lc%d'%k,a,a+0.268,0.03,0.29,zs[0],zs[0]+0.20,m_kr,mov,fl,(0.004,2)); cxr('SP_lc%d_t'%k,a-0.003,a+0.271,0.026,0.294,zs[0]+0.165,zs[0]+0.205,m_kr,mov,fl,(0.003,2))
    cxr('SP_cxfone',0.03,0.14,0.08,0.24,zs[3],zs[3]+0.20,m_plp,mov,fl,(0.003,2))
    # manta dobrada na ponta do sofa
    for k in range(4): cxr('SP_manta%d'%k,1.60+0.004*k,2.06-0.004*k,-0.98,-0.70,0.446+0.017*k,0.446+0.017*k+0.018,m_tg,mov,None,(0.008,4))
    # ---------- luz de prancheta e cameras ----------
    luz('LGT_sal_prancheta','AREA',95.0,(0.92,-1.9,6.4),tam=(5.0,5.5),cor=(1.0,0.98,0.95)); D.objects['LGT_sal_prancheta'].hide_render=True
    c=camera('CAM_sal_planta',(0.92,-1.86,8.0),0.0,rx=0.0); c.data.type='ORTHO'; c.data.ortho_scale=4.35
    camera('CAM_sal_tv',(2.36,-0.42,1.45),128.0,lente=19.0,shift_y=0.03)
    camera('CAM_sal_sofa',(-0.40,-1.02,1.50),232.0,lente=18.0,shift_y=0.02)
    camera('CAM_sal_copa',(0.62,0.95,1.50),183.0,lente=22.0,shift_y=0.03)
    estudio('proposta')
    return {'SA':sum(1 for o in D.objects if o.name.startswith('SA_')),'SH':sum(1 for o in D.objects if o.name.startswith('SH_')),'SP':sum(1 for o in D.objects if o.name.startswith('SP_')),'objs':len(D.objects)}
