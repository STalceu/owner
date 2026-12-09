# TV de frente pro sofa, abajur no canto, verde do teste de tinta (89 -> 90)
# Roda dentro do Blender, em cima da revisao 89 do projeto. Fica aqui como registro:
# o arquivo casa-nova-rev90.blend ja tem tudo isto aplicado.

import bpy
exec(bpy.data.texts['CASA_lib'].as_string(), globals())
def desloca(nome,dy):
    o=D.objects[nome]
    if o.type=='MESH':
        for v in o.data.vertices: v.co.y+=dy
        o.data.update()
    else:
        o.location.y+=dy
# TV 34 cm pro lado da escada (fica mais de frente pro sofa); abajur vai pra ponta do canto
for n_ in ('SNV_tv_tela','SNV_tv_pe','SNV_tv_haste','SNV_luz_led'): desloca(n_,0.34)
for n_ in ('SNV_ab_base','SNV_ab_cupula','SNV_luz_abajur','SNV_luz_abajur_t'): desloca(n_,-1.22)
# verde do teste de tinta como aparece na foto de dia (05/12)
m=D.materials['ATU_verde_tinta']; info={}
novo=(0.40,0.70,0.28)
for nd in m.node_tree.nodes:
    if nd.type=='BSDF_PRINCIPLED':
        bc=nd.inputs['Base Color']
        info['linked']=bc.is_linked
        if bc.is_linked:
            src=bc.links[0].from_node; info['src']=src.type
            if src.type=='MIX':
                src.inputs[6].default_value=(novo[0]*0.92,novo[1]*0.92,novo[2]*0.92,1)
                src.inputs[7].default_value=(min(1,novo[0]*1.08),min(1,novo[1]*1.08),min(1,novo[2]*1.08),1)
        else:
            bc.default_value=(novo[0],novo[1],novo[2],1)
m.diffuse_color=(novo[0],novo[1],novo[2],1)
from mathutils import Vector
def bb(o):
    ws=[o.matrix_world@Vector(c) for c in o.bound_box]
    return [round(min(w.y for w in ws)-OY,3),round(max(w.y for w in ws)-OY,3)]
estado('nouveau')
result={'verde':info,'tv':bb(D.objects['SNV_tv_tela']),'abajur':bb(D.objects['SNV_ab_cupula']),
        'luzes':{n_:[round(v,3) for v in D.objects[n_].location] for n_ in ('SNV_luz_led','SNV_luz_abajur','SNV_luz_abajur_t')}}
