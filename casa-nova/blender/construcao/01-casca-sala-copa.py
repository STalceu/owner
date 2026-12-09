# Casca nova da sala e da copa em cima das medidas de foto (revisao 85 -> 86)
# Roda dentro do Blender, em cima da revisao 85 do projeto. Fica aqui como registro:
# o arquivo casa-nova-rev90.blend ja tem tudo isto aplicado.

import bpy
LIB = r'''
import bpy, bmesh, math
from mathutils import Vector, Matrix
D=bpy.data; S=bpy.context.scene
# referencial das fotos: origem na jamba esquerda do vao (face da sala); +X = parede da janela; +Y = copa; Z = cima
OX,OY=60.37,-1.23
PL=0.008; RD=0.07; BT=0.016; ST=0.016; JF=0.010
SL=(3.71-2.88)/3.29
def zc(x): return 3.71-SL*(x+0.72)
XL,XR,YB,YF=-0.72,2.57,-3.65,0.0
TF,TE,REV=0.12,0.15,0.27
XS,XW,YK,HC=-0.20,1.85,2.34,2.97
VX0,VX1,VZ=0.0,1.85,2.08
EY,EH=-0.86,0.1725
RX=[-0.05,-0.27,-0.49,-0.71]
AY0,AY1,AZ0,AZ1=-0.67,0.0,0.69,2.67
JY0,JY1,JZ0,JZ1=-2.03,-0.68,0.985,2.42
PY0,PY1,PZ1=-3.31,-2.60,2.01
CJY0,CJY1,CJZ0,CJZ1=0.73,1.73,0.98,2.28
KX0,KX1,KZ1=-0.20,0.60,2.04
VENT=(0.895,-1.87)

def colecao(nome):
    c=D.collections.get(nome)
    if c is None:
        c=D.collections.new(nome); S.collection.children.link(c)
    return c

def apaga(nome):
    o=D.objects.get(nome)
    if o is None: return
    dt=o.data
    D.objects.remove(o, do_unlink=True)
    try:
        if dt is not None and dt.users==0:
            if isinstance(dt,bpy.types.Mesh): D.meshes.remove(dt)
            elif isinstance(dt,bpy.types.Light): D.lights.remove(dt)
            elif isinstance(dt,bpy.types.Camera): D.cameras.remove(dt)
    except Exception: pass

def obj(nome, vs, fs, m, col, bevel=None, suave=False, mundo=False):
    apaga(nome)
    me=D.meshes.new(nome)
    if not mundo: vs=[(v[0]+OX, v[1]+OY, v[2]) for v in vs]
    me.from_pydata(vs,[],fs); me.update()
    bm=bmesh.new(); bm.from_mesh(me)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    bm.to_mesh(me); bm.free(); me.update()
    ob=D.objects.new(nome, me); col.objects.link(ob)
    if m is not None: me.materials.append(m)
    if bevel:
        md=ob.modifiers.new("Chanfro",'BEVEL'); md.width=bevel[0]; md.segments=bevel[1]; md.limit_method='ANGLE'
        try: md.harden_normals=True
        except Exception: pass
    if suave:
        for p in me.polygons: p.use_smooth=True
    return ob

def cx(nome,x0,x1,y0,y1,z0,z1,m,col,bevel=None,mundo=False):
    x0,x1=min(x0,x1),max(x0,x1); y0,y1=min(y0,y1),max(y0,y1); z0,z1=min(z0,z1),max(z0,z1)
    vs=[(x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0),(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)]
    fs=[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)]
    return obj(nome,vs,fs,m,col,bevel=bevel,mundo=mundo)

def prismas(eixo,p0,p1,a0,a1,zb,ztop,furos):
    zt=ztop if callable(ztop) else (lambda a: ztop)
    cuts=sorted({a0,a1}|{c for f in furos for c in (f[0],f[1]) if a0+1e-6<c<a1-1e-6})
    vs=[]; fs=[]
    def hexa(aa,ab,zb0,zta,ztb):
        i=len(vs)
        for (a,zz) in ((aa,zta),(ab,ztb)):
            for p in (p0,p1):
                for z in (zb0,zz):
                    vs.append((p,a,z) if eixo=='x' else (a,p,z))
        fs.extend([(i,i+1,i+3,i+2),(i+4,i+6,i+7,i+5),(i,i+4,i+5,i+1),(i+2,i+3,i+7,i+6),(i,i+2,i+6,i+4),(i+1,i+5,i+7,i+3)])
    for k in range(len(cuts)-1):
        aa,ab=cuts[k],cuts[k+1]; am=0.5*(aa+ab)
        hs=sorted([(f[2],f[3]) for f in furos if f[0]-1e-6<=am<=f[1]+1e-6])
        z=zb
        for (h0,h1) in hs:
            if h0-z>1e-5: hexa(aa,ab,z,h0,h0)
            z=max(z,h1)
        if min(zt(aa),zt(ab))-z>1e-5: hexa(aa,ab,z,zt(aa),zt(ab))
    return vs,fs

def parede(nome,eixo,p0,p1,a0,a1,ztop,furos,m,col,zb=0.0):
    vs,fs=prismas(eixo,min(p0,p1),max(p0,p1),a0,a1,zb,ztop,furos)
    return obj(nome,vs,fs,m,col)

def tubo(nome,A,B,r,m,col,segs=20,tampa=True,suave=True,mundo=False):
    A=Vector(A); B=Vector(B); d=(B-A); d.normalize()
    u=d.orthogonal().normalized(); v=d.cross(u).normalized()
    vs=[]; fs=[]
    for k in range(segs):
        an=2*math.pi*k/segs; o=u*(math.cos(an)*r)+v*(math.sin(an)*r)
        vs.append(tuple(A+o)); vs.append(tuple(B+o))
    for k in range(segs):
        b=2*k; nb=2*((k+1)%segs); fs.append((b,nb,nb+1,b+1))
    if tampa:
        fs.append(tuple(2*k for k in range(segs))[::-1]); fs.append(tuple(2*k+1 for k in range(segs)))
    ob=obj(nome,vs,fs,m,col,mundo=mundo)
    if suave:
        for p in ob.data.polygons:
            if len(p.vertices)==4: p.use_smooth=True
    return ob

def torno(nome,cxy,perfil,m,col,segs=24,suave=True):
    vs=[]; fs=[]; n=len(perfil)
    for k in range(segs):
        an=2*math.pi*k/segs; c,s=math.cos(an),math.sin(an)
        for (r,z) in perfil: vs.append((cxy[0]+r*c, cxy[1]+r*s, z))
    for k in range(segs):
        b=k*n; nb=((k+1)%segs)*n
        for j in range(n-1): fs.append((b+j,nb+j,nb+j+1,b+j+1))
    fs.append(tuple(k*n for k in range(segs))[::-1]); fs.append(tuple(k*n+n-1 for k in range(segs)))
    ob=obj(nome,vs,fs,m,col)
    if suave:
        for p in ob.data.polygons:
            if len(p.vertices)==4: p.use_smooth=True
    return ob

def _base(nome,novo):
    m=D.materials.get(nome)
    if m is not None and not novo: return m,None,None
    if m is None: m=D.materials.new(nome)
    m.use_nodes=True; nt=m.node_tree; nt.nodes.clear()
    o=nt.nodes.new('ShaderNodeOutputMaterial'); b=nt.nodes.new('ShaderNodeBsdfPrincipled')
    nt.links.new(b.outputs['BSDF'],o.inputs['Surface'])
    return m,nt,b

def mat_s(nome,cor,rug,met=0.0,coat=0.0,var=0.06,esc=55.0,novo=False):
    m,nt,b=_base(nome,novo)
    if nt is None: return m
    b.inputs['Base Color'].default_value=(cor[0],cor[1],cor[2],1)
    b.inputs['Metallic'].default_value=met
    if var>0:
        nz=nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=esc
        mr=nt.nodes.new('ShaderNodeMapRange')
        mr.inputs['To Min'].default_value=max(0.02,rug-var); mr.inputs['To Max'].default_value=min(1.0,rug+var)
        nt.links.new(nz.outputs[0],mr.inputs[0]); nt.links.new(mr.outputs[0],b.inputs['Roughness'])
    else:
        b.inputs['Roughness'].default_value=rug
    if coat and 'Coat Weight' in b.inputs: b.inputs['Coat Weight'].default_value=coat
    m.diffuse_color=(cor[0],cor[1],cor[2],1)
    return m

def mat_bicolor(nome,baixo,cima,corte=1.56,rmin=0.80,rmax=0.92,novo=False):
    m,nt,b=_base(nome,novo)
    if nt is None: return m
    g=nt.nodes.new('ShaderNodeNewGeometry'); sp=nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(g.outputs['Position'],sp.inputs[0])
    gt=nt.nodes.new('ShaderNodeMath'); gt.operation='GREATER_THAN'; gt.name='CORTE'; gt.inputs[1].default_value=corte
    nt.links.new(sp.outputs['Z'],gt.inputs[0])
    mx=nt.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.name='BICOLOR'
    mx.inputs[6].default_value=(baixo[0],baixo[1],baixo[2],1); mx.inputs[7].default_value=(cima[0],cima[1],cima[2],1)
    nt.links.new(gt.outputs[0],mx.inputs[0]); nt.links.new(mx.outputs[2],b.inputs['Base Color'])
    nz=nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=14.0; nz.inputs['Detail'].default_value=3.0
    mr=nt.nodes.new('ShaderNodeMapRange'); mr.inputs['To Min'].default_value=rmin; mr.inputs['To Max'].default_value=rmax
    nt.links.new(nz.outputs[0],mr.inputs[0]); nt.links.new(mr.outputs[0],b.inputs['Roughness'])
    n2=nt.nodes.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=260.0; n2.inputs['Detail'].default_value=4.0
    nt.links.new(g.outputs['Position'],n2.inputs['Vector'])
    bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=0.10; bp.inputs['Distance'].default_value=0.0008
    nt.links.new(n2.outputs[0],bp.inputs['Height']); nt.links.new(bp.outputs['Normal'],b.inputs['Normal'])
    b.inputs['Specular IOR Level'].default_value=0.35
    m.diffuse_color=(baixo[0],baixo[1],baixo[2],1)
    return m

def mat_piso(nome,lado,x0,y0,c_esc,c_med,c_cla,rmin,rmax,var=0.26,junta_l=0.006,novo=False):
    m,nt,bb=_base(nome,novo)
    if nt is None: return m
    def mn(op,a=None,b=None):
        n=nt.nodes.new('ShaderNodeMath'); n.operation=op
        for i,v in enumerate((a,b)):
            if v is None: continue
            if isinstance(v,(int,float)): n.inputs[i].default_value=v
            else: nt.links.new(v,n.inputs[i])
        return n.outputs[0]
    geo=nt.nodes.new('ShaderNodeNewGeometry'); sep=nt.nodes.new('ShaderNodeSeparateXYZ')
    nt.links.new(geo.outputs['Position'],sep.inputs[0])
    ua=mn('DIVIDE',mn('SUBTRACT',sep.outputs['X'],x0),lado)
    ub=mn('DIVIDE',mn('SUBTRACT',sep.outputs['Y'],y0),lado)
    def junta(u):
        r=nt.nodes.new('ShaderNodeValToRGB'); nt.links.new(mn('FRACT',u),r.inputs[0])
        e=r.color_ramp.elements
        e[0].position=0.0; e[0].color=(0.45,0.45,0.45,1)
        e[1].position=junta_l; e[1].color=(1,1,1,1)
        r.color_ramp.elements.new(1.0-junta_l).color=(1,1,1,1)
        r.color_ramp.elements.new(1.0).color=(0.45,0.45,0.45,1)
        return r.outputs[0]
    jt=mn('MULTIPLY',junta(ua),junta(ub))
    nz=nt.nodes.new('ShaderNodeTexNoise')
    nz.inputs['Scale'].default_value=9.0; nz.inputs['Detail'].default_value=9.0
    nz.inputs['Roughness'].default_value=0.58; nz.inputs['Distortion'].default_value=1.6
    hsh=mn('ADD',mn('MULTIPLY',mn('FLOOR',ua),12.9898),mn('MULTIPLY',mn('FLOOR',ub),78.233))
    rnd=mn('FRACT',mn('MULTIPLY',mn('SINE',hsh),43758.5453))
    val=mn('MULTIPLY',mn('ADD',mn('MULTIPLY',nz.outputs[0],1.0-var),mn('MULTIPLY',rnd,var)),jt)
    rm=nt.nodes.new('ShaderNodeValToRGB'); nt.links.new(val,rm.inputs[0])
    el=rm.color_ramp.elements
    el[0].position=0.10; el[0].color=(c_esc[0],c_esc[1],c_esc[2],1)
    el[1].position=0.95; el[1].color=(c_cla[0],c_cla[1],c_cla[2],1)
    rm.color_ramp.elements.new(0.55).color=(c_med[0],c_med[1],c_med[2],1)
    nt.links.new(rm.outputs[0],bb.inputs['Base Color'])
    mr=nt.nodes.new('ShaderNodeMapRange'); mr.inputs['To Min'].default_value=rmin; mr.inputs['To Max'].default_value=rmax
    nt.links.new(nz.outputs[0],mr.inputs[0]); nt.links.new(mr.outputs[0],bb.inputs['Roughness'])
    bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=0.10; bp.inputs['Distance'].default_value=0.001
    nt.links.new(jt,bp.inputs['Height']); nt.links.new(bp.outputs['Normal'],bb.inputs['Normal'])
    bb.inputs['Specular IOR Level'].default_value=0.6
    m.diffuse_color=(c_med[0],c_med[1],c_med[2],1)
    return m

def mat_azulejo(nome,larg=0.60,alt=0.30,cor=(0.84,0.85,0.84),rej=(0.55,0.55,0.54),rug=0.12,novo=False):
    m,nt,b=_base(nome,novo)
    if nt is None: return m
    g=nt.nodes.new('ShaderNodeNewGeometry'); sp=nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(g.outputs['Position'],sp.inputs[0])
    ad=nt.nodes.new('ShaderNodeMath'); ad.operation='ADD'
    nt.links.new(sp.outputs['X'],ad.inputs[0]); nt.links.new(sp.outputs['Y'],ad.inputs[1])
    cb=nt.nodes.new('ShaderNodeCombineXYZ'); nt.links.new(ad.outputs[0],cb.inputs[0]); nt.links.new(sp.outputs['Z'],cb.inputs[1])
    t=nt.nodes.new('ShaderNodeTexBrick'); t.offset=0.0
    t.inputs['Scale'].default_value=1.0; t.inputs['Row Height'].default_value=alt; t.inputs['Brick Width'].default_value=larg
    t.inputs['Mortar Size'].default_value=0.0025; t.inputs['Mortar Smooth'].default_value=0.1; t.inputs['Bias'].default_value=0.0
    t.inputs['Color1'].default_value=(cor[0],cor[1],cor[2],1); t.inputs['Color2'].default_value=(cor[0]*0.97,cor[1]*0.97,cor[2]*0.97,1)
    t.inputs['Mortar'].default_value=(rej[0],rej[1],rej[2],1)
    nt.links.new(cb.outputs[0],t.inputs['Vector']); nt.links.new(t.outputs[0],b.inputs['Base Color'])
    b.inputs['Roughness'].default_value=rug
    m.diffuse_color=(cor[0],cor[1],cor[2],1)
    return m

def luz(nome,tipo,en,loc,rot=(0,0,0),tam=(1.0,1.0),cor=(1,1,1),raio=0.05,ang=None,mundo=False):
    apaga(nome)
    l=D.lights.new(nome,tipo); l.energy=en; l.color=cor
    if tipo=='AREA':
        l.shape='RECTANGLE'; l.size,l.size_y=tam
    if tipo=='POINT': l.shadow_soft_size=raio
    if tipo=='SUN' and ang is not None: l.angle=math.radians(ang)
    ob=D.objects.new(nome,l); colecao('RIG').objects.link(ob)
    ob.location=loc if mundo else (loc[0]+OX,loc[1]+OY,loc[2])
    ob.rotation_euler=tuple(math.radians(a) for a in rot)
    return ob

def camera(nome,loc,rz,lente=24.0,shift_y=0.0,rx=90.0,mundo=False):
    apaga(nome)
    c=D.cameras.new(nome); c.lens=lente; c.sensor_width=36.0; c.shift_y=shift_y; c.clip_start,c.clip_end=0.05,500.0
    ob=D.objects.new(nome,c); colecao('RIG').objects.link(ob)
    ob.location=loc if mundo else (loc[0]+OX,loc[1]+OY,loc[2])
    ob.rotation_euler=(math.radians(rx),0.0,math.radians(rz))
    return ob

def camera_m(nome,C,M,lente):
    apaga(nome)
    c=D.cameras.new(nome); c.lens=lente; c.sensor_width=36.0; c.sensor_fit='AUTO'; c.clip_start,c.clip_end=0.05,500.0
    ob=D.objects.new(nome,c); colecao('RIG').objects.link(ob)
    ob.matrix_world=Matrix(((M[0][0],M[0][1],M[0][2],C[0]+OX),(M[1][0],M[1][1],M[1][2],C[1]+OY),(M[2][0],M[2][1],M[2][2],C[2]),(0,0,0,1)))
    return ob

def render(cam,arq,rx=1000,ry=667,amostras=8):
    S.camera=D.objects[cam]
    S.render.engine='BLENDER_EEVEE'
    S.render.image_settings.media_type='IMAGE'; S.render.image_settings.file_format='PNG'
    S.render.resolution_x,S.render.resolution_y,S.render.resolution_percentage=rx,ry,100
    S.eevee.taa_render_samples=amostras
    t=artifacts.file(name=arq, media_type="image/png")
    S.render.filepath=t.path; bpy.ops.render.render(write_still=True); t.publish()
'''
D=bpy.data
txt=D.texts.get('CASA_lib') or D.texts.new('CASA_lib')
txt.clear(); txt.write(LIB); txt.use_fake_user=True
exec(LIB, globals())

# ================= 1. demolicao da sala e da copa antigas =================
PREF=('SLA_','SLP_','SLD_','SLB_','SLE_','SLN_','SLM_','ARA_','ARP_','ARQ_','ARB_','ARD_','ARL_',
      'CAM_sala','CAM_are_','CAM_copa_vao','LGT_sala_','LGT_alem_','LGT_are_sala','LGT_are_coz')
n_del=0
for nm in [o.name for o in D.objects if o.name.startswith(PREF)]:
    apaga(nm); n_del+=1
for nm in [c.name for c in D.collections if c.name.startswith('SALA')]:
    c=D.collections.get(nm)
    if c is not None and len(c.all_objects)==0: D.collections.remove(c)

cC=colecao('SC_casca'); cP=colecao('SC_pintura'); cE=colecao('SC_escada'); cA=colecao('SC_aberturas'); cB=colecao('SC_alem')
m_estr=D.materials['ARE_estrutura']; m_par=D.materials['ARE_parede']; m_bran=D.materials['ARE_branco']
m_teto=D.materials['ARE_teto']; m_pedra=D.materials['ARE_pedra_mosaico']
m_bi=mat_bicolor('SAL_bicolor',(0.43,0.145,0.08),(0.76,0.58,0.43))
m_tsal=mat_s('SAL_teto',(0.76,0.58,0.43),0.90,var=0.04,esc=14.0)
m_piso=mat_piso('CSA_piso61',0.614,60.87,-0.886,(0.69,0.68,0.66),(0.845,0.84,0.825),(0.95,0.948,0.94),0.035,0.085)
m_marm=mat_s('ESC_marmore',(0.84,0.83,0.81),0.14,coat=0.3,var=0.05,esc=9.0)
m_corr=mat_s('ESC_esmalte_br',(0.84,0.84,0.83),0.32,coat=0.2)
m_palha=mat_s('COR_palha',(0.80,0.69,0.42),0.85,var=0.05,esc=14.0)
m_cpiso=mat_s('COR_piso_bege',(0.66,0.56,0.43),0.25,var=0.08,esc=20.0)
m_azu=mat_azulejo('COZ_azulejo')

# ================= 2. SALA: estrutura =================
parede('SAL_e_esc','x',XL-REV,XL,YB,YF,zc(XL)+0.10,[(AY0-PL,AY1,AZ0,AZ1+PL)],m_estr,cC)
parede('SAL_e_jan','x',XR,XR+TE,YB,YF,zc(XR)+0.10,[(JY0-JF,JY1+JF,JZ0-0.045,JZ1+JF),(PY0-JF,PY1+JF,0.0,PZ1+JF)],m_estr,cC)
parede('SAL_e_fun','y',YB-TE,YB,XL-REV,XR+TE,lambda x: zc(x)+0.10,[],m_estr,cC)
parede('SAL_e_vao','y',YF,YF+TF,XL-REV,XR+TE,lambda x: zc(x)+0.10,[(VX0-PL,VX1,0.0,VZ+PL)],m_estr,cC)
x0,x1=XL-REV,XR+TE; y0,y1=YB-TE,YF+TF
obj('SAL_teto',[(x0,y0,zc(x0)),(x1,y0,zc(x1)),(x1,y1,zc(x1)),(x0,y1,zc(x0)),
                (x0,y0,zc(x0)+0.12),(x1,y0,zc(x1)+0.12),(x1,y1,zc(x1)+0.12),(x0,y1,zc(x0)+0.12)],
    [(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)],m_tsal,cC)
cx('SAL_piso',XL-REV,XR+TE,YB-TE,YF,-0.05,0.0,m_piso,cC)

# ================= 3. SALA: pintura (pele de 8 mm) e rodape =================
parede('SAL_p_esc','x',XL,XL+PL,YB,YF,zc(XL+PL),[(AY0,AY1,AZ0,AZ1)],m_bi,cP)
parede('SAL_p_jan','x',XR-PL,XR,YB,YF,zc(XR-PL),[(JY0,JY1,JZ0-0.045,JZ1),(PY0,PY1,0.0,PZ1)],m_bi,cP)
parede('SAL_p_fun','y',YB,YB+PL,XL,XR,zc,[],m_bi,cP)
parede('SAL_p_vao','y',YF-PL,YF,XL,XR,zc,[(VX0,VX1-PL,0.0,VZ)],m_bi,cP)
parede('SAL_r_esc','x',XL,XL+BT,YB,EY,RD,[],m_bran,cP)
parede('SAL_r_jan','x',XR-BT,XR,YB,YF,RD,[(PY0,PY1,0.0,RD)],m_bran,cP)
parede('SAL_r_fun','y',YB,YB+BT,XL,XR,RD,[],m_bran,cP)
parede('SAL_r_vao','y',YF-BT,YF,VX1,XR,RD,[],m_bran,cP)
# requadro do vao da escada (pintura continua para dentro)
cx('SAL_p_rev_n',XL-REV,XL,AY0-PL,AY0,AZ0,AZ1,m_bi,cP)
cx('SAL_p_rev_f',XL-REV,XL,-PL,0.0,AZ0,AZ1,m_bi,cP)
cx('SAL_p_rev_t',XL-REV,XL,AY0-PL,0.0,AZ1,AZ1+PL,m_bi,cP)
# requadro do vao sala/copa: branco como a copa
cx('VAO_f_e',VX0-PL,VX0,YF,YF+TF,0.0,VZ+PL,m_par,cP)
cx('VAO_f_d',VX1-PL,VX1,YF,YF+TF,0.0,VZ,m_par,cP)
cx('VAO_f_t',VX0,VX1-PL,YF,YF+TF,VZ,VZ+PL,m_par,cP)

# ================= 4. COPA =================
parede('COP_e_ped','x',XS-TE,XS-ST,YF+TF,YK+TE,HC+0.10,[],m_estr,cC)
parede('COP_e_jan','x',XW,XW+TE,YF+TF,YK+TE,HC+0.10,[(CJY0,CJY1,CJZ0,CJZ1)],m_estr,cC)
parede('COP_e_coz','y',YK,YK+TE,XS-ST,XW,HC+0.10,[(XS-ST,KX1+PL,0.0,KZ1+PL)],m_estr,cC)
cx('COP_teto',XS-TE,XW+TE,YF+TF,YK+TE,HC,HC+0.12,m_teto,cC)
cx('COP_piso',XS-TE,XW+TE,YF,YK+TE,-0.05,0.0,m_piso,cC)
parede('COP_p_ped','x',XS-ST,XS,YF+TF,YK,HC,[],m_pedra,cP)
parede('COP_p_jan','x',XW-PL,XW,YF+TF,YK,HC,[(CJY0,CJY1,CJZ0,CJZ1)],m_par,cP)
parede('COP_p_coz','y',YK-PL,YK,XS,XW,HC,[(XS,KX1,0.0,KZ1)],m_par,cP)
parede('COP_p_vao','y',YF+TF,YF+TF+PL,XS,XW,HC,[(VX0,VX1-PL,0.0,VZ)],m_par,cP)
parede('COP_r_jan','x',XW-BT,XW,YF+TF,YK,RD,[],m_bran,cP)
parede('COP_r_coz','y',YK-BT,YK,KX1,XW,RD,[],m_bran,cP)
# passagem da cozinha (0,80 x 2,04, encostada na pedra)
cx('COZ_f_e',XS-ST,XS,YK,YK+TE,0.0,KZ1+PL,m_bran,cP)
cx('COZ_f_d',KX1,KX1+PL,YK,YK+TE,0.0,KZ1+PL,m_bran,cP)
cx('COZ_f_t',XS,KX1,YK,YK+TE,KZ1,KZ1+PL,m_bran,cP)
cx('COZ_soleira',XS,KX1,YK-0.01,YK+TE+0.01,-0.004,0.004,m_marm,cP,bevel=(0.002,2))

# ================= 5. ESCADA (4 espelhos de 17,25 cm, no canto) =================
NOSE=0.025; TT=0.03
for k in range(4):
    cx('ESC_bloco_%d'%k, XL, RX[k], EY, YF-PL, k*EH, (k+1)*EH-TT, m_bran, cE)
for k in range(3):
    cx('ESC_piso_%d'%k, XL+PL, RX[k]+NOSE, EY-0.015, YF-PL, (k+1)*EH-TT, (k+1)*EH, m_marm, cE, bevel=(0.004,2))
cx('ESC_piso_3a', XL+PL, RX[3]+NOSE, EY-0.015, YF-PL, 4*EH-TT, 4*EH, m_marm, cE, bevel=(0.004,2))
cx('ESC_piso_3b', XL-REV-0.06, XL+PL, AY0, -PL, 4*EH-TT, 4*EH, m_marm, cE)
RA=(XL+PL,-0.80,1.50); RB=(0.0,-0.80,1.03)
tubo('ESC_corrimao',RA,RB,0.028,m_corr,cE,segs=24)
def zr(x): return RB[2]+(RA[2]-RB[2])*(RB[0]-x)/(RB[0]-RA[0])
for i,xb in enumerate((-0.16,-0.38,-0.60)):
    zt_=(i+1)*EH
    cx('ESC_bal_%d'%i, xb-0.02, xb+0.02, -0.82, -0.78, zt_, zr(xb)-0.015, m_corr, cE, bevel=(0.003,2))
    cx('ESC_bal_base_%d'%i, xb-0.04, xb+0.04, -0.84, -0.76, zt_, zt_+0.006, m_corr, cE, bevel=(0.002,2))
# marco e folha da porta no topo da escada (folha aberta para o corredor)
FX0,FX1=XL-REV-0.05,XL-REV
cx('ESC_marco_n',FX0,FX1,AY0,AY0+0.05,AZ0,AZ1,m_bran,cA,bevel=(0.003,2))
cx('ESC_marco_f',FX0,FX1,-0.05-PL,-PL,AZ0,AZ1,m_bran,cA,bevel=(0.003,2))
cx('ESC_marco_t',FX0,FX1,AY0,-PL,AZ1-0.05,AZ1,m_bran,cA,bevel=(0.003,2))
cx('ESC_folha',FX0-0.60,FX0-0.01,-0.052,-0.014,AZ0+0.01,AZ1-0.06,m_bran,cA,bevel=(0.003,2))
# corredor alem da escada
cx('COR_piso',-2.40,XL-REV-0.06,-1.60,0.12,AZ0-0.05,AZ0,m_cpiso,cB)
cx('COR_w_a',-2.40,XL-REV,0.0,0.12,AZ0,3.50,m_palha,cB)
cx('COR_w_b',-2.55,-2.40,-1.75,0.12,AZ0-0.05,3.50,m_palha,cB)
cx('COR_w_c',-2.40,XL-REV,-1.75,-1.60,AZ0-0.05,3.50,m_palha,cB)
cx('COR_w_d',XL-REV-PL,XL-REV,-1.60,AY0-PL,AZ0,3.50,m_palha,cB)
cx('COR_teto',-2.55,XL-REV,-1.75,0.12,3.40,3.50,m_teto,cB)

# ================= 6. COZINHA alem da passagem =================
KY0,KY1=YK+TE,4.80; KXa,KXb=-2.60,0.75; KH=2.60
parede('COZ_w_f','y',KY1,KY1+TE,KXa-TE,KXb+TE,KH+0.10,[(-0.22,0.50,0.0,2.10),(-1.45,-0.45,1.10,2.05)],m_azu,cB)
cx('COZ_w_e',KXa-TE,KXa,YK,KY1,0.0,KH+0.10,m_azu,cB)
cx('COZ_w_d',KXb,KXb+TE,KY0,KY1,0.0,KH+0.10,m_azu,cB)
parede('COZ_w_n','y',YK,YK+TE,KXa,XS-TE,KH+0.10,[],m_azu,cB)
parede('COZ_p_n','y',KY0,KY0+PL,XS-TE,KXb,KH,[(XS-ST,KX1+PL,0.0,KZ1+PL)],m_azu,cB)
cx('COZ_teto',KXa-TE,KXb+TE,YK,KY1+TE,KH,KH+0.10,m_teto,cB)
cx('COZ_piso',KXa-TE,KXb+TE,KY0,KY1+TE,-0.05,0.0,m_piso,cB)

# ================= 7. cameras casadas com as fotos + luz provisoria =================
camera_m('CAM_foto_P1',(0.9785,-2.8617,1.6271),((0.9992,0.03011,0.02616),(0.023,0.10062,-0.99466),(-0.03258,0.99447,0.09985)),13.86)
camera_m('CAM_foto_L09',(0.7808,-3.3937,1.9776),((0.99912,-0.04124,-0.00791),(-0.0103,-0.05804,-0.99826),(0.04071,0.99746,-0.05841)),23.85)
camera_m('CAM_foto_L11',(0.618,2.017,1.55),((-0.99057,0.00289,-0.13698),(-0.13656,-0.1018,0.98539),(-0.01109,0.9948,0.10123)),23.85)
luz('LGT_sal_vent','POINT',60.0,(VENT[0],VENT[1],2.36),raio=0.07,cor=(1.0,0.97,0.92))
luz('LGT_cop_vent','POINT',32.0,(0.83,1.23,2.60),raio=0.05,cor=(1.0,0.97,0.92))
luz('LGT_cor','AREA',10.0,(-1.7,-0.8,3.35),tam=(0.8,0.8),cor=(1.0,0.9,0.75))
luz('LGT_coz','AREA',30.0,(-0.4,3.6,2.55),tam=(1.2,1.0),cor=(1.0,0.98,0.95))

novos=[o.name for o in D.objects if o.name.startswith(('SAL_','COP_','VAO_','ESC_','COR_','COZ_'))]
def bb(nm):
    o=D.objects[nm]; ws=[o.matrix_world@Vector(c) for c in o.bound_box]
    return [round(min(w[i] for w in ws),3) for i in range(3)]+[round(max(w[i] for w in ws),3) for i in range(3)]
result={'apagados':n_del,'novos':len(novos),'total':len(D.objects),
        'bb':{k:bb(k) for k in ('SAL_e_vao','SAL_teto','SAL_p_jan','COP_p_ped','ESC_corrimao','COZ_w_f')},
        'cols':[c.name for c in D.collections],'texto':len(D.texts['CASA_lib'].as_string())}
