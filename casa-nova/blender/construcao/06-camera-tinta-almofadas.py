# Camera A fora de tras do abajur, funcao tinta(), sofa menos cinza, almofadas cheias (90 -> 91)
# Roda dentro do Blender, em cima da revisao 90 do projeto. Fica aqui como registro:
# o arquivo casa-nova.blend ja tem tudo isto aplicado.

import bpy, math
exec(bpy.data.texts['CASA_lib'].as_string(), globals())
EXT6 = '''
# ---- extensao M6 ----
def _hex(h):
    h=h.strip().lstrip('#')
    f=lambda c: c/12.92 if c<=0.04045 else ((c+0.055)/1.055)**2.4
    return tuple(f(int(h[i:i+2],16)/255.0) for i in (0,2,4))+(1.0,)
def tinta(baixo=None,cima=None,linha=None):
    # teste de tinta na sala, cor em hexadecimal. Ex.: tinta(baixo='1E5A33') ; tinta(cima='EAE2D4') ; tinta(linha=1.20)
    nos=D.materials['SAL_bicolor'].node_tree.nodes
    if baixo: nos['BICOLOR'].inputs[6].default_value=_hex(baixo)
    if cima:
        nos['BICOLOR'].inputs[7].default_value=_hex(cima)
        mt=D.materials.get('SAL_teto')
        if mt is not None and mt.node_tree is not None:
            for nd in mt.node_tree.nodes:
                if nd.type=='BSDF_PRINCIPLED' and not nd.inputs['Base Color'].is_linked: nd.inputs['Base Color'].default_value=_hex(cima)
    if linha: nos['CORTE'].inputs[1].default_value=linha
    return (baixo,cima,linha)
def almofada2(nome,c,L,T,m,col,incl=12.0,giro=0.0,yaw=0.0,n=24,k=0.07,cheio=0.45):
    # como almofada(), mais cheia: a espessura sobe rapido a partir da costura
    ti=math.radians(incl); g=math.radians(giro); yw=math.radians(yaw)
    def rz(v): return (v[0]*math.cos(yw)-v[1]*math.sin(yw), v[0]*math.sin(yw)+v[1]*math.cos(yw), v[2])
    ew=rz((0.0,1.0,0.0)); eh=rz((math.sin(ti),0.0,math.cos(ti))); en=rz((-math.cos(ti),0.0,math.sin(ti)))
    cg,sg=math.cos(g),math.sin(g)
    h0=(L/2)*(abs(cg)+abs(sg))
    def P(a,b,t):
        a2=a*cg-b*sg; b2=a*sg+b*cg+h0
        return (c[0]+a2*ew[0]+b2*eh[0]+t*en[0], c[1]+a2*ew[1]+b2*eh[1]+t*en[1], c[2]+a2*ew[2]+b2*eh[2]+t*en[2])
    vs=[]; fr={}; bk={}
    for j in range(n+1):
        v=math.sin(math.pi/2*(-1+2.0*j/n))
        for i in range(n+1):
            u=math.sin(math.pi/2*(-1+2.0*i/n))
            a=(L/2)*u*(1-k*(1-v*v)*u*u); b=(L/2)*v*(1-k*(1-u*u)*v*v)
            if i==0 or i==n or j==0 or j==n:
                fr[(i,j)]=bk[(i,j)]=len(vs); vs.append(P(a,b,0.0))
            else:
                t=(T/2)*((1-abs(u)**2.6)*(1-abs(v)**2.6))**cheio*(1+0.05*math.sin(3.1*u+1.3)*math.cos(2.3*v-0.7))
                fr[(i,j)]=len(vs); vs.append(P(a,b,t))
                bk[(i,j)]=len(vs); vs.append(P(a,b,-t*0.92))
    fs=[]
    for j in range(n):
        for i in range(n):
            fs.append((fr[(i,j)],fr[(i+1,j)],fr[(i+1,j+1)],fr[(i,j+1)]))
            fs.append((bk[(i,j)],bk[(i,j+1)],bk[(i+1,j+1)],bk[(i+1,j)]))
    return obj(nome,vs,fs,m,col,suave=True)
'''
exec(EXT6, globals())
tx=D.texts['CASA_lib']
if '# ---- extensao M6 ----' not in tx.as_string():
    tx.from_string(tx.as_string()+EXT6)

# 1. camera A: sai de tras do abajur
camera('CAM_sala_a',(0.05,-3.42,1.45),-24.0,lente=22.0)
# 2. camera ativa do arquivo = vista principal da sala
S.camera=D.objects['CAM_sala_b']
# 3. sofa preto: menos veu
for nd in D.materials['SOF_tecido'].node_tree.nodes:
    if nd.type=='BSDF_PRINCIPLED':
        nd.inputs['Sheen Weight'].default_value=0.10
# 4. almofadas mais cheias
col=colecao('SC_nouveau'); vel=D.materials['EST_nv_veludo']; oc=D.materials['SNV_ocre']
almofada2('SNV_almof_0',(1.915,-1.93,0.432),0.45,0.19,vel,col,incl=14.0,giro=-3.0,yaw=4.0)
almofada2('SNV_almof_1',(1.915,-0.67,0.432),0.45,0.19,vel,col,incl=13.0,giro=4.0,yaw=-5.0)
almofada2('SNV_almof_2',(1.775,-1.56,0.436),0.38,0.16,oc,col,incl=22.0,giro=7.0,yaw=9.0)
estado('nouveau')
c=D.objects['CAM_sala_a']
result={'cam_a':[[round(v,3) for v in c.location],[round(math.degrees(v),1) for v in c.rotation_euler],c.data.lens],
        'ativa':S.camera.name,'lib':len(tx.as_string()),'tem_tinta':'def tinta(' in tx.as_string(),
        'alm':{o.name:len(o.data.vertices) for o in D.objects if o.name.startswith('SNV_almof')},
        'total':len(D.objects)}
