# Estudio com chroma key, sofa e tapete bege; sala nas medidas de trena, com verde musgo e papel de madeira (29/12/2026).
# Registro: edita os blocos CASA_lib e ES_build do casa-nova.blend da revisao 98 (commit 48c42b2).
# Depois dele roda o 10-sala-real.py e chama constroi_estudio() e constroi_sala().
# aplica as mudancas nos textos da cena (roda igual aqui e na nuvem)
import bpy
D=bpy.data
def troca(s,a,b,n=1):
    assert s.count(a)==n,(a[:60],s.count(a)); return s.replace(a,b)
L=D.texts['CASA_lib']; s=L.as_string()
if 'YB,YF=-0.72,2.57,-3.80' not in s:
    s=troca(s,"SL=(3.71-2.88)/3.29","SL=(3.62-3.00)/3.29"); s=troca(s,"return 3.71-SL*(x+0.72)","return 3.62-SL*(x+0.72)")
    s=troca(s,"XL,XR,YB,YF=-0.72,2.57,-3.65,0.0","XL,XR,YB,YF=-0.72,2.57,-3.80,0.0")
    s=troca(s,"JY0,JY1,JZ0,JZ1=-2.03,-0.68,0.985,2.42","JY0,JY1,JZ0,JZ1=-2.08,-0.73,0.985,2.42"); s=troca(s,"PY0,PY1,PZ1=-3.31,-2.60,2.01","PY0,PY1,PZ1=-3.41,-2.70,2.01")
    s=troca(s,"if o.name.startswith('EH_'): o.hide","if o.name.startswith(('EH_','SH_')): o.hide"); s=troca(s,"elif o.name.startswith('EP_'): o.hide","elif o.name.startswith(('EP_','SP_')): o.hide")
    s+='''
# ---------- tinta do estudio (29/12): creme de hoje ou verde musgo ----------
def tinta_estudio(cor='creme'):
    c={'creme':(0.80,0.755,0.635),'musgo':(0.098,0.118,0.044)}[cor]
    m=D.materials['ES2_parede_creme']
    b=next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED'); b.inputs['Base Color'].default_value=(c[0],c[1],c[2],1); m.diffuse_color=(c[0],c[1],c[2],1)
    return cor
def mat_couro(nome,cor,novo=True):
    m,nt,b=_base(nome,novo)
    if nt is None: return m
    n1=nt.nodes.new('ShaderNodeTexNoise'); n1.inputs['Scale'].default_value=7.0; n1.inputs['Detail'].default_value=6.0
    mx=nt.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.inputs[6].default_value=(cor[0]*0.72,cor[1]*0.68,cor[2]*0.62,1); mx.inputs[7].default_value=(cor[0]*1.22,cor[1]*1.22,cor[2]*1.22,1)
    nt.links.new(n1.outputs[0],mx.inputs[0]); nt.links.new(mx.outputs[2],b.inputs['Base Color'])
    mr=nt.nodes.new('ShaderNodeMapRange'); mr.inputs['To Min'].default_value=0.36; mr.inputs['To Max'].default_value=0.58; nt.links.new(n1.outputs[0],mr.inputs[0]); nt.links.new(mr.outputs[0],b.inputs['Roughness'])
    v=nt.nodes.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value=420.0
    n2=nt.nodes.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=16.0; n2.inputs['Detail'].default_value=3.0
    ad=_mn(nt,'ADD',_mn(nt,'MULTIPLY',v.outputs['Distance'],0.10),n2.outputs[0])
    bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=0.30; bp.inputs['Distance'].default_value=0.006
    nt.links.new(ad,bp.inputs['Height']); nt.links.new(bp.outputs['Normal'],b.inputs['Normal']); m.diffuse_color=(cor[0],cor[1],cor[2],1)
    return m
def movel_sofa2(pre,fr,col,m,m_pe,Ls=1.45,Ps=0.80,Hs=0.80):
    # sofa de 2 lugares: x' = largura, y' = 0 no encosto e Ps na frente
    bl,ab=0.17,0.60
    for k,(x,y) in enumerate(((0.09,0.10),(Ls-0.09,0.10),(0.09,Ps-0.09),(Ls-0.09,Ps-0.09))):
        q=(x+(0.02 if x<Ls/2 else -0.02),y,0.15)
        vs=fr((x,y,0.0)); tubor('%s_pe%d'%(pre,k),(x,y,0.0),q,0.016,m_pe,col,fr,segs=14)
    cxr(pre+'_base',0.02,Ls-0.02,0.05,Ps-0.03,0.14,0.27,m,col,fr,(0.018,4))
    for k,(a,b) in enumerate(((0.0,bl),(Ls-bl,Ls))): cxr('%s_braco%d'%(pre,k),a,b,0.03,Ps-0.01,0.14,ab,m,col,fr,(0.050,6))
    cxr(pre+'_costa',0.05,Ls-0.05,0.0,0.16,0.14,Hs-0.05,m,col,fr,(0.045,6))
    lw=(Ls-2*bl)/2
    for k in range(2):
        c=bl+lw*(k+0.5)
        sqr('%s_ass%d'%(pre,k),(c,0.475,0.345),(lw/2-0.003,0.325,0.085),0.32,0.22,m,col,fr,nu=64,nv=20)
        fb=lambda p,c=c: fr((c+p[0],0.235+p[1]*0.985-p[2]*0.17,0.605+p[2]*0.985+p[1]*0.17))
        sqr('%s_enc%d'%(pre,k),(0,0,0),(lw/2-0.004,0.085,0.205),0.42,0.30,m,col,fb,nu=64,nv=20)
'''
    compile(s,'lib','exec'); L.clear(); L.write(s)
B=D.texts['ES_build']; q=B.as_string()
if 'EP_sofa' not in q:
    q=troca(q,"m_tap=mat_felpudo('ES2_tapete_felpudo',(0.33,0.33,0.34))","m_tap=mat_felpudo('ES2_tapete_felpudo',(0.60,0.49,0.36)); m_couro=mat_couro('ES2_courino_caramelo',(0.34,0.135,0.045)); m_pes=mat_madeira('ES2_pe_palito',(0.10,0.05,0.025),(0.20,0.11,0.06))")
    q=troca(q,"tapete_pelo('EP_tapete',0.78,2.28,","movel_sofa2('EP_sofa',fr2((W-0.03,0.98,0.0),90.0),mov,m_couro,m_pes)\n    tapete_pelo('EP_tapete',0.70,2.20,")
    compile(q,'b','exec'); B.clear(); B.write(q)
# quarto deixa de dividir a tinta com o estudio
m=D.materials.get('ES2_parede_creme'); c=D.materials.get('QRT_parede_creme')
if c is None: c=m.copy(); c.name='QRT_parede_creme'
for o in D.objects:
    if o.type=='MESH' and o.name.startswith('QT'):
        for i,x in enumerate(o.data.materials):
            if x==m: o.data.materials[i]=c

import bpy
D=bpy.data
def troca(s,a,b,n=1):
    assert s.count(a)==n,(a[:70],s.count(a)); return s.replace(a,b)
L=D.texts['CASA_lib']; s=L.as_string()
if "'gravacao'" not in s:
    a=s.index("def estudio(estado='proposta'):"); b=s.index("def so_luz(pre):")
    s=s[:a]+'''def estudio(estado='proposta'):
    # hoje | proposta (dia a dia) | gravacao (tecido verde esticado)
    # EH_/SH_ so hoje; EP_/SP_ proposta e gravacao; EQ_ so dia a dia; EG_ so gravacao; EN_ some na gravacao
    vis={'EN_':'hp','EH_':'hoje','SH_':'hoje','EP_':'pg','SP_':'pg','CH_':'hoje','CP_':'pg','EQ_':'proposta','EG_':'gravacao'}
    for o in D.objects:
        v=vis.get(o.name[:3])
        if v is None: continue
        h=not (v==estado or (v=='pg' and estado in ('proposta','gravacao')) or (v=='hp' and estado in ('hoje','proposta'))); o.hide_render=h; o.hide_viewport=h
    if 'SAL_bicolor' in D.materials: tinta_sala('atual' if estado=='hoje' else 'musgo')
    return estado
'''+s[b:]
    s+='''
def mat_papel_madeira(nome='SAL_papel_madeira',larg=0.30):
    # papel vinilico 'madeira marrom', cor cafe: reguas verticais de 30 cm, veio em pe, cores medidas na foto do anuncio
    m,nt,b=_base(nome,True); N=nt.nodes.new; K=nt.links.new
    g=N('ShaderNodeNewGeometry'); sp=N('ShaderNodeSeparateXYZ'); K(g.outputs['Position'],sp.inputs[0])
    def mt(op,x,y=0.0):
        n=N('ShaderNodeMath'); n.operation=op
        for i,v in enumerate((x,y)):
            if isinstance(v,(int,float)): n.inputs[i].default_value=v
            else: K(v,n.inputs[i])
        return n.outputs[0]
    u=mt('DIVIDE',sp.outputs['Y'],larg); reg=mt('FLOOR',u); fr=mt('FRACT',u)
    wn=N('ShaderNodeTexWhiteNoise'); wn.noise_dimensions='1D'; K(reg,wn.inputs['W']); sorte=wn.outputs['Value']
    def ruido(ey,ez,det,dist):
        c=N('ShaderNodeCombineXYZ'); K(mt('ADD',mt('MULTIPLY',sp.outputs['Y'],ey),mt('MULTIPLY',sorte,37.0)),c.inputs[0]); K(mt('ADD',mt('MULTIPLY',sp.outputs['Z'],ez),mt('MULTIPLY',sorte,19.0)),c.inputs[1])
        n=N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=1.0; n.inputs['Detail'].default_value=det; n.inputs['Distortion'].default_value=dist; K(c.outputs[0],n.inputs['Vector']); return n.outputs[0]
    largo=ruido(9.0,0.55,4.0,1.1); fino=ruido(150.0,3.2,6.0,0.3)
    t=mt('ADD',mt('ADD',mt('MULTIPLY',largo,0.62),mt('MULTIPLY',fino,0.38)),mt('MULTIPLY',mt('SUBTRACT',sorte,0.5),0.22))
    rp=N('ShaderNodeValToRGB'); e=rp.color_ramp.elements; e[0].position=0.34; e[0].color=(0.054,0.027,0.019,1); e[1].position=0.70; e[1].color=(0.202,0.117,0.080,1)
    x=e.new(0.52); x.color=(0.109,0.061,0.044,1); K(t,rp.inputs[0])
    junta=mt('LESS_THAN',mt('MINIMUM',fr,mt('SUBTRACT',1.0,fr)),0.0055)
    mx=N('ShaderNodeMix'); mx.data_type='RGBA'; K(mt('MULTIPLY',junta,0.65),mx.inputs[0]); K(rp.outputs[0],mx.inputs[6]); mx.inputs[7].default_value=(0.022,0.011,0.008,1); K(mx.outputs[2],b.inputs['Base Color'])
    mr=N('ShaderNodeMapRange'); mr.inputs['To Min'].default_value=0.40; mr.inputs['To Max'].default_value=0.56; K(fino,mr.inputs[0]); K(mr.outputs[0],b.inputs['Roughness'])
    bp=N('ShaderNodeBump'); bp.inputs['Strength'].default_value=0.12; bp.inputs['Distance'].default_value=0.002; K(fino,bp.inputs['Height']); K(bp.outputs[0],b.inputs['Normal'])
    m.diffuse_color=(0.109,0.061,0.044,1); m.use_fake_user=True; return m
def tinta_sala(modo='musgo'):
    # atual = bicolor de hoje; musgo = verde musgo nas paredes e papel de madeira na parede da TV
    m=D.materials['SAL_bicolor']; bc=m.node_tree.nodes['BICOLOR']
    if 'cima' not in m: m['cima']=list(bc.inputs[7].default_value)
    verde=(0.098,0.118,0.044,1); at=modo=='atual'
    bc.inputs[6].default_value=(0.53,0.215,0.14,1) if at else verde; bc.inputs[7].default_value=tuple(m['cima']) if at else verde
    pp=D.materials.get('SAL_papel_madeira') or mat_papel_madeira()
    D.objects['SAL_p_esc'].material_slots[0].material=m if at else pp
    return modo
def tecido_chroma(nome,x0,x1,y0,ztopo,comp,ymax,m,col,raio=0.32,seed=5):
    # pano de fundo infinito: desce da barra, faz a curva e corre no piso. comp = comprimento total do pano
    nx,ny=90,240; vs=[]; fs=[]; lv=ztopo-raio; la=math.pi/2*raio
    for j in range(ny+1):
        d=comp*j/ny
        for i in range(nx+1):
            u=i/nx; x=x0+(x1-x0)*u
            if d<lv: y,z,ny_,nz_=y0,ztopo-d,1.0,0.0
            elif d<lv+la: a=(d-lv)/raio; y,z,ny_,nz_=y0+raio*(1-math.cos(a)),raio*(1-math.sin(a)),math.cos(a),math.sin(a)
            else: y,z,ny_,nz_=y0+raio+(d-lv-la),0.0,0.0,1.0
            dv=min(d/lv,1.0); on=0.007*math.sin(u*46+1.2*math.sin(d*1.7))*(1.0-0.65*dv)+0.004*math.sin(u*19+2.0)
            if d>lv: on=on*0.35+0.0018*math.sin(d*9+u*13)+0.0015*math.sin(u*31-d*5)
            vs.append((x,min(y+ny_*on,ymax),max(z+nz_*(on+0.006),0.004)))
    for j in range(ny):
        for i in range(nx):
            a=j*(nx+1)+i; fs.append((a,a+1,a+nx+2,a+nx+1))
    return obj(nome,vs,fs,m,col,suave=True)
def manequim(nome,x,y,ang,m,col,passo=1.0,h=1.75):
    # figura humana de 1,75 m andando, so pra escala
    k=h/1.75; seg=[]
    def s_(a,b,r0,r1,n=None):
        a=Vector(a); b=Vector(b); n=n or max(3,int((b-a).length/0.022))
        for i in range(n+1):
            t=i/n; seg.append((a.lerp(b,t),r0+(r1-r0)*t))
    p=0.20*passo
    s_((0,0,0.98),(0,0.01,1.10),0.135,0.120); s_((0,0.01,1.10),(0,0.015,1.36),0.120,0.142); s_((-0.10,0.01,1.36),(0.10,0.01,1.36),0.095,0.095)
    s_((-0.07,0,0.96),(0.07,0,0.96),0.115,0.115); s_((0,0.015,1.42),(0,0.03,1.53),0.055,0.052); s_((0,0.03,1.60),(0,0.045,1.655),0.088,0.092)
    for sx,sg in ((-1,1),(1,-1)):
        s_((sx*0.09,0,0.93),(sx*0.095,sg*p*0.75,0.52),0.088,0.058); fy=sg*p*(1.25 if sg>0 else 1.75)
        s_((sx*0.095,sg*p*0.75,0.52),(sx*0.095,fy,0.10),0.058,0.040); s_((sx*0.095,fy-0.02,0.050),(sx*0.10,fy+0.17,0.036),0.044,0.032)
        s_((sx*0.185,0.01,1.38),(sx*0.225,-sg*0.10,1.10),0.052,0.040); s_((sx*0.225,-sg*0.10,1.10),(sx*0.215,-sg*0.13+0.10,0.87),0.040,0.030); s_((sx*0.215,-sg*0.13+0.10,0.87),(sx*0.21,-sg*0.13+0.14,0.78),0.034,0.024)
    mb=D.metaballs.new('tmp_mb'); mb.resolution=0.022; mb.render_resolution=0.022; mb.threshold=0.12
    for c,r in seg:
        e=mb.elements.new(); e.co=c*k; e.radius=r*1.36*k; e.stiffness=2.0
    ob=D.objects.new('tmp_mb',mb); S.collection.objects.link(ob); bpy.context.view_layer.update()
    ev=ob.evaluated_get(bpy.context.evaluated_depsgraph_get()); me=ev.to_mesh(); vs=[tuple(v.co) for v in me.vertices]; fs=[tuple(q.vertices) for q in me.polygons]; ev.to_mesh_clear()
    D.objects.remove(ob,do_unlink=True); D.metaballs.remove(mb)
    zmin=min(v[2] for v in vs); f=fr2((x,y,-zmin),ang)
    return malha(nome,vs,fs,m,col,f,suave=True)
'''
    compile(s,'lib','exec'); L.clear(); L.write(s)
B=D.texts['ES_build']; q=B.as_string()
if 'EG_chroma' not in q:
    a=q.index("    movel_armario('EP_arm'"); b=q.index("    obj_livros('EP_liv_a'"); c=q.index("    obj_pedestal('EP_ped'"); d=q.index("    for k,z in enumerate((1.38,1.72)):")
    q=q[:a]+'''    # a parede da porta fica livre pro tecido verde: armario e estante vao pro fundo, atras dos pilares
    if LAY=='fundo':
        movel_armario('EP_arm',fr2((0.02,Y2+0.715,0.0),-90.0),mov,m_mdf,m_cr); fes=fr2((W-0.02,Y2+0.05,0.0),90.0)
    else:
        movel_armario('EP_arm',fr2((0.80,0.02,0.0),0.0),mov,m_mdf,m_cr); fes=fr2((1.56,0.02,0.0),0.0)
    zs=movel_estante('EP_est',fes,mov,m_aco)
    def em(x,y,z): return lambda p: fes((x+p[0],y+p[1],z+p[2]))
    obj_caixa_org('EP_org_0',em(0.032,0.010,zs[0]),mov,m_org,m_orgt); obj_caixa_org('EP_org_1',em(0.468,0.010,zs[0]),mov,m_org,m_orgt); obj_caixa_org('EP_org_2',em(0.032,0.010,zs[1]),mov,m_org,m_orgt)
    sqr('EP_bolsa_cam',(0.69,0.15,zs[1]+0.10),(0.17,0.11,0.10),0.6,0.6,m_tec,mov,fes,nu=24,nv=12)
'''+q[b:c]+'''    obj_pedestal('EQ_ped',fr2((1.15,1.56,0.0),0.0),mov,m_pt,m_cr,m_tela)
    movel_cadeira('EQ_cad',fr2((0.97,4.35,0.0),96.0),mov,m_tela,m_plp,m_tec,m_cr)
'''+q[d:]
    q=troca(q,"movel_sofa2('EP_sofa',","movel_sofa2('EQ_sofa',"); q=troca(q,"tapete_pelo('EP_tapete',","tapete_pelo('EQ_tapete',")
    q=troca(q,"def constroi_estudio(MED=MED):","def constroi_estudio(MED=MED,LAY='fundo'):")
    q=troca(q,"velhos=('ESA_',","velhos=('EN_','EQ_','EG_','ESA_',")
    q=troca(q,"    # ---------- luzes ----------",'''    # ---------- CHROMA KEY: pano de 3 x 5 m ----------
    m_chr=mat_tecido('ES2_chroma',(0.018,0.36,0.045),0.15); m_man=mat_s('ES2_manequim',(0.46,0.45,0.44),0.62,var=0.04,novo=True)
    yb=0.10 if LAY=='fundo' else 0.52; zb=2.50
    tubo('EG_barra',(0.004,yb,zb+0.02),(W-0.004,yb,zb+0.02),0.016,m_pt,mov,segs=16)
    tecido_chroma('EG_chroma',0.015,W-0.015,yb,zb,5.0,Y1-0.005,m_chr,mov)
    # dia a dia: pano enrolado na propria barra
    tubo('EQ_barra',(0.004,0.10,zb+0.02),(W-0.004,0.10,zb+0.02),0.016,m_pt,mov,segs=16); tubo('EQ_rolo',(0.02,0.10,zb+0.02),(W-0.02,0.10,zb+0.02),0.048,m_chr,mov,segs=28)
    for k,x in enumerate((0.70,1.78,2.82)):
        for pre in ('EG','EQ'): cb('%s_sup%d'%(pre,k),x,x+0.02,0.0,yb if LAY=='fundo' else 0.12,zb+0.036,zb+0.052,m_pt,mov)
    # dia de gravar: sofa e cadeira vao pro fundo, tapete enrolado, camera no tripe
    movel_sofa2('EG_sofa',fr2((W-0.36,Y2+0.05,0.0),90.0) if LAY=='fundo' else fr2((W-0.03,Y2+0.05,0.0),90.0),mov,m_couro,m_pes)
    movel_cadeira('EG_cad',fr2((0.86,4.74,0.0),140.0),mov,m_tela,m_plp,m_tec,m_cr)
    ct=(1.46,4.62)
    for k in range(3):
        a=math.radians(90+120*k); tubo('EG_tri%d'%k,(ct[0],ct[1],1.02),(ct[0]+0.40*math.cos(a),ct[1]+0.40*math.sin(a),0.0),0.011,m_pt,mov,segs=10)
    tubo('EG_tri_c',(ct[0],ct[1],0.85),(ct[0],ct[1],1.38),0.013,m_pt,mov,segs=12); cb('EG_cam',ct[0]-0.065,ct[0]+0.065,ct[1]-0.035,ct[1]+0.035,1.39,1.48,m_plp,mov,(0.008,3)); tubo('EG_cam_l',(ct[0],ct[1]-0.035,1.435),(ct[0],ct[1]-0.12,1.435),0.034,m_plp,mov,segs=24)
    manequim('EG_pessoa_a',1.98,yb+0.75,8.0,m_man,mov); manequim('EG_pessoa_b',1.05,1.72,-4.0,m_man,mov,-1.0)
    # a mesa anda 3 cm pra janela pro armario caber entre ela e o pilar
    for o in D.objects:
        if o.type=='MESH' and o.name.startswith(('ES_mesa','ES_monitor','ES_som','ES_tecla','ES_mouse','ES_bandeja','ES_livro_mesa','ES_torre','ES_regua','ES_cabo','EP_prat','EP_liv_p','EP_cx_prat')):
            o.data.transform(Matrix.Translation((0.0,0.035,0.0))); o.data.update()
    # ---------- luzes ----------''')
    q=troca(q,"    camera('CAM_est_mesa',(2.58,2.30,1.40),49.0,lente=22.0,shift_y=0.02)","    camera('CAM_est_mesa',(2.58,2.30,1.40),49.0,lente=22.0,shift_y=0.02)\n    camera('CAM_est_filma',(1.46,4.49,1.435),180.0,lente=24.0,shift_y=0.0)")
    q=troca(q,"camera('CAM_est_entrada',(2.28,0.42,1.45),13.0,","camera('CAM_est_entrada',(1.62,0.30,1.50),3.0,")
    # porta: aberta no uso normal, fechada atras do pano na gravacao. espelho sai do quadro na gravacao
    a=q.index("    fp=fr2((PX0+0.002,0.004,0.0),88.0)"); b=q.index("    # ---------- janela do fundo + bando + persiana ----------")
    blk=q[a:b].replace("'ES_pt_","PR_+'_pt_").replace("88.0)","AG_)")
    q=q[:a]+"    for PR_,AG_ in (('EN',88.0),('EG',0.0)):\n"+''.join('    '+l+'\n' for l in blk.rstrip('\n').split('\n'))+q[b:]
    q=q.replace("'ES_esp_m","'EN_esp_m").replace("'ES_esp_vidro","'EN_esp_vidro").replace("'ES_esp_fundo","'EN_esp_fundo")
    q=troca(q,"(0.60,0.49,0.36)","(0.78,0.66,0.50)")
    q=troca(q,"    tapete_pelo('EQ_tapete',","""    for nd in m_tap.node_tree.nodes:
        if nd.type=='MIX': nd.inputs[6].default_value=(0.60,0.43,0.26,1); nd.inputs[7].default_value=(0.94,0.74,0.49,1)
        if nd.type=='BSDF_PRINCIPLED': nd.inputs['Sheen Weight'].default_value=0.2
    tapete_pelo('EQ_tapete',""")
    compile(q,'b','exec'); B.clear(); B.write(q)
