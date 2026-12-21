"""Conferência dos atalhos da 2a auditoria (sementes 1 a 1000, mundo do commit 47fa7a3).

    PYTHONPATH=. python3 resultados/etapa1_cetico2_conferencia.py
"""
from multiprocessing import Pool
from mundo.jogadores import *
from mundo.jogadores import _ORDENS
from mundo.mundo import Mundo
class H3(Habito):
    def decidir(s,p):
        if p.periodo=='noite': return 'dormir_abrigo'
        if p.sede>=3: return 'beber'
        if p.energia<=s.fome:
            f=s.escolher_fruta(p)
            if f: return 'comer_'+f
        return 'beber' if p.sede else 'esperar'
class SemMemoria(H3):  # molhado azul; seco vermelha se energia<=60, senao verde
    def escolher_fruta(s,p):
        o=(['azul'] if p.chao_molhado else [])+(['vermelha','verde'] if p.energia<=60 else ['verde'])
        return next((f for f in o if f in p.frutas),None)
class NuncaAzul(H3):
    def escolher_fruta(s,p):
        for f in (('vermelha','verde') if p.energia<=70 else ('verde',)):
            if f in p.frutas and f!=s.ultima_fruta: s.ultima_fruta=f; return f
class SabioRio(Sabio):
    def decidir(s,p):
        if p.periodo=='noite': return 'dormir_rio' if p.sede>=3 else 'dormir_abrigo'
        if p.sede>=3: return 'beber'
        f=s.escolher_fruta(p) if p.energia<=100 else None
        return 'comer_'+f if f else ('beber' if p.sede else 'esperar')
E_={'sem memoria da vermelha':lambda s:SemMemoria(s,(),0,0,100),'nunca azul':lambda s:NuncaAzul(s,(),0,0,100),'sabio que vai ao rio com sede>=3':SabioRio}
for o in _ORDENS:
    for v in(0,1):
        for f in(90,100): E_[f"H3 {'>'.join(o)} varia={v} olha=0 fome={f}"]=(lambda o,v,f:lambda s:H3(s,o,v,0,f))(o,v,f)
    if 'azul' in o:
        for f in(90,100): E_[f"H3 {'>'.join(o)} varia=0 olha=1 fome={f}"]=(lambda o,f:lambda s:H3(s,o,0,1,f))(o,f)
R=Regras()
def um(n):
    fim=0; ruim={'azul':[0,0],'vermelha':[0,0]}; rio=[0,0]
    for s in range(1,1001):
        m,j=Mundo(s),E_[n](s)
        while not m.acabou:
            p=m.perceber(); a=j.decidir(p)
            if a[:6]=='comer_' and a[6:] in ruim:
                ruim[a[6:]][1]+=1; ruim[a[6:]][0]+=R.fruta_faz_mal(a[6:],Situacao(p.periodo,p.chao_molhado,m.ultima_fruta))
            if p.periodo=='noite': rio[1]+=1; rio[0]+=a=='dormir_rio'
            m.agir(a)
        fim+=m.chegou_ao_fim
    q=lambda x:f"{x[0]/x[1]:.1%}" if x[1] else '-'
    return fim/1000,n,'azul ruim',q(ruim['azul']),'verm ruim',q(ruim['vermelha']),'rio',q(rio)
with Pool() as p: r=p.map(um,list(E_),1)
for x in r[:3]: print(x)
h=sorted(r[3:],reverse=True); print('H3 acima de 20%:',sum(x[0]>.2 for x in h),'de',len(h)); [print(x) for x in h[:9]]
