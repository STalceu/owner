# Cozinha com as coisas de verdade: hoje e proposta. Medidas lidas nas fotos (passagem de 0,80 como regua, +-6%).
# origem no canto do fogao com a parede da area de servico; x vai pra passagem/porta, y vai pra janela.
import bpy,math,random
KL,KP,KH=3.50,3.05,2.45
def mat_pastilha(nome='CZ2_pastilha',lado=0.05):
    m,nt,b=_base(nome,True); N=nt.nodes.new; K=nt.links.new
    def mt(op,x,y=0.0,z=None):
        n=N('ShaderNodeMath'); n.operation=op
        for i,v in enumerate((x,y,z)):
            if v is None: continue
            if isinstance(v,(int,float)): n.inputs[i].default_value=v
            else: K(v,n.inputs[i])
        return n.outputs[0]
    g=N('ShaderNodeNewGeometry'); s=N('ShaderNodeSeparateXYZ'); K(g.outputs['Position'],s.inputs[0])
    u=mt('DIVIDE',s.outputs['X'],lado); v=mt('DIVIDE',s.outputs['Z'],lado); fu=mt('FRACT',u); fv=mt('FRACT',v)
    c=N('ShaderNodeCombineXYZ'); K(mt('FLOOR',u),c.inputs[0]); K(mt('FLOOR',v),c.inputs[1])
    w=N('ShaderNodeTexWhiteNoise'); w.noise_dimensions='2D'; K(c.outputs[0],w.inputs['Vector']); sv=w.outputs['Value']
    r=N('ShaderNodeValToRGB'); r.color_ramp.interpolation='CONSTANT'; e=r.color_ramp.elements
    e[0].position=0.0; e[0].color=(0.70,0.69,0.66,1); e[1].position=0.34; e[1].color=(0.33,0.33,0.33,1)
    for p,q in ((0.54,(0.36,0.28,0.21)),(0.70,(0.52,0.45,0.37)),(0.82,(0.21,0.22,0.24)),(0.92,(0.60,0.60,0.58))):
        x=e.new(p); x.color=(*q,1)
    K(sv,r.inputs[0])
    # metade das pastilhas tem desenho: losango com ponto no meio
    du=mt('ABSOLUTE',mt('SUBTRACT',fu,0.5)); dv=mt('ABSOLUTE',mt('SUBTRACT',fv,0.5)); d=mt('ADD',du,dv)
    des=mt('MULTIPLY',mt('GREATER_THAN',mt('SINE',mt('MULTIPLY',d,34.0)),0.25),mt('GREATER_THAN',mt('FRACT',mt('MULTIPLY',sv,7.31)),0.45))
    mx=N('ShaderNodeMix'); mx.data_type='RGBA'; K(mt('MULTIPLY',des,0.45),mx.inputs[0]); K(r.outputs[0],mx.inputs[6]); mx.inputs[7].default_value=(0.26,0.25,0.24,1)
    bd=mt('MINIMUM',mt('MINIMUM',fu,mt('SUBTRACT',1.0,fu)),mt('MINIMUM',fv,mt('SUBTRACT',1.0,fv))); jt=mt('LESS_THAN',bd,0.03)
    m2=N('ShaderNodeMix'); m2.data_type='RGBA'; K(jt,m2.inputs[0]); K(mx.outputs[2],m2.inputs[6]); m2.inputs[7].default_value=(0.55,0.54,0.52,1); K(m2.outputs[2],b.inputs['Base Color'])
    K(mt('ADD',0.16,mt('MULTIPLY',jt,0.5)),b.inputs['Roughness'])
    bp=N('ShaderNodeBump'); bp.inputs['Strength'].default_value=0.35; bp.inputs['Distance'].default_value=0.002; K(mt('SUBTRACT',1.0,jt),bp.inputs['Height']); K(bp.outputs[0],b.inputs['Normal'])
    m.diffuse_color=(0.45,0.42,0.38,1); return m
def mat_fosco_vidro(nome='CZ2_vidro_fantasia'):
    m,nt,b=_base(nome,True); b.inputs['Base Color'].default_value=(0.80,0.85,0.84,1); b.inputs['Roughness'].default_value=0.35; b.inputs['Transmission Weight'].default_value=0.85
    v=nt.nodes.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value=70.0; bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=0.4; bp.inputs['Distance'].default_value=0.003
    nt.links.new(v.outputs[0],bp.inputs['Height']); nt.links.new(bp.outputs[0],b.inputs['Normal']); vidro_sombra(m); m.diffuse_color=(0.8,0.85,0.84,1); return m
def tampo_furo(nome,x0,x1,y0,y1,z0,z1,h,m,col):
    a0,a1,b0,b1=h; vs=[]
    for z in (z0,z1): vs+=[(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z),(a0,b0,z),(a1,b0,z),(a1,b1,z),(a0,b1,z)]
    fs=[]
    for i in range(4):
        j=(i+1)%4; fs+=[(i,j,4+j,4+i),(8+i,12+i,12+j,8+j),(i,8+i,8+j,j),(4+i,4+j,12+j,12+i)]
    return obj(nome,vs,fs,m,col,bevel=(0.003,2))
def garrafa(nome,x,y,z,r,h,m,col,m_t=None):
    torno(nome,(x,y),[(0.0,z),(r*0.94,z),(r,z+0.01),(r,z+h*0.60),(r*0.80,z+h*0.70),(r*0.36,z+h*0.82),(r*0.34,z+h*0.93),(0.0,z+h*0.93)],m,col)
    torno(nome+'_t',(x,y),[(0.0,z+h*0.91),(r*0.42,z+h*0.91),(r*0.42,z+h),(0.0,z+h)],m_t or m,col)
def pote(nome,x,y,z,a,b,h,m,mt,col):
    cb(nome,x-a/2,x+a/2,y-b/2,y+b/2,z,z+h,m,col,(0.012,3)); cb(nome+'_t',x-a/2-0.004,x+a/2+0.004,y-b/2-0.004,y+b/2+0.004,z+h,z+h+0.016,mt,col,(0.005,3))
def panela(nome,x,y,z,r,h,m,mc,col):
    torno(nome,(x,y),[(0.0,z),(r*0.92,z),(r,z+0.015),(r,z+h),(r*1.03,z+h+0.004),(r*0.98,z+h+0.012),(r*0.5,z+h+0.035),(0.0,z+h+0.04)],m,col,segs=36); torno(nome+'_p',(x,y),[(0.0,z+h+0.038),(0.018,z+h+0.04),(0.022,z+h+0.062),(0.0,z+h+0.066)],mc,col)
    for s in (-1,1): tubo_c(nome+'_a%d'%s,[(x+s*r,y-0.035,z+h*0.8),(x+s*(r+0.035),y-0.03,z+h*0.83),(x+s*(r+0.035),y+0.03,z+h*0.83),(x+s*r,y+0.035,z+h*0.8)],0.006,mc,col)
def pratos(nome,x,y,z,n,r,m,col):
    for k in range(n): torno('%s_%d'%(nome,k),(x,y),[(0.0,z+k*0.012),(r*0.55,z+k*0.012),(r*0.97,z+k*0.012+0.018),(r,z+k*0.012+0.021),(r*0.55,z+k*0.012+0.006),(0.0,z+k*0.012+0.005)],m,col,segs=40)
def cafeteira(pre,x,y,z,m_v,m_p,m_i,col):
    cb(pre+'_c',x-0.13,x+0.13,y-0.02,y+0.13,z,z+0.29,m_v,col,(0.014,3)); cb(pre+'_t',x-0.13,x+0.13,y-0.13,y+0.13,z+0.20,z+0.30,m_v,col,(0.014,3)); cb(pre+'_b',x-0.13,x+0.13,y-0.14,y+0.13,z,z+0.035,m_p,col,(0.006,3))
    cb(pre+'_g',x-0.11,x+0.11,y-0.13,y-0.03,z+0.036,z+0.040,m_i,col); tubo(pre+'_bico',(x,y-0.075,z+0.21),(x,y-0.075,z+0.155),0.028,m_p,col); tubo(pre+'_cabo',(x,y-0.075,z+0.175),(x,y-0.21,z+0.168),0.012,m_p,col); tubo(pre+'_bt',(x+0.07,y-0.128,z+0.25),(x+0.07,y-0.145,z+0.25),0.018,m_i,col)
def planta_coz(on=True):
    for o in D.objects:
        if o.name.startswith(('CZ_teto','CZ_prat_')): o.hide_render=on
    for n in ('LGT_czs_reb','LGT_coz'):
        o=D.objects.get(n)
        if o: o.hide_render=on or n=='LGT_coz'
    for n in ('LGT_sal_prancheta','LGT_sal_vent','LGT_cop_vent'):
        o=D.objects.get(n)
        if o: o.hide_render=True
    o=D.objects.get('LGT_czs_prancheta')
    if o: o.hide_render=not on
LUZ_COZ=('LGT_czs_','LGT_coz','LGT_cop','LGT_sal_','LGT_cor')
def constroi_cozinha():
    global OX,OY
    OX,OY=57.62,1.26
    for o in list(D.objects):
        if o.name.startswith(('CZ_','CH_','CP_','CAM_coz_','LGT_czs_')) or (o.name.startswith('COZ_') and not o.name.startswith(('COZ_f_','COZ_soleira'))): apaga(o.name)
    # o muro da rua do quarto atravessava a cozinha: termina antes dela
    o=D.objects.get('QTX_muro')
    if o:
        for v in o.data.vertices:
            if v.co.x+o.location.x>57.3: v.co.x=57.3-o.location.x
        o.data.update()
    c=colecao('CZ_casca'); mov=colecao('CZ_moveis'); M=D.materials; rnd=random.Random(8)
    m_az=mat_azulejo('CZ2_azulejo',0.60,0.33,(0.60,0.61,0.60),(0.36,0.36,0.35),0.22,novo=True); m_ps=mat_pastilha()
    m_pi=mat_piso('CZ2_piso',0.60,57.72,1.40,(0.37,0.37,0.36),(0.43,0.43,0.42),(0.49,0.49,0.475),0.24,0.44,junta_l=0.009,novo=True)
    m_te=mat_s('CZ2_teto',(0.80,0.79,0.76),0.9,novo=True); m_al=M['ARE_caixilho_br']; m_gr=M['ARE_grade_br']; m_vd=M['EST_vidro']; m_pei=M['ARE_peitoril_gr']; m_pl=M['DET_placa_br']; m_ft=M['DET_preto_fosco']
    m_gn=mat_s('CZ2_granito',(0.013,0.013,0.014),0.14,var=0.05,esc=240.0,novo=True); m_br=mat_s('CZ2_mdf_branco',(0.78,0.78,0.76),0.35,novo=True); m_pm=mat_s('CZ2_mdf_preto',(0.022,0.023,0.026),0.42,novo=True)
    m_in=mat_s('CZ2_inox',(0.42,0.42,0.42),0.33,1.0,novo=True); m_alu=mat_s('CZ2_perfil',(0.55,0.55,0.56),0.32,1.0,novo=True); m_es=mat_s('CZ2_esmalte',(0.83,0.83,0.82),0.16,coat=0.4,novo=True); m_vp=mat_s('CZ2_vidro_preto',(0.012,0.012,0.014),0.07,var=0.02,novo=True)
    m_fe=mat_s('CZ2_ferro',(0.02,0.02,0.02),0.55,novo=True); m_vm=mat_s('CZ2_vermelho',(0.26,0.018,0.018),0.28,novo=True); m_az2=mat_s('CZ2_azul',(0.10,0.36,0.55),0.35,novo=True); m_lou=mat_s('CZ2_louca',(0.80,0.79,0.76),0.12,coat=0.5,novo=True)
    m_ole=mat_s('CZ2_oleo',(0.35,0.20,0.03),0.12,novo=True); m_ver=mat_s('CZ2_garrafa_verde',(0.03,0.075,0.02),0.10,novo=True); m_pc=mat_s('CZ2_pacote',(0.72,0.70,0.66),0.45,novo=True); m_pv=mat_s('CZ2_pacote_verde',(0.06,0.24,0.06),0.4,novo=True)
    m_mad=mat_madeira('CZ2_freijo',(0.30,0.17,0.08),(0.48,0.30,0.16)); m_ovo=mat_s('CZ2_ovo',(0.78,0.66,0.54),0.5,novo=True); m_pot=mat_s('CZ2_pote',(0.66,0.70,0.72),0.18,novo=True); m_ff=mat_fosco_vidro(); m_pano=mat_tecido('CZ2_pano',(0.06,0.20,0.09),0.3)
    m_ard=mat_s('CZ2_ardosia',(0.075,0.08,0.085),0.55,novo=True); m_cim=mat_s('CZ2_cimento',(0.27,0.26,0.24),0.9,novo=True); m_lar=mat_s('CZ2_laranja_fruta',(0.72,0.24,0.03),0.45,novo=True); m_ban=mat_s('CZ2_banana',(0.72,0.50,0.06),0.5,novo=True)
    # ---------- casca ----------
    cx('CZ_piso',-0.12,KL+0.15,0.0,KP+0.15,-0.05,0.0,m_pi,c); cx('CZ_teto',-0.12,KL+0.15,-0.15,KP+0.15,KH,KH+0.12,m_te,c)
    parede('CZ_e_pia','y',-0.15,0.0,-0.12,2.53,KH,[],m_az,c); parede('CZ_p_pia','y',0.0,0.012,0.0,KL,KH,[(2.55,3.35,0.0,2.05)],m_ps,c)
    parede('CZ_e_jan','y',KP,KP+0.15,-0.12,KL+0.15,KH,[(0.88,2.18,0.92,2.10)],m_az,c)
    parede('CZ_e_por','x',KL,KL+0.15,0.0,KP,KH,[(0.97,1.74,0.0,2.10)],m_az,c); parede('CZ_e_are','x',-0.12,0.0,0.0,KP,KH,[(1.15,2.88,0.12,2.14)],m_az,c)
    # ---------- janela ----------
    X0,X1,Z0,Z1=0.88,2.18,0.92,2.10; yj=KP+0.05
    for n,a,b,d,e in (('i',X0,X1,Z0,Z0+0.04),('s',X0,X1,Z1-0.04,Z1),('e',X0+0.0006,X0+0.04,Z0+0.001,Z1-0.001),('d',X1-0.04,X1-0.0006,Z0+0.001,Z1-0.001)): cb('CZ_jn_'+n,a,b,yj,yj+0.07,d,e,m_al,c)
    for k,(a,b,dy) in enumerate(((X0+0.04,1.55,0.012),(1.51,X1-0.04,0.040))):
        for n,p,q,d,e in (('i',a,b,Z0+0.041,Z0+0.081),('s',a,b,Z1-0.081,Z1-0.041),('e',a+0.0006,a+0.04,Z0+0.042,Z1-0.042),('d',b-0.04,b-0.0006,Z0+0.042,Z1-0.042)): cb('CZ_jf%d_%s'%(k,n),p,q,yj+dy,yj+dy+0.022,d,e,m_al,c)
        cx('CZ_jv%d'%k,a+0.04,b-0.04,yj+dy+0.009,yj+dy+0.013,Z0+0.08,Z1-0.08,m_vd,c)
    losango('CZ_jgrade','y',yj+0.085,yj+0.093,X0+0.02,X1-0.02,Z0+0.02,Z1-0.02,0.30,1.9,0.007,m_gr,c)
    cb('CZ_peitoril',X0-0.02,X1+0.02,KP-0.025,KP+0.15,Z0-0.025,Z0,m_pei,c)
    cb('CZ_prat_jan',0.92,1.98,KP-0.16,KP,2.185,2.205,m_ft,mov)
    for k,x in enumerate((1.12,1.78)): cb('CZ_prat_mf%d'%k,x,x+0.02,KP-0.12,KP,2.13,2.185,m_ft,mov)
    # ---------- porta de fora (parede da direita) e porta da area de servico (esquerda) ----------
    def folha(pre,fr,L,H,mg):
        for n,a,b,d,e in (('e',0.0,0.075,0.0,H),('d',L-0.075,L,0.0,H),('i',0.075,L-0.075,0.0,0.10),('m',0.075,L-0.075,0.96,1.03),('s',0.075,L-0.075,H-0.075,H)): cxr(pre+'_'+n,a,b,0.0,0.032,d,e,m_al,c,fr)
        cxr(pre+'_alm',0.075,L-0.075,0.009,0.023,0.10,0.96,m_al,c,fr); cxr(pre+'_vid',0.075,L-0.075,0.013,0.018,1.03,H-0.075,m_ff,c,fr)
        for s in (-1,1):
            k=-6
            while k<9:
                x=0.075+k*0.15; pts=[]
                for i in range(41):
                    z=1.03+(H-0.075-1.03)*i/40; xx=x+(z-1.03)*0.5 if s>0 else L-x-(z-1.03)*0.5
                    if 0.075<=xx<=L-0.075: pts.append((xx,0.026,z))
                if len(pts)>1: tubor('%s_g%d_%d'%(pre,s,k),pts[0],pts[-1],0.004,mg,c,fr,segs=6)
                k+=1
    for n,a,b,d,e in (('e',0.97,1.0,0.0,2.10),('d',1.71,1.74,0.0,2.10),('t',1.0,1.71,2.07,2.10)): cb('CZ_pf_'+n,KL-0.01,KL+0.15,a,b,d,e,m_al,c)
    folha('CZ_pff',fr2((KL+0.035,1.005,0.008),90.0),0.70,2.06,m_gr); tubo('CZ_pf_mac',(KL-0.05,1.06,1.0),(KL-0.05,1.17,1.0),0.009,m_ft,c); tubo('CZ_pf_mac2',(KL+0.01,1.06,1.0),(KL-0.05,1.06,1.0),0.009,m_ft,c)
    for n,a,b,d,e in (('e',1.15,1.18,0.12,2.14),('d',2.85,2.88,0.12,2.14),('t',1.18,2.85,2.11,2.14)): cb('CZ_pa_'+n,-0.12,0.012,a,b,d,e,m_al,c)
    cb('CZ_pa_sol',-0.14,0.012,1.15,2.88,0.10,0.122,m_al,c); folha('CZ_paf',fr2((0.0,2.01,0.125),90.0),0.83,1.985,m_gr)
    # ---------- la fora ----------
    cx('CZ_x_chao',-4.0,-0.14,-0.5,4.2,-0.05,0.30,m_ard,c); cb('CZ_x_deg',-0.46,-0.14,1.0,3.0,-0.05,0.16,m_ard,c); cx('CZ_x_muro',-4.1,-3.9,-0.5,4.2,0.0,1.55,m_ard,c); cx('CZ_x_muroj',-1.0,3.9,KP+1.05,KP+1.20,-0.4,1.72,m_cim,c)
    for i,(fonte,x,y,z,e) in enumerate((('ARX_mang_2',2.3,KP+2.0,1.7,1.0),('ARX_crotonv_1',0.7,KP+1.6,1.3,1.1),('ARX_crotonv_3',1.6,KP+1.7,1.35,1.2),('ARX_mang_2',-4.9,2.3,2.0,1.1))):
        so=D.objects.get(fonte)
        if so is None: continue
        apaga('CZ_x_pl%d'%i); vs=[v.co for v in so.data.vertices]; k=len(vs); cxx=sum(v.x for v in vs)/k; cy=sum(v.y for v in vs)/k; zz=min(v.z for v in vs)
        ob=D.objects.new('CZ_x_pl%d'%i,so.data); c.objects.link(ob); ob.scale=(e,e,e); ob.location=(OX+x-cxx*e,OY+y-cy*e,z-zz*e)
    # ---------- pia ----------
    A0,A1=0.71,2.46
    cb('CZ_pia_corpo',A0,A1,0.014,0.52,0.14,0.858,m_br,mov); tampo_furo('CZ_pia_tampo',A0-0.02,A1+0.01,0.013,0.565,0.86,0.90,(1.74,2.20,0.13,0.46),m_gn,mov); cb('CZ_pia_front',A0-0.02,A1+0.01,0.013,0.031,0.90,0.98,m_gn,mov)
    for k,(a,b) in enumerate(((1.878,2.455),(1.295,1.872))):
        cb('CZ_pia_pt%d'%k,a,b,0.522,0.540,0.145,0.795,m_br,mov); cb('CZ_pia_px%d'%k,a,b,0.522,0.556,0.797,0.832,m_alu,mov,(0.004,3))
    for k in range(4):
        z=0.145+k*0.178; cb('CZ_pia_gv%d'%k,0.715,1.289,0.522,0.540,z,z+0.140,m_pm,mov); cb('CZ_pia_gx%d'%k,0.715,1.289,0.522,0.556,z+0.142,z+0.170,m_alu,mov,(0.004,3))
    for n,a,b,d,e,z0,z1 in (('f',1.74,2.20,0.13,0.46,0.735,0.739),('a',1.736,1.741,0.13,0.46,0.736,0.899),('b',2.199,2.204,0.13,0.46,0.736,0.899),('c',1.74,2.20,0.126,0.131,0.736,0.899),('d',1.74,2.20,0.459,0.464,0.736,0.899)): cx('CZ_cuba_'+n,a,b,d,e,z0,z1,m_in,mov)
    tubo('CZ_cuba_r',(1.97,0.30,0.739),(1.97,0.30,0.743),0.035,m_fe,mov); tubo('CZ_tor_b',(2.03,0.012,1.12),(2.03,0.055,1.12),0.024,m_in,mov)
    tubo_c('CZ_tor',[(2.03,0.05,1.12),(2.03,0.09,1.14),(2.03,0.11,1.20),(2.03,0.14,1.25),(2.03,0.19,1.265),(2.03,0.24,1.24),(2.03,0.26,1.19),(2.03,0.262,1.15)],0.011,m_in,mov,segs=14); cb('CZ_tor_v',2.015,2.045,0.05,0.10,1.095,1.108,m_in,mov,(0.004,3))
    tubo('CZ_registro',(1.56,0.012,1.64),(1.56,0.045,1.64),0.026,m_in,mov); tubo('CZ_registro2',(1.56,0.04,1.64),(1.56,0.062,1.64),0.017,m_in,mov)
    cb('CZ_filtro',1.27,1.38,0.012,0.10,1.22,1.42,m_es,mov,(0.03,5)); tubo('CZ_filtro_b',(1.325,0.09,1.235),(1.325,0.135,1.205),0.009,m_in,mov)
    placa('CZ_tom_a','y',0.012,1,1.04,1.34,m_pl,c); placa('CZ_tom_b','y',0.012,1,0.22,1.27,m_pl,c); placa('CZ_int','x',KL,-1,0.80,1.30,m_pl,c); placa('CZ_tom_c','y',KP,-1,0.83,1.42,m_pl,c); placa('CZ_tom_d','y',KP,-1,2.42,1.42,m_pl,c); placa('CZ_tom_e','y',KP,-1,2.40,0.42,m_pl,c)
    tubo_c('CZ_cabo',[(1.04,0.03,1.34),(1.00,0.05,1.33),(0.92,0.045,1.20),(0.80,0.04,1.03),(0.70,0.03,0.95)],0.004,m_ft,mov)
    # ---------- fogao ----------
    F0,F1=0.17,0.67
    cb('CZ_fog_corpo',F0,F1,0.05,0.60,0.06,0.865,m_es,mov,(0.006,3)); cb('CZ_fog_porta',F0+0.012,F1-0.012,0.60,0.626,0.21,0.70,m_vp,mov,(0.008,3)); cb('CZ_fog_gav',F0+0.012,F1-0.012,0.60,0.622,0.075,0.195,m_vp,mov,(0.006,3)); cb('CZ_fog_painel',F0,F1,0.60,0.622,0.72,0.86,m_es,mov,(0.008,3))
    cb('CZ_fog_visor',F0+0.17,F1-0.17,0.622,0.626,0.765,0.81,m_vp,mov); tubo('CZ_fog_px',(F0+0.05,0.665,0.675),(F1-0.05,0.665,0.675),0.010,m_es,mov)
    for k,x in enumerate((F0+0.06,F1-0.06)): tubo('CZ_fog_pxa%d'%k,(x,0.625,0.675),(x,0.665,0.675),0.007,m_es,mov); tubo('CZ_fog_pe%d'%k,(x,0.55,0.0),(x,0.55,0.06),0.016,m_ft,mov)
    for k,x in enumerate((F0+0.045,F0+0.115,F1-0.115,F1-0.045,)): tubo('CZ_fog_bt%d'%k,(x,0.622,0.79),(x,0.645,0.79),0.017,m_ft,mov)
    cb('CZ_fog_mesa',F0+0.008,F1-0.008,0.055,0.595,0.865,0.874,m_in,mov,(0.004,3))
    for k,(x,y) in enumerate(((F0+0.13,0.20),(F1-0.13,0.20),(F0+0.13,0.46),(F1-0.13,0.46))):
        torno('CZ_fog_q%d'%k,(x,y),[(0.0,0.874),(0.042,0.874),(0.042,0.886),(0.030,0.892),(0.0,0.893)],m_fe,mov)
        for j in range(4):
            a=math.radians(45+90*j); tubo('CZ_fog_g%d%d'%(k,j),(x+0.025*math.cos(a),y+0.025*math.sin(a),0.905),(x+0.105*math.cos(a),y+0.105*math.sin(a),0.905),0.0055,m_fe,mov,segs=8)
            b=a+math.pi/2; tubo('CZ_fog_h%d%d'%(k,j),(x+0.105*math.cos(a),y+0.105*math.sin(a),0.905),(x+0.105*math.cos(b),y+0.105*math.sin(b),0.905),0.0055,m_fe,mov,segs=8); tubo('CZ_fog_i%d%d'%(k,j),(x+0.105*math.cos(a),y+0.105*math.sin(a),0.874),(x+0.105*math.cos(a),y+0.105*math.sin(a),0.905),0.005,m_fe,mov,segs=8)
    cb('CZ_fog_tampa',F0+0.01,F1-0.01,0.036,0.042,0.90,1.36,m_vd,mov); vs=[]; fs=[]
    for j in range(13):
        for i in range(15): u=i/14; z=0.672-0.30*j/12; vs.append((F0+0.13+0.26*u,0.678+0.006*math.sin(u*17+j*0.3)*(j/12),z))
    for j in range(12):
        for i in range(14): a=j*15+i; fs.append((a,a+1,a+16,a+15))
    obj('CZ_fog_pano',vs,fs,m_pano,mov,suave=True)
    # ---------- geladeira ----------
    gl=fr2((0.20,KP-0.045,0.0),-4.0); L=0.58
    cxr('CZ_gel_corpo',0.0,L,-0.55,0.0,0.05,1.50,m_es,mov,gl,(0.022,5)); cxr('CZ_gel_porta',0.0,L,-0.625,-0.556,0.065,1.44,m_es,mov,gl,(0.026,6)); cxr('CZ_gel_topo',0.0,L,-0.60,-0.02,1.445,1.505,m_es,mov,gl,(0.020,5)); cxr('CZ_gel_faixa',0.03,L-0.03,-0.606,-0.598,1.462,1.490,m_ard,mov,gl)
    cxr('CZ_gel_px',0.03,0.05,-0.645,-0.622,0.85,1.28,m_es,mov,gl,(0.006,3)); cxr('CZ_gel_ima',0.36,0.46,-0.6265,-0.6245,1.24,1.34,m_pc,mov,gl)
    for k,x in enumerate((0.05,L-0.05)): tubor('CZ_gel_pe%d'%k,(x,-0.52,0.0),(x,-0.52,0.06),0.020,m_ft,mov,gl)
    # ---------- armario preto ----------
    Q0,Q1,yq=2.74,3.44,KP-0.35
    for n,a,b,y0,z0,z1 in (('e',Q0,Q0+0.018,yq+0.02,0.0,1.90),('d',Q1-0.018,Q1,yq+0.02,0.0,1.90),('b',Q0+0.018,Q1-0.018,yq+0.02,0.05,0.07),('m1',Q0+0.018,Q1-0.018,yq+0.004,0.80,0.82),('m2',Q0+0.018,Q1-0.018,yq+0.004,1.17,1.19),('t',Q0+0.018,Q1-0.018,yq+0.02,1.88,1.90)): cb('CZ_arm_'+n,a,b,y0,KP-0.012,z0,z1,m_pm,mov)
    cx('CZ_arm_fun',Q0+0.018,Q1-0.018,KP-0.012,KP-0.006,0.05,1.89,m_pm,mov); cb('CZ_arm_rod',Q0+0.018,Q1-0.018,yq+0.04,yq+0.055,0.0,0.05,m_pm,mov)
    for k,(z0,z1) in enumerate(((0.055,0.797),(1.193,1.897))):
        for j,(a,b) in enumerate(((Q0+0.002,(Q0+Q1)/2-0.0015),((Q0+Q1)/2+0.0015,Q1-0.002))): cb('CZ_arm_p%d%d'%(k,j),a,b,yq,yq+0.018,z0,z1,m_pm,mov)
    # ---------- HOJE ----------
    b0=fr2((1.48,KP-0.36,0.0),0.0); es=lambda p: b0((p[0]*1.12,p[1],p[2]*1.22)); movel_estante_plastica('CH_est',es,mov,m_ft)
    zp=[0.122*1.22+0.004,0.452*1.22+0.004,0.782*1.22+0.004]
    cafeteira('CH_caf',1.63,KP-0.20,zp[2],m_vm,m_ft,m_in,mov); garrafa('CH_pim',1.86,KP-0.17,zp[2],0.022,0.13,m_lar,mov)
    for k,(x,m_) in enumerate(((1.57,m_vm),(1.70,m_pc),(1.83,m_pv))): sqr('CH_pac%d'%k,(x,KP-0.20,zp[1]+0.10),(0.062,0.055,0.10),0.7,0.6,m_,mov,nu=20,nv=12)
    panela('CH_pan',1.62,KP-0.20,zp[0],0.095,0.12,m_vm,m_ft,mov); pote('CH_pt_a',1.84,KP-0.20,zp[0],0.13,0.12,0.09,m_ft,m_ft,mov)
    for k,(x,y,h,m_) in enumerate(((1.24,0.20,0.27,m_ole),(1.17,0.16,0.25,m_ver),(1.10,0.21,0.23,m_ver),(1.32,0.17,0.22,m_ole))): garrafa('CH_gar%d'%k,x,y,0.90,0.032,h,m_,mov,m_ft)
    sqr('CH_acucar',(1.24,0.31,0.98),(0.075,0.045,0.082),0.6,0.6,m_pc,mov,nu=20,nv=12); pote('CH_azul',1.44,0.30,0.90,0.19,0.13,0.085,m_az2,m_az2,mov); torno('CH_termica',(1.55,0.17),[(0.0,0.90),(0.055,0.90),(0.058,1.02),(0.048,1.10),(0.035,1.13),(0.0,1.135)],m_lou,mov)
    for k in range(5): torno('CH_prato%d'%k,(2.33,0.22),[(0.0,0.94+k*0.022),(0.06,0.94+k*0.022),(0.115,0.965+k*0.022),(0.06,0.947+k*0.022),(0.0,0.946+k*0.022)],m_lou if k%2 else m_pot,mov)
    panela('CH_pan2',1.70,0.075+0.10,0.90,0.10,0.10,m_fe,m_in,mov) if False else None
    for k in range(4): torno('CH_copo%d'%k,(2.24+0.07*(k%3),0.40+0.07*(k//3)),[(0.0,0.90),(0.028,0.90),(0.033,1.01),(0.030,1.01),(0.026,0.906),(0.0,0.906)],m_vd,mov)
    torno('CH_talher',(2.41,0.44),[(0.0,0.90),(0.05,0.90),(0.052,1.04),(0.048,1.04),(0.046,0.906),(0.0,0.906)],m_ft,mov)
    for k in range(7): a=rnd.uniform(0,6.28); tubo('CH_col%d'%k,(2.41,0.44,0.92),(2.41+0.05*math.cos(a),0.44+0.05*math.sin(a),1.15+rnd.uniform(0,0.07)),0.005,m_mad if k%2 else m_in,mov,segs=8)
    sqr('CH_lixo',(KL-0.09,1.08,0.80),(0.07,0.10,0.14),0.8,0.8,m_pc,mov,nu=22,nv=14); pote('CH_top1',2.95,KP-0.17,1.90,0.22,0.16,0.05,m_pc,m_pc,mov); torno('CH_papel',(3.20,KP-0.17),[(0.0,1.90),(0.055,1.90),(0.055,2.12),(0.0,2.12)],m_lou,mov)
    pote('CH_gtop',0.42,KP-0.30,1.507,0.22,0.16,0.07,m_pot,m_pc,mov)
    def ovos(pre,x,y,z,n=3):
        cb(pre+'_b',x-0.13,x+0.13,y-0.09,y+0.09,z,z+0.022,m_pc,mov,(0.006,3))
        for i in range(5):
            for j in range(n): sqr('%s_%d%d'%(pre,i,j),(x-0.10+0.05*i,y-0.055+0.055*j,z+0.042),(0.020,0.020,0.026),1.0,1.0,m_ovo,mov,nu=14,nv=10)
    ovos('CZ_ovo',3.24,yq+0.15,0.822)
    # ---------- PROPOSTA ----------
    # balcao de 90 com fruteira, debaixo da janela
    B0,B1,yb,HB=1.27,2.17,KP-0.35,0.874; xm=B0+0.60
    for n,a,b in (('e',B0,B0+0.015),('m',xm,xm+0.015),('d',B1-0.015,B1)): cb('CP_bal_'+n,a,b,yb+0.018,KP-0.01,0.06,HB-0.025,m_br,mov)
    cb('CP_bal_base',B0+0.015,B1-0.015,yb+0.02,KP-0.01,0.06,0.075,m_br,mov); cx('CP_bal_fun',B0+0.015,B1-0.015,KP-0.010,KP-0.006,0.06,HB-0.025,m_br,mov); cb('CP_bal_tampo',B0-0.004,B1+0.004,yb-0.004,KP-0.002,HB-0.025,HB,m_mad,mov,(0.003,3))
    for k,(a,b) in enumerate(((B0+0.002,B0+0.306),(B0+0.309,xm+0.013))):
        cb('CP_bal_pt%d'%k,a,b,yb,yb+0.016,0.064,HB-0.028,m_br,mov); xx=b-0.035 if k==0 else a+0.035; tubo('CP_bal_px%d'%k,(xx,yb-0.022,0.56),(xx,yb-0.022,0.70),0.005,m_ft,mov)
        for z in (0.57,0.69): tubo('CP_bal_pa%d%d'%(k,int(z*100)),(xx,yb,z),(xx,yb-0.022,z),0.004,m_ft,mov,segs=8)
    for k,(x,y) in enumerate(((B0+0.04,yb+0.05),(B1-0.04,yb+0.05),(B0+0.04,KP-0.05),(B1-0.04,KP-0.05))): tubo('CP_bal_pe%d'%k,(x,y,0.0),(x,y,0.06),0.016,m_ft,mov)
    for k,z in enumerate((0.10,0.36,0.62)):
        a,b=xm+0.02,B1-0.02
        cb('CP_fru_%d'%k,a,b,yb+0.03,KP-0.03,z,z+0.008,m_br,mov); cb('CP_fru_f%d'%k,a,b,yb+0.022,yb+0.030,z,z+0.07,m_br,mov)
        for j in range(5):
            if k==2: tubo_c('CP_ban%d'%j,[(a+0.05+0.028*j,yb+0.08,z+0.03),(a+0.05+0.028*j,yb+0.13,z+0.045),(a+0.055+0.026*j,yb+0.19,z+0.05),(a+0.065+0.022*j,yb+0.24,z+0.085)],0.016,m_ban,mov,segs=12)
            else: sqr('CP_frt%d%d'%(k,j),(a+0.045+0.075*(j%3),yb+0.09+0.085*(j//3),z+0.046),(0.036,0.036,0.035),1.0,1.0,m_lar if k else m_ovo,mov,nu=20,nv=14)
    cafeteira('CP_caf',1.50,KP-0.20,HB,m_vm,m_ft,m_in,mov); torno('CP_termica',(1.76,KP-0.17),[(0.0,HB),(0.055,HB),(0.058,HB+0.12),(0.048,HB+0.20),(0.035,HB+0.23),(0.0,HB+0.235)],m_lou,mov)
    for k in range(3): torno('CP_xic%d'%k,(1.93+0.08*k,KP-0.15-0.05*(k%2)),[(0.0,HB),(0.024,HB),(0.036,HB+0.03),(0.038,HB+0.065),(0.035,HB+0.065),(0.022,HB+0.008),(0.0,HB+0.007)],m_lou,mov)
    # aereo de 80 em cima da pia, do lado do registro
    U0,U1,Zb=1.66,2.46,1.45
    cb('CP_aer_c',U0,U1,0.014,0.285,Zb,Zb+0.55,m_br,mov)
    for k in range(2): a=U0+0.002+k*0.399; cb('CP_aer_p%d'%k,a,a+0.397,0.287,0.304,Zb+0.002,Zb+0.548,m_br,mov); xx=a+0.365 if k==0 else a+0.032; tubo('CP_aer_x%d'%k,(xx,0.326,Zb+0.05),(xx,0.326,Zb+0.19),0.005,m_ft,mov); tubo('CP_aer_y%d'%k,(xx,0.304,Zb+0.06),(xx,0.326,Zb+0.06),0.004,m_ft,mov); tubo('CP_aer_z%d'%k,(xx,0.304,Zb+0.18),(xx,0.326,Zb+0.18),0.004,m_ft,mov)
    # bancada so com o do dia
    for k,(x,h,m_) in enumerate(((0.82,0.27,m_ole),(0.90,0.25,m_ver))): garrafa('CP_gar%d'%k,x,0.10,0.90,0.032,h,m_,mov,m_ft)
    torno('CP_talher',(1.02,0.12),[(0.0,0.90),(0.05,0.90),(0.052,1.04),(0.048,1.04),(0.046,0.906),(0.0,0.906)],m_ft,mov)
    for k in range(6): a=rnd.uniform(0,6.28); tubo('CP_col%d'%k,(1.02,0.12,0.92),(1.02+0.05*math.cos(a),0.12+0.05*math.sin(a),1.15+rnd.uniform(0,0.07)),0.005,m_mad if k%2 else m_in,mov,segs=8)
    for k in range(4): torno('CP_prato%d'%k,(2.33,0.20),[(0.0,0.92+k*0.022),(0.06,0.92+k*0.022),(0.115,0.945+k*0.022),(0.06,0.927+k*0.022),(0.0,0.926+k*0.022)],m_lou,mov)
    # nicho do armario preto: potes de mantimento
    for k,(x,h) in enumerate(((2.84,0.24),(2.97,0.24),(3.095,0.17))): pote('CP_pote%d'%k,x,yq+0.17,0.822,0.105,0.15,h,m_pot,m_ft,mov)
    # ---------- luz e cameras ----------
    luz('LGT_czs_sol','SUN',3.4,(1.5,6.0,5.0),rot=(-52.0,0.0,-24.0),cor=(1.0,0.94,0.85),ang=0.7); luz('LGT_czs_jan','AREA',50.0,(1.53,KP-0.03,1.52),rot=(-90.0,0.0,0.0),tam=(1.25,1.15),cor=(0.92,0.96,1.0))
    luz('LGT_czs_are','AREA',60.0,(-0.55,1.60,1.35),rot=(90.0,0.0,-90.0),tam=(0.85,1.8),cor=(0.95,0.97,1.0)); luz('LGT_czs_reb','AREA',26.0,(1.75,1.55,2.40),tam=(2.6,2.2),cor=(1.0,0.97,0.93))
    luz('LGT_coz','POINT',18.0,(1.75,1.50,2.32),cor=(1.0,0.93,0.84),raio=0.08); luz('LGT_czs_prancheta','AREA',85.0,(1.75,1.5,6.2),tam=(5.0,5.0),cor=(1.0,0.99,0.97)); D.objects['LGT_czs_prancheta'].hide_render=True
    k_=camera('CAM_coz_planta',(1.75,1.50,8.0),180.0,rx=0.0); k_.data.type='ORTHO'; k_.data.ortho_scale=4.0
    camera('CAM_coz_pia',(1.95,2.62,1.45),172.0,lente=18.0,shift_y=-0.03); camera('CAM_coz_janela',(2.10,0.64,1.45),7.0,lente=18.0,shift_y=-0.03)
    planta_coz(False); estudio('proposta')
    return {k:sum(1 for o in D.objects if o.name.startswith(k)) for k in ('CZ_','CH_','CP_')}
