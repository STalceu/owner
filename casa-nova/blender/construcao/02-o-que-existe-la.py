# Janela, porta de entrada, interfone, campainha, ventiladores, sofa, estante, cozinha ao fundo (86 -> 87)
# Roda dentro do Blender, em cima da revisao 86 do projeto. Fica aqui como registro:
# o arquivo casa-nova-rev90.blend ja tem tudo isto aplicado.

import bpy
exec(bpy.data.texts['CASA_lib'].as_string(), globals())
import random
EXTRA = r'''
# ---- extensao M2 ----
def cb(nome,x0,x1,y0,y1,z0,z1,m,col,bv=(0.0015,2)):
    return cx(nome,x0,x1,y0,y1,z0,z1,m,col,bevel=bv)

def losango(nome,eixo,p0,p1,a0,a1,z0,z1,passo,incl,eb,m,col,moldura=0.0,ac=None,zc_=None):
    if ac is None: ac=(a0+a1)*0.5
    if zc_ is None: zc_=(z0+z1)*0.5
    vs=[]; fs=[]
    def clipa(s,c):
        p=[]
        for a in (a0,a1):
            z=s*(a-ac)+c
            if z0-1e-9<=z<=z1+1e-9: p.append((a,z))
        for z in (z0,z1):
            a=(z-c)/s+ac
            if a0-1e-9<=a<=a1+1e-9: p.append((a,z))
        u=[]
        for q in p:
            if not any(abs(q[0]-r[0])<1e-6 and abs(q[1]-r[1])<1e-6 for r in u): u.append(q)
        if len(u)<2: return None
        u.sort()
        if math.dist(u[0],u[-1])<0.02: return None
        return u[0],u[-1]
    def barra(A,B,e):
        da,dz=B[0]-A[0],B[1]-A[1]; L=math.hypot(da,dz); na,nz=-dz/L*e,da/L*e
        i=len(vs)
        for (pa,pz) in (A,B):
            for sn in (1,-1):
                for p in (p0,p1):
                    a_=pa+sn*na; z_=pz+sn*nz
                    vs.append((p,a_,z_) if eixo=='x' else (a_,p,z_))
        fs.extend([(i,i+1,i+3,i+2),(i+4,i+6,i+7,i+5),(i,i+4,i+5,i+1),(i+2,i+3,i+7,i+6),(i,i+2,i+6,i+4),(i+1,i+5,i+7,i+3)])
    n=int((abs(z1-zc_)+abs(z0-zc_)+abs(incl)*(abs(a1-ac)+abs(a0-ac)))/passo)+3
    for s in (incl,-incl):
        for k in range(-n,n+1):
            r=clipa(s,zc_+k*passo)
            if r: barra(r[0],r[1],eb)
    if moldura>0:
        barra((a0,z0),(a1,z0),moldura); barra((a0,z1),(a1,z1),moldura); barra((a0,z0),(a0,z1),moldura); barra((a1,z0),(a1,z1),moldura)
    return obj(nome,vs,fs,m,col)

def sq(nome,c,dims,e1,e2,m,col,nu=48,nv=24):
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
    return obj(nome,vs,fs,m,col,suave=True)

def chapa(nome,contorno,t0,t1,pitch,ang,c,m,col,bevel=None):
    cp,sp=math.cos(pitch),math.sin(pitch); ca,sa=math.cos(ang),math.sin(ang)
    vs=[]
    for t in (t0,t1):
        for (r,w) in contorno:
            w2=w*cp-t*sp; z2=w*sp+t*cp
            vs.append((c[0]+r*ca-w2*sa, c[1]+r*sa+w2*ca, c[2]+z2))
    n=len(contorno)
    fs=[tuple(range(n))[::-1],tuple(range(n,2*n))]
    for i in range(n):
        j=(i+1)%n; fs.append((i,j,n+j,n+i))
    return obj(nome,vs,fs,m,col,bevel=bevel)

def placa(nome,eixo,p,sgn,a,z,m,col,la=0.075,al=0.115,esp=0.007):
    if eixo=='x':
        cx(nome,p,p+sgn*esp,a-la/2,a+la/2,z-al/2,z+al/2,m,col,bevel=(0.002,2))
        cx(nome+'_mod',p+sgn*esp,p+sgn*(esp+0.002),a-0.022,a+0.022,z-0.022,z+0.022,m,col,bevel=(0.001,1))
    else:
        cx(nome,a-la/2,a+la/2,p,p+sgn*esp,z-al/2,z+al/2,m,col,bevel=(0.002,2))
        cx(nome+'_mod',a-0.022,a+0.022,p+sgn*esp,p+sgn*(esp+0.002),z-0.022,z+0.022,m,col,bevel=(0.001,1))

def ventilador(pre,cxy,zteto,zmt,ang0,col,m_bz,m_hst,m_gl,m_md):
    x0,y0=cxy
    torno(pre+'_canopla',cxy,[(0.014,zteto-0.085),(0.040,zteto-0.078),(0.058,zteto-0.050),(0.064,zteto-0.015),(0.066,zteto+0.03)],m_bz,col)
    tubo(pre+'_haste',(x0,y0,zteto-0.08),(x0,y0,zmt-0.004),0.0105,m_hst,col,segs=16)
    torno(pre+'_motor',cxy,[(0.034,zmt-0.122),(0.046,zmt-0.117),(0.047,zmt-0.106),(0.072,zmt-0.100),(0.089,zmt-0.082),(0.093,zmt-0.056),(0.088,zmt-0.030),(0.060,zmt-0.012),(0.026,zmt-0.004),(0.015,zmt)],m_bz,col,segs=32)
    zg=zmt-0.293
    torno(pre+'_globo',cxy,[(0.010,zg),(0.028,zg+0.005),(0.046,zg+0.020),(0.059,zg+0.048),(0.065,zg+0.085),(0.062,zg+0.120),(0.053,zg+0.150),(0.043,zg+0.170),(0.041,zg+0.180)],m_gl,col,segs=32)
    zb=zmt-0.046
    lam=[(0.20,-0.050),(0.30,-0.058),(0.42,-0.064),(0.48,-0.060),(0.515,-0.045),(0.53,-0.020),(0.53,0.020),(0.515,0.045),(0.48,0.060),(0.42,0.064),(0.30,0.058),(0.20,0.050)]
    sup=[(0.080,-0.015),(0.185,-0.017),(0.205,-0.040),(0.270,-0.030),(0.288,0.0),(0.270,0.030),(0.205,0.040),(0.185,0.017),(0.080,0.015)]
    for k in range(4):
        a=math.radians(ang0+90*k)
        chapa('%s_pa_%d'%(pre,k),lam,0.0,0.006,math.radians(12),a,(x0,y0,zb),m_md,col,bevel=(0.0015,2))
        chapa('%s_sup_%d'%(pre,k),sup,-0.0055,-0.0005,math.radians(12),a,(x0,y0,zb),m_bz,col,bevel=(0.001,1))

def mat_emis(nome,cor,forca):
    m,nt,b=_base(nome,True)
    b.inputs['Base Color'].default_value=(0,0,0,1)
    b.inputs['Emission Color'].default_value=(cor[0],cor[1],cor[2],1); b.inputs['Emission Strength'].default_value=forca
    m.diffuse_color=(cor[0],cor[1],cor[2],1)
    return m

def mat_tecido(nome,cor,brilho=0.7):
    m,nt,b=_base(nome,True)
    n2=nt.nodes.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=6.0; n2.inputs['Detail'].default_value=5.0
    mx=nt.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'
    mx.inputs[6].default_value=(cor[0]*0.6,cor[1]*0.6,cor[2]*0.6,1); mx.inputs[7].default_value=(cor[0]*1.6,cor[1]*1.6,cor[2]*1.6,1)
    nt.links.new(n2.outputs[0],mx.inputs[0]); nt.links.new(mx.outputs[2],b.inputs['Base Color'])
    b.inputs['Roughness'].default_value=0.94
    for k,v in (('Sheen Weight',brilho),('Sheen Roughness',0.45)):
        if k in b.inputs: b.inputs[k].default_value=v
    try: b.inputs['Sheen Tint'].default_value=(0.62,0.58,0.55,1)
    except Exception: pass
    nz=nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=700.0; nz.inputs['Detail'].default_value=2.0
    bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=0.30; bp.inputs['Distance'].default_value=0.0007
    nt.links.new(nz.outputs[0],bp.inputs['Height']); nt.links.new(bp.outputs['Normal'],b.inputs['Normal'])
    m.diffuse_color=(cor[0],cor[1],cor[2],1)
    return m

def mat_madeira(nome,c1,c2,rug=0.34,esc=7.0):
    m,nt,b=_base(nome,True)
    nz=nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=esc; nz.inputs['Detail'].default_value=8.0; nz.inputs['Distortion'].default_value=2.2
    rp=nt.nodes.new('ShaderNodeValToRGB'); e=rp.color_ramp.elements
    e[0].position=0.30; e[0].color=(c1[0],c1[1],c1[2],1); e[1].position=0.72; e[1].color=(c2[0],c2[1],c2[2],1)
    nt.links.new(nz.outputs[0],rp.inputs[0]); nt.links.new(rp.outputs[0],b.inputs['Base Color'])
    b.inputs['Roughness'].default_value=rug
    if 'Coat Weight' in b.inputs: b.inputs['Coat Weight'].default_value=0.3
    m.diffuse_color=(c2[0],c2[1],c2[2],1)
    return m

def mat_ambar(nome,passo,incl,yc,zc0,forca=0.7):
    # vidro fantasia ambar, com a sombra da grade de losango (coordenadas de mundo)
    m,nt,b=_base(nome,True)
    vo=nt.nodes.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value=42.0
    rp=nt.nodes.new('ShaderNodeValToRGB'); e=rp.color_ramp.elements
    e[0].position=0.05; e[0].color=(1.0,0.60,0.14,1); e[1].position=0.65; e[1].color=(0.80,0.25,0.04,1)
    nt.links.new(vo.outputs[0],rp.inputs[0])
    g=nt.nodes.new('ShaderNodeNewGeometry'); sp=nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(g.outputs['Position'],sp.inputs[0])
    def mn(op,a=None,b_=None):
        n=nt.nodes.new('ShaderNodeMath'); n.operation=op
        for i,v in enumerate((a,b_)):
            if v is None: continue
            if isinstance(v,(int,float)): n.inputs[i].default_value=v
            else: nt.links.new(v,n.inputs[i])
        return n.outputs[0]
    yy=mn('SUBTRACT',sp.outputs['Y'],yc); zz=mn('SUBTRACT',sp.outputs['Z'],zc0)
    def linha(sg):
        t=mn('DIVIDE',mn('SUBTRACT',zz,mn('MULTIPLY',yy,sg*incl)),passo)
        return mn('SUBTRACT',0.5,mn('ABSOLUTE',mn('SUBTRACT',mn('FRACT',t),0.5)))
    d=mn('MINIMUM',linha(1.0),linha(-1.0))
    r2=nt.nodes.new('ShaderNodeValToRGB'); e2=r2.color_ramp.elements
    e2[0].position=0.045; e2[0].color=(0.40,0.40,0.40,1); e2[1].position=0.11; e2[1].color=(1,1,1,1)
    nt.links.new(d,r2.inputs[0])
    mx=nt.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=1.0
    nt.links.new(rp.outputs[0],mx.inputs[6]); nt.links.new(r2.outputs[0],mx.inputs[7])
    nt.links.new(mx.outputs[2],b.inputs['Base Color']); nt.links.new(mx.outputs[2],b.inputs['Emission Color'])
    b.inputs['Emission Strength'].default_value=forca
    b.inputs['Roughness'].default_value=0.2
    bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=0.5; bp.inputs['Distance'].default_value=0.002
    nt.links.new(vo.outputs[0],bp.inputs['Height']); nt.links.new(bp.outputs['Normal'],b.inputs['Normal'])
    m.diffuse_color=(0.9,0.45,0.1,1)
    return m

def corta_y(nome,ylim):
    o=D.objects.get(nome)
    if o is None: return 0
    bm=bmesh.new(); bm.from_mesh(o.data)
    geom=bm.verts[:]+bm.edges[:]+bm.faces[:]
    bmesh.ops.bisect_plane(bm,geom=geom,dist=1e-5,plane_co=(0,ylim,0),plane_no=(0,-1,0),clear_outer=True,clear_inner=False)
    n=len(bm.verts)
    bm.to_mesh(o.data); bm.free(); o.data.update()
    return n
'''
t=D.texts['CASA_lib']; s0=t.as_string()
if '# ---- extensao M2 ----' not in s0:
    t.clear(); t.write(s0+EXTRA)
exec(EXTRA, globals())
random.seed(11)
cA=colecao('SC_aberturas'); cM=colecao('SC_moveis'); cDt=colecao('SC_detalhes'); cL=colecao('SC_alem'); cP=colecao('SC_pintura')
antes=set(o.name for o in D.objects)

# ---------- materiais ----------
m_cx=D.materials['ARE_caixilho_br']; m_gr=D.materials['ARE_grade_br']; m_vd=D.materials['EST_vidro']; m_pe=D.materials['ARE_peitoril_gr']
m_lar=mat_s('EXT_laranja',(0.60,0.20,0.065),0.85,var=0.05,esc=30.0)
m_pto=mat_s('DET_preto_fosco',(0.012,0.012,0.013),0.38,var=0.05)
m_plc=mat_s('DET_placa_br',(0.80,0.80,0.78),0.32,var=0.04)
m_fio=mat_s('DET_fio_br',(0.72,0.72,0.70),0.5,var=0.0)
m_bz=mat_s('VNT_bronze',(0.060,0.040,0.028),0.42,met=0.85,var=0.08,esc=40.0)
m_hst=mat_s('VNT_haste',(0.012,0.012,0.012),0.35,met=0.6,var=0.04)
m_mdf=mat_s('EPR_mdf_preto',(0.014,0.014,0.015),0.33,coat=0.15,var=0.07,esc=24.0)
m_gra=mat_s('COZ_granito_pt',(0.018,0.018,0.020),0.12,coat=0.4,var=0.05,esc=220.0)
m_arm=mat_s('COZ_armario_br',(0.78,0.78,0.76),0.30,var=0.05)
m_vrd=mat_s('ATU_verde_tinta',(0.34,0.60,0.34),0.85,var=0.05,esc=20.0)
m_gl=mat_s('VNT_globo',(0.86,0.86,0.83),0.22,var=0.03)
m_md=mat_madeira('VNT_madeira',(0.15,0.034,0.020),(0.27,0.072,0.036))
m_sof=mat_tecido('SOF_tecido',(0.020,0.017,0.016))
m_cla=mat_emis('EXT_claro',(0.78,0.86,0.95),1.5)
AC=(PY0+PY1)*0.5; ZCG=1.20
m_amb=mat_ambar('SAD_vidro_ambar',0.18,2.0,AC+OY,ZCG)
bic=D.materials['SAL_bicolor'].node_tree.nodes['BICOLOR']
bic.inputs[6].default_value=(0.50,0.17,0.085,1); bic.inputs[7].default_value=(0.80,0.68,0.53,1)

# ---------- JANELA DA SALA ----------
XI=XR-PL; XO=XR+TE
cx('SAJ_req_e',XI,XO+0.002,JY0-JF,JY0,JZ0-JF,JZ1+JF,m_lar,cA)
cx('SAJ_req_d',XI,XO+0.002,JY1,JY1+JF,JZ0-JF,JZ1+JF,m_lar,cA)
cx('SAJ_req_t',XI,XO+0.002,JY0,JY1,JZ1,JZ1+JF,m_lar,cA)
cb('SAJ_peitoril',XI-0.036,XI+0.0005,JY0-0.055,JY1+0.055,JZ0-0.045,JZ0,m_pe,cA,(0.004,2))
cx('SAJ_peitoril_b',XI,XO+0.024,JY0-JF,JY1+JF,JZ0-0.045,JZ0,m_pe,cA)
MX0,MX1=XI-0.004,XI+0.068; L=0.045
cb('SAJ_marco_e',MX0,MX1,JY0,JY0+L,JZ0,JZ1,m_cx,cA)
cb('SAJ_marco_d',MX0,MX1,JY1-L,JY1,JZ0,JZ1,m_cx,cA)
cb('SAJ_marco_inf',MX0,MX1,JY0,JY1,JZ0,JZ0+L,m_cx,cA)
cb('SAJ_marco_sup',MX0,MX1,JY0,JY1,JZ1-L,JZ1,m_cx,cA)
YM=(JY0+JY1)*0.5; FL=0.045
for i,(fy0,fy1,fx0,fx1) in enumerate([(JY0+0.018,YM+0.030,MX0+0.005,MX0+0.032),(YM-0.030,JY1-0.018,MX1-0.032,MX1-0.005)]):
    z0,z1=JZ0+0.018,JZ1-0.018
    cb('SAJ_f%d_e'%i,fx0,fx1,fy0,fy0+FL,z0,z1,m_cx,cA)
    cb('SAJ_f%d_d'%i,fx0,fx1,fy1-FL,fy1,z0,z1,m_cx,cA)
    cb('SAJ_f%d_i'%i,fx0,fx1,fy0,fy1,z0,z0+0.052,m_cx,cA)
    cb('SAJ_f%d_s'%i,fx0,fx1,fy0,fy1,z1-FL,z1,m_cx,cA)
    cx('SAJ_vidro_%d'%i,(fx0+fx1)*0.5-0.002,(fx0+fx1)*0.5+0.002,fy0+FL*0.6,fy1-FL*0.6,z0+0.03,z1-0.027,m_vd,cA)
losango('SAJ_grade','x',XO-0.034,XO-0.022,JY0,JY1,JZ0,JZ1,0.190,1.583,0.0052,m_gr,cA,moldura=0.009)

# ---------- PORTA DE ENTRADA (fechada; dobradica do lado do fundo, abre pra dentro) ----------
DX0=XI-0.006; DX1=XI+0.070; LM=0.045
cx('SAD_req_e',XI,XO+0.002,PY0-JF,PY0,0.0,PZ1+JF,m_lar,cA)
cx('SAD_req_d',XI,XO+0.002,PY1,PY1+JF,0.0,PZ1+JF,m_lar,cA)
cx('SAD_req_t',XI,XO+0.002,PY0,PY1,PZ1,PZ1+JF,m_lar,cA)
cb('SAD_marco_e',DX0,DX1,PY0,PY0+LM,0.0,PZ1,m_cx,cA)
cb('SAD_marco_d',DX0,DX1,PY1-LM,PY1,0.0,PZ1,m_cx,cA)
cb('SAD_marco_t',DX0,DX1,PY0,PY1,PZ1-LM,PZ1,m_cx,cA)
cb('SAD_soleira',XI-0.004,XO+0.02,PY0-JF,PY1+JF,0.0,0.018,m_pe,cA,(0.003,2))
fy0,fy1=PY0+LM+0.003,PY1-LM-0.003; fx0,fx1=XI+0.006,XI+0.041; fz0,fz1=0.022,PZ1-LM-0.003
S7=0.07
cb('SAD_f_e',fx0,fx1,fy0,fy0+S7,fz0,fz1,m_cx,cA)
cb('SAD_f_d',fx0,fx1,fy1-S7,fy1,fz0,fz1,m_cx,cA)
cb('SAD_f_i',fx0,fx1,fy0,fy1,fz0,0.105,m_cx,cA)
cb('SAD_f_m0',fx0,fx1,fy0,fy1,0.44,0.50,m_cx,cA)
cb('SAD_f_m1',fx0,fx1,fy0,fy1,1.19,1.25,m_cx,cA)
cb('SAD_f_s',fx0,fx1,fy0,fy1,1.895,fz1,m_cx,cA)
cx('SAD_almofada',fx0+0.010,fx1-0.010,fy0+S7-0.004,fy1-S7+0.004,0.10,0.445,m_cx,cA)
gx=(fx0+fx1)*0.5
cx('SAD_vidro_0',gx-0.0025,gx+0.0025,fy0+S7-0.006,fy1-S7+0.006,0.495,1.195,m_amb,cA)
cx('SAD_vidro_1',gx-0.0025,gx+0.0025,fy0+S7-0.006,fy1-S7+0.006,1.245,1.90,m_amb,cA)
losango('SAD_grade_0','x',gx+0.006,gx+0.014,fy0+S7,fy1-S7,0.50,1.19,0.18,2.0,0.004,m_gr,cA,ac=AC,zc_=ZCG)
losango('SAD_grade_1','x',gx+0.006,gx+0.014,fy0+S7,fy1-S7,1.25,1.895,0.18,2.0,0.004,m_gr,cA,ac=AC,zc_=ZCG)
hy=fy1-S7*0.5
cb('SAD_espelho',fx0-0.005,fx0,hy-0.018,hy+0.018,0.95,1.11,m_pto,cA,(0.002,2))
tubo('SAD_mac_eixo',(fx0-0.004,hy,1.045),(fx0-0.046,hy,1.045),0.009,m_pto,cA,segs=14)
tubo('SAD_mac_alav',(fx0-0.042,hy+0.006,1.045),(fx0-0.042,hy-0.115,1.045),0.0085,m_pto,cA,segs=14)
tubo('SAD_cilindro',(fx0-0.004,hy,0.985),(fx0-0.012,hy,0.985),0.008,m_bz,cA,segs=12)

# ---------- COZINHA AO FUNDO ----------
KY=4.80
kx0,kx1=-0.22,0.50
cb('COZ_pt_marco_e',kx0,kx0+0.045,KY-0.004,KY+0.07,0.0,2.10,m_cx,cL)
cb('COZ_pt_marco_d',kx1-0.045,kx1,KY-0.004,KY+0.07,0.0,2.10,m_cx,cL)
cb('COZ_pt_marco_t',kx0,kx1,KY-0.004,KY+0.07,2.055,2.10,m_cx,cL)
lx0,lx1=kx0+0.048,kx1-0.048; ly0,ly1=KY+0.008,KY+0.043
cb('COZ_pt_f_e',lx0,lx0+0.07,ly0,ly1,0.015,2.052,m_cx,cL)
cb('COZ_pt_f_d',lx1-0.07,lx1,ly0,ly1,0.015,2.052,m_cx,cL)
cb('COZ_pt_f_i',lx0,lx1,ly0,ly1,0.015,0.11,m_cx,cL)
cb('COZ_pt_f_m',lx0,lx1,ly0,ly1,0.93,1.00,m_cx,cL)
cb('COZ_pt_f_s',lx0,lx1,ly0,ly1,1.98,2.052,m_cx,cL)
cx('COZ_pt_almofada',lx0+0.066,lx1-0.066,ly0+0.010,ly1-0.010,0.10,0.935,m_cx,cL)
cx('COZ_pt_vidro',lx0+0.064,lx1-0.064,(ly0+ly1)/2-0.002,(ly0+ly1)/2+0.002,0.995,1.985,m_vd,cL)
losango('COZ_pt_grade','y',ly1+0.004,ly1+0.012,lx0+0.07,lx1-0.07,1.00,1.98,0.19,1.583,0.0048,m_gr,cL,moldura=0.006)
tubo('COZ_pt_mac',(lx0+0.035,ly0,1.02),(lx0+0.035,ly0-0.045,1.02),0.020,m_pto,cL,segs=16)
wx0,wx1,wz0,wz1=-1.45,-0.45,1.10,2.05
cb('COZ_jn_marco_e',wx0,wx0+0.04,KY-0.004,KY+0.07,wz0,wz1,m_cx,cL)
cb('COZ_jn_marco_d',wx1-0.04,wx1,KY-0.004,KY+0.07,wz0,wz1,m_cx,cL)
cb('COZ_jn_marco_i',wx0,wx1,KY-0.004,KY+0.07,wz0,wz0+0.04,m_cx,cL)
cb('COZ_jn_marco_s',wx0,wx1,KY-0.004,KY+0.07,wz1-0.04,wz1,m_cx,cL)
cb('COZ_jn_mont',(wx0+wx1)/2-0.025,(wx0+wx1)/2+0.025,KY+0.01,KY+0.05,wz0,wz1,m_cx,cL)
cx('COZ_jn_vidro',wx0+0.03,wx1-0.03,KY+0.028,KY+0.032,wz0+0.03,wz1-0.03,m_vd,cL)
losango('COZ_jn_grade','y',KY+0.085,KY+0.095,wx0,wx1,wz0,wz1,0.19,1.583,0.0048,m_gr,cL,moldura=0.008)
cb('COZ_jn_peitoril',wx0-0.04,wx1+0.04,KY-0.03,KY+0.0005,wz0-0.03,wz0,m_pe,cL,(0.003,2))
obj('COZ_fundo',[(-2.6,5.6,-0.3),(1.4,5.6,-0.3),(1.4,5.6,3.2),(-2.6,5.6,3.2)],[(0,1,2,3)],m_cla,cL)
cb('COZ_banc_tampo',-2.60,-0.32,4.17,KY,0.875,0.905,m_gra,cL,(0.003,2))
cb('COZ_banc_frontao',-2.60,-0.32,KY-0.02,KY,0.905,0.975,m_gra,cL,(0.002,2))
cx('COZ_banc_corpo',-2.60,-0.34,4.21,KY,0.10,0.875,m_arm,cL)
cx('COZ_banc_rodape',-2.60,-0.34,4.27,KY,0.0,0.10,m_pto,cL)
for k,xk in enumerate((-2.035,-1.47,-0.905)):
    cx('COZ_banc_fresta_%d'%k,xk-0.002,xk+0.002,4.2085,4.2105,0.115,0.86,m_pto,cL)
for k,xk in enumerate((-2.09,-1.98,-0.96,-0.85)):
    cb('COZ_banc_pux_%d'%k,xk-0.006,xk+0.006,4.185,4.21,0.70,0.82,m_cx,cL,(0.002,2))

# ---------- INTERFONE, CAMPAINHA, PLACAS ----------
YV=YF-PL
cb('DET_interf_base',2.065,2.150,YV-0.030,YV,1.33,1.53,m_plc,cDt,(0.006,3))
cb('DET_interf_fone',2.072,2.120,YV-0.056,YV-0.028,1.342,1.522,m_plc,cDt,(0.010,3))
pts=[(2.105,YV-0.030,1.335),(2.118,YV-0.018,1.05),(2.150,YV-0.012,0.75),(2.215,YV-0.010,0.42),(2.245,YV-0.009,0.33)]
for k in range(len(pts)-1): tubo('DET_interf_fio_%d'%k,pts[k],pts[k+1],0.0022,m_fio,cDt,segs=8)
placa('DET_tom_vao','y',YV,-1,2.25,0.30,m_plc,cDt)
XP=XR-PL
cb('DET_camp_base',XP-0.028,XP,-2.355,-2.275,1.36,1.55,m_plc,cDt,(0.006,3))
cb('DET_camp_fone',XP-0.050,XP-0.026,-2.345,-2.300,1.372,1.540,m_plc,cDt,(0.009,3))
placa('DET_tom_jan','x',XP,-1,-2.315,0.34,m_plc,cDt)
YKc=YK-PL
placa('DET_cop_int_0','y',YKc,-1,0.80,1.22,m_plc,cDt)
placa('DET_cop_int_1','y',YKc,-1,0.885,1.22,m_plc,cDt)
cb('DET_cop_caixa',1.565,1.675,YKc-0.042,YKc,1.495,1.605,m_plc,cDt,(0.004,2))
cb('DET_cop_caixa_tampa',1.572,1.668,YKc-0.047,YKc-0.040,1.50,1.56,m_plc,cDt,(0.002,2))

# ---------- VENTILADORES DE TETO ----------
ventilador('VNT_sala',VENT,zc(VENT[0]),2.56,25.0,cDt,m_bz,m_hst,m_gl,m_md)
ventilador('VNT_copa',(0.83,1.23),HC,2.85,55.0,cDt,m_bz,m_hst,m_gl,m_md)

# ---------- SOFA PRETO (como esta hoje, embaixo da janela) ----------
SX0,SX1=1.50,2.54; SY0,SY1=-2.35,-0.25
cb('SOF_base',SX0+0.03,SX1-0.02,SY0+0.02,SY1-0.02,0.045,0.25,m_sof,cM,(0.02,3))
cb('SOF_encosto_est',2.40,SX1,SY0+0.01,SY1-0.01,0.045,0.80,m_sof,cM,(0.035,4))
for k,yc_ in enumerate((SY0+0.085,SY1-0.085)):
    sq('SOF_braco_%d'%k,((SX0+SX1)/2,yc_,0.345),(0.52,0.085,0.30),0.30,0.22,m_sof,cM)
la=(SY1-SY0-0.34)/2
for k in range(2):
    yc_=SY0+0.17+la*(k+0.5)
    sq('SOF_assento_%d'%k,(1.865,yc_,0.335),(0.375,la/2-0.004,0.105),0.42,0.28,m_sof,cM)
    sq('SOF_encosto_%d'%k,(2.33,yc_,0.655),(0.175,la/2-0.006,0.245),0.45,0.30,m_sof,cM)
for k,(px,py) in enumerate(((SX0+0.08,SY0+0.08),(SX0+0.08,SY1-0.08),(SX1-0.08,SY0+0.08),(SX1-0.08,SY1-0.08))):
    tubo('SOF_pe_%d'%k,(px,py,0.0),(px,py,0.05),0.022,m_pto,cM,segs=14)

# ---------- ESTANTE PRETA (como esta hoje, na parede da escada) ----------
EX0,EX1=XL+PL+0.002,XL+PL+0.342; EY0,EY1=-2.18,-1.28; EHT=0.78; tb=0.015; bvm=(0.0012,2)
cb('ATU_est_lat_0',EX0,EX1,EY0,EY0+tb,0.0,EHT-tb,m_mdf,cM,bvm)
cb('ATU_est_lat_1',EX0,EX1,EY1-tb,EY1,0.0,EHT-tb,m_mdf,cM,bvm)
cb('ATU_est_tampo',EX0,EX1+0.005,EY0-0.004,EY1+0.004,EHT-tb,EHT,m_mdf,cM,bvm)
cb('ATU_est_base',EX0,EX1-0.003,EY0+tb,EY1-tb,0.055,0.055+tb,m_mdf,cM,bvm)
cb('ATU_est_rodape',EX0,EX1-0.02,EY0+tb,EY1-tb,0.0,0.055,m_mdf,cM,bvm)
cb('ATU_est_div',EX0,EX1-0.003,-1.745,-1.73,0.07,EHT-tb,m_mdf,cM,bvm)
cb('ATU_est_prat',EX0,EX1-0.003,-1.73,EY1-tb,0.40,0.415,m_mdf,cM,bvm)
cx('ATU_est_fundo',EX0,EX0+0.004,EY0+tb,EY1-tb,0.07,EHT-tb,m_mdf,cM)

# ---------- FAIXA VERDE na parede do fundo (como aparece na foto de dia) ----------
YG=YB+PL+0.0012
random.seed(5)
xa,xb=XL+PL+0.0005,0.60; za,zb=RD+0.002,1.12
cont=[(xa,za),(xb+0.01,za)]
for i in range(1,9): cont.append((xb+random.uniform(-0.025,0.02),za+(zb-za)*i/9.0))
for i in range(27):
    x=xb-(xb-xa)*i/26.0
    cont.append((x,zb+random.uniform(-0.018,0.018)+0.012*math.sin(i*0.9)))
obj('ATU_verde',[(x,YG,z) for (x,z) in cont],[tuple(range(len(cont)))],m_vrd,cP)

# ---------- LADO DE FORA ----------
parede('EXT_sala_frente','x',XO+0.001,XO+0.004,YB-TE,TF,3.7,[(JY0-JF,JY1+JF,JZ0-JF,JZ1+JF),(PY0-JF,PY1+JF,-0.33,PZ1+JF)],m_lar,cL,zb=-0.33)
cx('EXT_sala_retorno',XW+TE,XO+0.004,TF+0.001,TF+0.004,-0.33,3.7,m_lar,cL)
parede('EXT_copa_frente','x',XW+TE+0.001,XW+TE+0.004,TF,YK+0.4,3.4,[(CJY0,CJY1,CJZ0,CJZ1)],m_lar,cL,zb=-0.33)
corte={}
for nm in ['ARX_telhado','ARX_testeira']+['ARX_ripa_%d'%k for k in range(7)]:
    corte[nm]=corta_y(nm,TF+OY)
for k in range(5): apaga('ARX_caibro_%02d'%k)
for nm in ('ARX_croton_2','ARX_crotonv_2','ARX_vaso_2'):
    o=D.objects.get(nm)
    if o:
        for v in o.data.vertices:
            v.co.x+=0.55; v.co.y+=-1.05
        o.data.update()

# ---------- LUZ DE DIA (primeiro ajuste) ----------
luz('LGT_sal_ceu','AREA',70.0,(XO+0.30,YM,1.72),rot=(90,0,90),tam=(1.30,1.40),cor=(1.0,0.96,0.90))
luz('LGT_sal_reb','AREA',16.0,(XL+0.25,-1.9,1.45),rot=(90,0,-90),tam=(2.6,2.0),cor=(1.0,0.90,0.80))
luz('LGT_sal_teto','AREA',14.0,(0.9,-1.85,3.05),rot=(0,0,0),tam=(2.2,2.6),cor=(1.0,0.95,0.88))
D.objects['LGT_sal_vent'].data.energy=0.0; D.objects['LGT_cop_vent'].data.energy=0.0
D.objects['LGT_are_sol'].data.energy=2.0

# ---------- CAMERAS ----------
camera('CAM_sala_a',(-0.36,-3.36,1.45),-27.0,lente=22.0)
camera('CAM_sala_b',(0.55,0.75,1.45),-171.0,lente=22.0)
camera('CAM_sala_c',(2.28,-3.30,1.45),27.0,lente=22.0)
camera('CAM_copa_a',(1.05,-2.30,1.45),-3.0,lente=24.0)

novos=sorted(o.name for o in D.objects if o.name not in antes)
pref={}
for n in novos: pref[n.split('_')[0]]=pref.get(n.split('_')[0],0)+1
result={'novos':len(novos),'por_prefixo':pref,'corte':corte,'total':len(D.objects)}
