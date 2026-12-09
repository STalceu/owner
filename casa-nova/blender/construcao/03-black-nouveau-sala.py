# Black Nouveau da sala e o interruptor estado(atual / nouveau) (87 -> 88)
# Roda dentro do Blender, em cima da revisao 87 do projeto. Fica aqui como registro:
# o arquivo casa-nova-rev90.blend ja tem tudo isto aplicado.

import bpy
exec(bpy.data.texts['CASA_lib'].as_string(), globals())
EXTRA3 = r'''
# ---- extensao M3 ----
def fita(nome,pts,ws,const,eixo,esp,m,col):
    n=len(pts); esq=[]; dire=[]
    for i,(u,v) in enumerate(pts):
        a=pts[max(i-1,0)]; b=pts[min(i+1,n-1)]
        du,dv=b[0]-a[0],b[1]-a[1]; L=math.hypot(du,dv) or 1.0
        nu,nv=-dv/L,du/L; w=ws[i]*0.5
        esq.append((u+nu*w,v+nv*w)); dire.append((u-nu*w,v-nv*w))
    def P(uv,c): return (c,uv[0],uv[1]) if eixo=='x' else (uv[0],c,uv[1])
    vs=[P(p,const) for p in esq]+[P(p,const) for p in dire]+[P(p,const+esp) for p in esq]+[P(p,const+esp) for p in dire]
    fs=[]
    for i in range(n-1):
        A,B,C_,D_=i,i+1,n+i,n+i+1; A2,B2,C2,D2=2*n+i,2*n+i+1,3*n+i,3*n+i+1
        fs+=[(A,B,D_,C_),(A2,C2,D2,B2),(A,A2,B2,B),(C_,D_,D2,C2)]
    fs+=[(0,n,3*n,2*n),(n-1,3*n-1,4*n-1,2*n-1)]
    return obj(nome,vs,fs,m,col)

def chicote(u0,v0,H,amp,fase,n=70,sent=1.0,w0=0.028):
    pts=[]; ws=[]
    for i in range(n):
        t=i/(n-1); v=v0+H*t
        u=u0+amp*math.sin(math.pi*(t*1.35+fase))*(1.0-0.22*t)
        pts.append((u,v)); ws.append(w0*(1-t)**0.8+0.006)
    uc,vc=pts[-1]; r0=0.075
    for j in range(1,40):
        a=j/39.0; ang=math.pi*2.0*1.3*a; r=r0*(1-0.82*a)
        pts.append((uc+sent*r*math.sin(ang), vc+r0-r*math.cos(ang))); ws.append(0.006+0.004*(1-a))
    return pts,ws

def disco_p(nome,cu,cv,R,const,eixo,esp,m,col,segs=28):
    pts=[(cu+R*math.cos(2*math.pi*i/segs),cv+R*math.sin(2*math.pi*i/segs)) for i in range(segs)]
    def P(uv,c): return (c,uv[0],uv[1]) if eixo=='x' else (uv[0],c,uv[1])
    vs=[P(p,const) for p in pts]+[P(p,const+esp) for p in pts]
    fs=[tuple(range(segs-1,-1,-1)),tuple(range(segs,2*segs))]
    for i in range(segs):
        j=(i+1)%segs; fs.append((i,j,segs+j,segs+i))
    return obj(nome,vs,fs,m,col)

def anel_p(nome,cu,cv,r0,r1,const,eixo,esp,m,col,segs=48):
    def P(u,v,c): return (c,u,v) if eixo=='x' else (u,c,v)
    vs=[]
    for c in (const,const+esp):
        for r in (r0,r1):
            for i in range(segs):
                a=2*math.pi*i/segs; vs.append(P(cu+r*math.cos(a),cv+r*math.sin(a),c))
    fs=[]
    for i in range(segs):
        j=(i+1)%segs
        a0,a1,b0,b1=i,j,segs+i,segs+j
        c0,c1,d0,d1=2*segs+i,2*segs+j,3*segs+i,3*segs+j
        fs+=[(a0,b0,b1,a1),(c0,c1,d1,d0),(a0,a1,c1,c0),(b0,d0,d1,b1)]
    return obj(nome,vs,fs,m,col)

def cortina_x(nome,xp,y0,y1,z0,z1,prof,m,col,ny=46,nz=12):
    vs=[]; fs=[]
    for iz in range(nz):
        tz=iz/(nz-1); z=z0+(z1-z0)*tz
        for iy in range(ny):
            y=y0+(y1-y0)*iy/(ny-1)
            d=prof*math.sin(2*math.pi*(y-y0)/0.135)*(1.0-0.40*tz)
            vs.append((xp+d,y,z))
    for iz in range(nz-1):
        for iy in range(ny-1):
            a=iz*ny+iy; fs.append((a,a+1,a+ny+1,a+ny))
    return obj(nome,vs,fs,m,col,suave=True)

def oval(nome,cxy,rx,ry,z0,z1,m,col,segs=40,bevel=None):
    vs=[]
    for z in (z0,z1):
        for k in range(segs):
            a=2*math.pi*k/segs; vs.append((cxy[0]+rx*math.cos(a),cxy[1]+ry*math.sin(a),z))
    fs=[tuple(range(segs))[::-1],tuple(range(segs,2*segs))]
    for k in range(segs):
        j=(k+1)%segs; fs.append((k,j,segs+j,segs+k))
    return obj(nome,vs,fs,m,col,bevel=bevel)

def tubo_c(nome,pts,r,m,col,segs=10):
    vs=[]; fs=[]; n=len(pts)
    for i,p in enumerate(pts):
        a=Vector(pts[max(i-1,0)]); b=Vector(pts[min(i+1,n-1)])
        t=(b-a); t=t.normalized() if t.length>1e-9 else Vector((0,0,1))
        up=Vector((0,0,1))
        if abs(t.dot(up))>0.97: up=Vector((1,0,0))
        u=t.cross(up).normalized(); v=t.cross(u).normalized()
        for k in range(segs):
            an=2*math.pi*k/segs; vs.append(tuple(Vector(p)+u*(r*math.cos(an))+v*(r*math.sin(an))))
    for i in range(n-1):
        for k in range(segs):
            a0=i*segs+k; a1=i*segs+(k+1)%segs; b0=(i+1)*segs+k; b1=(i+1)*segs+(k+1)%segs
            fs.append((a0,a1,b1,b0))
    fs.append(tuple(range(segs))[::-1]); fs.append(tuple(range((n-1)*segs,n*segs)))
    return obj(nome,vs,fs,m,col,suave=True)

TERRACOTA=(0.56,0.23,0.13); PRETO_NV=(0.0080,0.0066,0.0050)
def estado(nome):
    # 'atual' = sala como esta hoje ; 'nouveau' = projeto Black Nouveau
    nv=(nome=='nouveau')
    lat=D.materials.get('EST_nv_latao'); pre=D.materials.get('EST_nv_preto'); esm=D.materials.get('ESC_esmalte_br')
    for o in D.objects:
        if o.name.startswith('SNV_'): o.hide_render=not nv; o.hide_viewport=not nv
        elif o.name.startswith('ATU_'): o.hide_render=nv; o.hide_viewport=nv
        elif o.name.startswith('SOF_'): o.location.x=-0.12 if nv else 0.0
        if o.type=='MESH' and len(o.data.materials)>0:
            if o.name=='ESC_corrimao': o.data.materials[0]=lat if nv else esm
            elif o.name.startswith('ESC_bal_') and not o.name.startswith('ESC_bal_base'): o.data.materials[0]=pre if nv else esm
    bic=D.materials['SAL_bicolor'].node_tree.nodes['BICOLOR']
    c=PRETO_NV if nv else TERRACOTA
    bic.inputs[6].default_value=(c[0],c[1],c[2],1)
    return nome

def vidro_sombra(m):
    nt=m.node_tree
    if nt.nodes.get('SOMBRA_MIX'): return
    out=next((n for n in nt.nodes if n.type=='OUTPUT_MATERIAL'),None)
    if out is None or not out.inputs['Surface'].links: return
    src=out.inputs['Surface'].links[0].from_socket
    lp=nt.nodes.new('ShaderNodeLightPath'); tr=nt.nodes.new('ShaderNodeBsdfTransparent')
    mx=nt.nodes.new('ShaderNodeMixShader'); mx.name='SOMBRA_MIX'
    nt.links.new(lp.outputs['Is Shadow Ray'],mx.inputs[0]); nt.links.new(src,mx.inputs[1]); nt.links.new(tr.outputs[0],mx.inputs[2])
    nt.links.new(mx.outputs[0],out.inputs['Surface'])

def render_c(cam,arq,rx=800,ry=533,tempo=100,falsas=0.35):
    # previa em Cycles (CPU da nuvem): tempo fixo + denoise
    S.camera=D.objects[cam]
    S.render.engine='CYCLES'; c=S.cycles
    c.samples=512; c.time_limit=tempo; c.use_denoising=True
    try: c.denoiser='OPENIMAGEDENOISE'
    except Exception: pass
    c.max_bounces=6; c.diffuse_bounces=3; c.glossy_bounces=3; c.transmission_bounces=6; c.transparent_max_bounces=12
    c.caustics_reflective=False; c.caustics_refractive=False
    try: c.sample_clamp_indirect=8.0
    except Exception: pass
    for o in D.objects:
        if o.type=='LIGHT':
            o.visible_camera=False
            if o.name.endswith(('_reb','_piso','_teto','_rebote')): o.data.energy*=falsas
    for m in D.materials:
        if m.name in ('EST_vidro','EST_vidro_marrom') and m.use_nodes: vidro_sombra(m)
    S.render.image_settings.media_type='IMAGE'; S.render.image_settings.file_format='PNG'
    S.render.resolution_x,S.render.resolution_y,S.render.resolution_percentage=rx,ry,100
    t=artifacts.file(name=arq, media_type="image/png")
    S.render.filepath=t.path; bpy.ops.render.render(write_still=True); t.publish()
'''
t=D.texts['CASA_lib']; s0=t.as_string()
if '# ---- extensao M3 ----' not in s0:
    t.clear(); t.write(s0+EXTRA3)
exec(EXTRA3, globals())
antes=set(o.name for o in D.objects)

# ================= CORRECOES DO ESTADO ATUAL =================
m_piso=mat_piso('CSA_piso61',0.614,60.87,-0.886,(0.40,0.385,0.345),(0.54,0.52,0.47),(0.64,0.62,0.57),0.06,0.17,var=0.22,junta_l=0.006,novo=True)
nt=m_piso.node_tree
bs=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED'); bp=next(n for n in nt.nodes if n.type=='BUMP')
jt=bp.inputs['Height'].links[0].from_socket; cor=bs.inputs['Base Color'].links[0].from_socket
rj=nt.nodes.new('ShaderNodeValToRGB'); ej=rj.color_ramp.elements
ej[0].position=0.45; ej[0].color=(0.30,0.29,0.27,1); ej[1].position=1.0; ej[1].color=(1,1,1,1)
nt.links.new(jt,rj.inputs[0])
mxj=nt.nodes.new('ShaderNodeMix'); mxj.data_type='RGBA'; mxj.blend_type='MULTIPLY'; mxj.inputs[0].default_value=1.0
nt.links.new(cor,mxj.inputs[6]); nt.links.new(rj.outputs[0],mxj.inputs[7]); nt.links.new(mxj.outputs[2],bs.inputs['Base Color'])
mb=D.materials['SAL_bicolor']
for n in mb.node_tree.nodes:
    if n.type=='BUMP': n.inputs['Strength'].default_value=0.035
mb.node_tree.nodes['BICOLOR'].inputs[7].default_value=(0.80,0.69,0.55,1)
mat_s('SAL_teto',(0.80,0.69,0.55),0.90,var=0.04,esc=14.0,novo=True)
mat_tecido('SOF_tecido',(0.016,0.015,0.015))
mat_s('ATU_verde_tinta',(0.42,0.66,0.42),0.85,var=0.05,esc=20.0,novo=True)
for n in D.materials['SAD_vidro_ambar'].node_tree.nodes:
    if n.type=='BSDF_PRINCIPLED': n.inputs['Emission Strength'].default_value=0.45
D.objects['LGT_sal_ceu'].data.energy=110.0; D.objects['LGT_sal_teto'].data.energy=20.0; D.objects['LGT_sal_reb'].data.energy=22.0

# ================= BLACK NOUVEAU NA SALA (objetos SNV_) =================
cN=colecao('SC_nouveau')
LAT=D.materials['EST_nv_latao']; EBA=D.materials['EST_nv_ebano']; VEL=D.materials['EST_nv_veludo']; TAP=D.materials['EST_nv_tapete']
AMB=D.materials['EST_nv_vit_amb']; VRD=D.materials['EST_nv_vit_vrd']; CHU=D.materials['EST_nv_chumbo']; CUP=D.materials['EST_nv_cupula']
PRE=D.materials['EST_nv_preto']; LIN=D.materials['EST_nv_linho']; TELA=D.materials['EST_nv_tela']
ESP=mat_s('SNV_espelho',(0.92,0.92,0.92),0.03,met=1.0,var=0.0,novo=True)
OCRE=mat_s('SNV_ocre',(0.42,0.24,0.06),0.9,var=0.04,novo=True)
CER=mat_s('SNV_ceramica_vd',(0.018,0.070,0.040),0.16,coat=0.5,var=0.05,novo=True)

# --- friso de latao na divisa que ja existe (1,56) ---
ZF0,ZF1=1.55,1.57; ef=0.003; bf=(0.001,1)
cb('SNV_friso_fun',XL+PL,XR-PL,YB+PL,YB+PL+ef,ZF0,ZF1,LAT,cN,bf)
cb('SNV_friso_jan_0',XR-PL-ef,XR-PL,YB+PL,PY0-0.001,ZF0,ZF1,LAT,cN,bf)
cb('SNV_friso_jan_1',XR-PL-ef,XR-PL,PY1+0.001,JY0-0.001,ZF0,ZF1,LAT,cN,bf)
cb('SNV_friso_jan_2',XR-PL-ef,XR-PL,JY1+0.001,YF-PL,ZF0,ZF1,LAT,cN,bf)
cb('SNV_friso_vao_0',VX1+0.001,XR-PL,YF-PL-ef,YF-PL,ZF0,ZF1,LAT,cN,bf)
cb('SNV_friso_vao_1',XL+PL,VX0-0.001,YF-PL-ef,YF-PL,ZF0,ZF1,LAT,cN,bf)
cb('SNV_friso_esc',XL+PL,XL+PL+ef,YB+PL,AY0-0.001,ZF0,ZF1,LAT,cN,bf)

# --- chicotes pretos subindo do friso, na parede do fundo ---
YW=YB+PL
for i,(u0,H,amp,fase,sent) in enumerate([(-0.30,1.68,0.26,0.05,1.0),(0.30,1.22,-0.22,0.22,-1.0),(1.55,1.18,0.24,0.10,1.0),(2.12,0.88,-0.18,0.28,-1.0)]):
    p,w=chicote(u0,1.57,H,amp,fase,sent=sent)
    fita('SNV_chic_%d'%i,p,w,YW,'y',0.0015,PRE,cN)
    for k,tt in enumerate((0.40,0.66)):
        idx=int(tt*69)
        disco_p('SNV_sem_%d_%d'%(i,k),p[idx][0]+(0.05 if k==0 else -0.045)*sent,p[idx][1],0.026,YW,'y',0.002,LAT,cN)

# --- console + espelho redondo, parede do fundo ---
disco_p('SNV_esp_vidro',0.90,1.50,0.385,YW,'y',0.012,ESP,cN,segs=64)
anel_p('SNV_esp_aro',0.90,1.50,0.378,0.412,YW,'y',0.022,LAT,cN,segs=64)
cb('SNV_con_tampo',0.38,1.42,YW+0.002,YW+0.31,0.775,0.80,EBA,cN,(0.004,2))
cb('SNV_con_saia',0.42,1.38,YW+0.02,YW+0.29,0.69,0.775,EBA,cN,(0.002,2))
for k,(px,py) in enumerate(((0.44,YW+0.04),(1.36,YW+0.04),(0.44,YW+0.27),(1.36,YW+0.27))):
    torno('SNV_con_pe_%d'%k,(px,py),[(0.009,0.0),(0.011,0.02),(0.013,0.40),(0.017,0.69)],LAT,cN,segs=14)
tubo('SNV_con_trav',(0.44,YW+0.155,0.16),(1.36,YW+0.155,0.16),0.008,LAT,cN,segs=12)
tubo('SNV_con_trav_e',(0.44,YW+0.04,0.16),(0.44,YW+0.27,0.16),0.008,LAT,cN,segs=12)
tubo('SNV_con_trav_d',(1.36,YW+0.04,0.16),(1.36,YW+0.27,0.16),0.008,LAT,cN,segs=12)
for k,px in enumerate((0.66,1.14)):
    tubo('SNV_con_pux_%d'%k,(px,YW+0.29,0.733),(px,YW+0.305,0.733),0.012,LAT,cN,segs=14)
VXY=(0.60,YW+0.16)
torno('SNV_vaso',VXY,[(0.030,0.80),(0.055,0.815),(0.075,0.88),(0.066,0.96),(0.034,1.03),(0.028,1.07),(0.036,1.09)],CER,cN)
for k,(dx,dy,h) in enumerate(((0.10,0.03,0.62),(-0.08,0.05,0.70),(0.03,-0.02,0.78),(-0.14,0.0,0.50),(0.16,0.06,0.44))):
    pts=[]
    for j in range(9):
        tq=j/8.0
        pts.append((VXY[0]+dx*tq*tq, VXY[1]+dy*tq, 1.06+h*tq))
    tubo_c('SNV_galho_%d'%k,pts,0.0032,EBA,cN,segs=6)

# --- aparador de garimpo + TV + abajur, parede da escada (TV inteira dentro da faixa preta) ---
AX0,AX1=XL+PL+0.002,XL+PL+0.402; AYa,AYb=-2.65,-1.05
cb('SNV_apa_tampo',AX0,AX1+0.012,AYa-0.012,AYb+0.012,0.755,0.785,EBA,cN,(0.005,3))
cb('SNV_apa_corpo',AX0,AX1-0.004,AYa+0.01,AYb-0.01,0.20,0.755,EBA,cN,(0.003,2))
pw=(AYb-AYa-0.02-0.05-0.024)/3.0
for k in range(3):
    y0=AYa+0.01+0.025+k*(pw+0.012)
    cb('SNV_apa_porta_%d'%k,AX1-0.004,AX1+0.004,y0,y0+pw,0.23,0.725,EBA,cN,(0.003,2))
    cb('SNV_apa_alm_%d'%k,AX1+0.004,AX1+0.007,y0+0.05,y0+pw-0.05,0.28,0.675,EBA,cN,(0.002,2))
    ky=y0+pw-0.035 if k<2 else y0+0.035
    tubo('SNV_apa_pux_%d'%k,(AX1+0.004,ky,0.50),(AX1+0.022,ky,0.50),0.011,LAT,cN,segs=14)
for k,(px,py) in enumerate(((AX0+0.04,AYa+0.05),(AX1-0.05,AYa+0.05),(AX0+0.04,AYb-0.05),(AX1-0.05,AYb-0.05))):
    torno('SNV_apa_pe_%d'%k,(px,py),[(0.012,0.0),(0.015,0.02),(0.020,0.12),(0.027,0.20)],EBA,cN,segs=14)
cb('SNV_tv_tela',AX0+0.10,AX0+0.128,-2.58,-1.46,0.84,1.48,TELA,cN,(0.003,2))
cb('SNV_tv_pe',AX0+0.06,AX0+0.20,-2.12,-1.92,0.785,0.80,PRE,cN,(0.003,2))
cb('SNV_tv_haste',AX0+0.105,AX0+0.125,-2.05,-1.99,0.80,0.86,PRE,cN,(0.002,1))
LX,LY=AX0+0.20,-1.24
torno('SNV_ab_base',(LX,LY),[(0.070,0.785),(0.066,0.80),(0.030,0.815),(0.016,0.84),(0.022,0.93),(0.012,1.02),(0.012,1.10)],LAT,cN,segs=24)
torno('SNV_ab_cupula',(LX,LY),[(0.150,1.06),(0.142,1.10),(0.110,1.20),(0.085,1.26)],CUP,cN,segs=28)
luz('SNV_luz_abajur','POINT',14.0,(LX,LY,1.035),cor=(1.0,0.66,0.36),raio=0.05)
luz('SNV_luz_abajur_t','POINT',7.0,(LX,LY,1.30),cor=(1.0,0.66,0.36),raio=0.05)
luz('SNV_luz_led','AREA',5.0,(AX0+0.035,-2.02,0.80),rot=(180,0,0),tam=(0.02,1.1),cor=(1.0,0.72,0.42))

# --- tapete + mesa baixa oval ---
cb('SNV_tapete',0.0,1.50,-2.95,-0.95,0.001,0.011,TAP,cN,(0.003,2))
for k,(x0,x1,y0,y1) in enumerate(((0.09,1.41,-2.86,-2.848),(0.09,1.41,-1.052,-1.04),(0.09,0.102,-2.86,-1.04),(1.398,1.41,-2.86,-1.04))):
    cx('SNV_tap_linha_%d'%k,x0,x1,y0,y1,0.0105,0.0118,OCRE,cN)
CXm,CYm=0.58,-1.95
oval('SNV_mb_tampo',(CXm,CYm),0.27,0.46,0.385,0.415,EBA,cN,segs=44,bevel=(0.005,3))
oval('SNV_mb_friso',(CXm,CYm),0.276,0.466,0.394,0.402,LAT,cN,segs=44)
for i in range(3):
    a=2*math.pi*i/3.0+0.5
    px,py=CXm+0.19*math.cos(a),CYm+0.33*math.sin(a)
    pts=[]
    for j in range(12):
        tq=j/11.0
        pts.append((CXm+(px-CXm)*(0.34+0.66*tq)+0.04*math.sin(math.pi*tq)*math.cos(a), CYm+(py-CYm)*(0.34+0.66*tq)+0.04*math.sin(math.pi*tq)*math.sin(a), 0.385*(1.0-tq)))
    tubo_c('SNV_mb_pe_%d'%i,pts,0.014,LAT,cN,segs=10)
cb('SNV_livro_0',CXm-0.10,CXm+0.08,CYm+0.05,CYm+0.31,0.415,0.445,LIN,cN,(0.002,2))
cb('SNV_livro_1',CXm-0.085,CXm+0.07,CYm+0.07,CYm+0.30,0.445,0.468,PRE,cN,(0.002,2))
torno('SNV_taca',(CXm+0.02,CYm-0.20),[(0.035,0.415),(0.040,0.42),(0.075,0.455),(0.082,0.47)],LAT,cN,segs=24)

# --- almofadas de veludo no sofa preto que ja existe (sofa 12 cm pra frente) ---
for k,yc_ in enumerate((-2.02,-0.60)):
    sq('SNV_almof_%d'%k,(1.955,yc_,0.655),(0.075,0.215,0.215),0.55,0.40,VEL,cN)
sq('SNV_almof_2',(1.93,-1.02,0.60),(0.06,0.16,0.16),0.55,0.45,OCRE,cN)

# --- cortina de veludo num lado so (a campainha fica livre) + varao de latao ---
XC=XR-PL-0.075
cortina_x('SNV_cort_0',XC,-0.64,-0.13,0.03,2.60,0.032,VEL,cN)
tubo('SNV_varao',(XC,-2.14,2.625),(XC,-0.07,2.625),0.014,LAT,cN,segs=14)
for k,yy in enumerate((-2.14,-0.07)):
    sq('SNV_varao_p_%d'%k,(XC,yy,2.625),(0.028,0.028,0.028),1.0,1.0,LAT,cN,nu=20,nv=10)
for k,yy in enumerate((-2.06,-1.10,-0.16)):
    tubo('SNV_varao_s_%d'%k,(XC,yy,2.625),(XR-PL,yy,2.625),0.006,LAT,cN,segs=10)

# --- vitral: pelicula ambar so na faixa de cima da janela, com um disco verde por folha ---
MX0=XR-PL-0.004; MX1=XR-PL+0.068; YM=(JY0+JY1)*0.5
gz0=2.02; gz1=JZ1-0.018-0.027
for i,(gc,y0,y1) in enumerate(((MX0+0.0185,JY0+0.018+0.027,YM+0.030-0.027),(MX1-0.0185,YM-0.030+0.027,JY1-0.018-0.027))):
    fx=gc-0.0025
    cx('SNV_vit_amb_%d'%i,fx-0.0012,fx,y0,y1,gz0,gz1,AMB,cN)
    cx('SNV_vit_chumbo_%d'%i,fx-0.0030,fx-0.0012,y0,y1,gz0-0.006,gz0+0.006,CHU,cN)
    cyc=(y0+y1)*0.5; czc=(gz0+gz1)*0.5
    disco_p('SNV_vit_disco_%d'%i,cyc,czc,0.105,fx-0.0024,'x',0.0012,VRD,cN,segs=36)
    anel_p('SNV_vit_aro_%d'%i,cyc,czc,0.105,0.117,fx-0.0040,'x',0.0028,CHU,cN,segs=36)

# ================= CAMERAS =================
camera('CAM_sala_b',(0.62,0.55,1.42),180.0,lente=21.0)

est=estado('nouveau')
novos=sorted(o.name for o in D.objects if o.name not in antes)
result={'novos':len(novos),'estado':est,'total':len(D.objects),'snv':len([o for o in D.objects if o.name.startswith('SNV_')])}
