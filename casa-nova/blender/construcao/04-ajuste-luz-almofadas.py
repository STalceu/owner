# Sem pelicula na janela, almofadas refeitas, abajur e LED em 2700 K, sofa (88 -> 89)
# Roda dentro do Blender, em cima da revisao 88 do projeto. Fica aqui como registro:
# o arquivo casa-nova-rev90.blend ja tem tudo isto aplicado.

import bpy, math
exec(bpy.data.texts['CASA_lib'].as_string(), globals())
EXT4 = '''
# ---- extensao M4 ----
def almofada(nome,c,L,T,m,col,incl=12.0,giro=0.0,yaw=0.0,n=22,k=0.07):
    # duas folhas que se encontram numa costura; c = ponto de apoio (meio da borda de baixo), referencial da foto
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
            borda=(i==0 or i==n or j==0 or j==n)
            if borda:
                fr[(i,j)]=bk[(i,j)]=len(vs); vs.append(P(a,b,0.0))
            else:
                t=(T/2)*((1-abs(u)**2.3)*(1-abs(v)**2.3))**0.62*(1+0.06*math.sin(3.1*u+1.3)*math.cos(2.3*v-0.7))
                fr[(i,j)]=len(vs); vs.append(P(a,b,t))
                bk[(i,j)]=len(vs); vs.append(P(a,b,-t*0.9))
    fs=[]
    for j in range(n):
        for i in range(n):
            fs.append((fr[(i,j)],fr[(i+1,j)],fr[(i+1,j+1)],fr[(i,j+1)]))
            fs.append((bk[(i,j)],bk[(i,j+1)],bk[(i+1,j+1)],bk[(i+1,j)]))
    return obj(nome,vs,fs,m,col,suave=True)
'''
exec(EXT4, globals())
tx=D.texts['CASA_lib']
if '# ---- extensao M4 ----' not in tx.as_string():
    tx.from_string(tx.as_string()+EXT4)

col=colecao('SC_nouveau')
# 1. pelicula vitral sai da janela da sala (o vitral da sala e a porta)
rem=[o.name for o in D.objects if o.name.startswith('SNV_vit_')]
for n_ in rem: apaga(n_)

# 2. abajur e LED: 2700 K, mais fracos; cupula ambar calma
for n_,e in (('SNV_luz_abajur',7.0),('SNV_luz_abajur_t',3.5),('SNV_luz_led',3.5)):
    o=D.objects[n_]; o.data.energy=e; o.data.color=(1.0,0.80,0.60)
mc=mat_s('SNV_cupula',(0.60,0.34,0.12),0.42,var=0.05,esc=30.0,novo=True)
for nd in mc.node_tree.nodes:
    if nd.type=='BSDF_PRINCIPLED':
        nd.inputs['Emission Color'].default_value=(1.0,0.56,0.24,1)
        nd.inputs['Emission Strength'].default_value=0.55
D.objects['SNV_ab_cupula'].data.materials[0]=mc

# 3. sofa: tecido preto sem o veu cinza
for nd in D.materials['SOF_tecido'].node_tree.nodes:
    if nd.type=='BSDF_PRINCIPLED':
        nd.inputs['Sheen Weight'].default_value=0.22
        try: nd.inputs['Sheen Tint'].default_value=(0.30,0.29,0.28,1)
        except Exception: pass

# 4. almofadas de verdade
vel=D.materials['EST_nv_veludo']; oc=D.materials['SNV_ocre']
almofada('SNV_almof_0',(1.928,-1.93,0.432),0.45,0.14,vel,col,incl=14.0,giro=-3.0,yaw=4.0)
almofada('SNV_almof_1',(1.928,-0.67,0.432),0.45,0.14,vel,col,incl=13.0,giro=4.0,yaw=-5.0)
almofada('SNV_almof_2',(1.795,-1.56,0.436),0.38,0.12,oc,col,incl=22.0,giro=7.0,yaw=9.0)
estado('nouveau')
result={'removidos':rem,'total':len(D.objects),'snv':len([o for o in D.objects if o.name.startswith('SNV_')]),
        'alm':{o.name:[len(o.data.vertices),[round(v,3) for v in o.dimensions]] for o in D.objects if o.name.startswith('SNV_almof')}}
