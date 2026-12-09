# tinta(linha=...) leva junto o friso de latao, os chicotes e as sementes (91 -> 92)
# Roda dentro do Blender, em cima da revisao 91 do projeto. Fica aqui como registro:
# o arquivo casa-nova.blend ja tem tudo isto aplicado. Nada visivel muda na cena.

import bpy, math
exec(bpy.data.texts['CASA_lib'].as_string(), globals())
EXT7 = '''
# ---- extensao M7 ----
LINHA_BASE=1.56
SEGUEM_A_LINHA=('SNV_friso','SNV_chic_','SNV_sem_')
def linha_sala(h=None):
    # divisa da pintura da sala. Sem argumento devolve a altura atual.
    # Com altura, muda a tinta e leva junto o que nasce da divisa: friso de latao, chicotes e sementes.
    nos=D.materials['SAL_bicolor'].node_tree.nodes
    if h is None: return round(nos['CORTE'].inputs[1].default_value,3)
    nos['CORTE'].inputs[1].default_value=h
    for o in D.objects:
        if o.name.startswith(SEGUEM_A_LINHA): o.location.z=h-LINHA_BASE
    return h
def tinta(baixo=None,cima=None,linha=None):
    # teste de tinta na sala, cor em hexadecimal. Ex.: tinta(baixo='1E5A33') ; tinta(cima='EAE2D4') ; tinta(linha=1.20)
    # tinta(linha=1.56) devolve a divisa pra altura que existe na casa.
    nos=D.materials['SAL_bicolor'].node_tree.nodes
    if baixo: nos['BICOLOR'].inputs[6].default_value=_hex(baixo)
    if cima:
        nos['BICOLOR'].inputs[7].default_value=_hex(cima)
        mt=D.materials.get('SAL_teto')
        if mt is not None and mt.node_tree is not None:
            for nd in mt.node_tree.nodes:
                if nd.type=='BSDF_PRINCIPLED' and not nd.inputs['Base Color'].is_linked: nd.inputs['Base Color'].default_value=_hex(cima)
    if linha: linha_sala(linha)
    return (baixo,cima,linha)
'''
tx=D.texts['CASA_lib']
if '# ---- extensao M7 ----' not in tx.as_string():
    tx.from_string(tx.as_string()+EXT7)
exec(tx.as_string(), globals())
estado('nouveau')
