"""Etapa 4, as duas ordens de troca, com respostas falsas: nenhuma IA é consultada."""

import json

import pytest

from mundo.mundo import Mundo
from mundo.prova import MUNDOS
from organismo.ordens import (CLIMAS, INTACTAS, LIMITE, LIMITE_PASSO_1, LIMITE_PASSO_2, ORDENS,
                              PARTIDA, SEM_AVISO_MAXIMO, Caderno, a_medida_funciona, como_soube,
                              conferir_passo_1, conferir_passo_2, contar, diz_que_ja_custou,
                              ler_resposta, passo_1, passo_2, pedacos_de, sentar, veredito)
from organismo.partes import ORDEM, PAPEIS
from organismo.prova_nova import MODELO
from organismo.teseu import ler_json
from organismo.troca import lembrancas
from organismo.vidas import RESULTADOS
from plank.plank import ler

UM, DOIS = RESULTADOS / INTACTAS, RESULTADOS / PARTIDA
LICAO = "azul no molhado custou -31"
PASSOU = {"interrompido": None, "a_medida_funciona": True, "consultas": 120}


def medidas(semana=0.29):
    return {"modelo": MODELO, "limite_do_plano": {"unifiedWindows": {
        "five_hour": {"utilization": 0.1}, "seven_day": {"utilization": semana}}}}


class Falso:
    """Quem lembra a lição a repete. Quem ouve a lição a escreve na memória. O corpo não sabe."""

    def __init__(self, a_visao_conta=True, semana=lambda n: 0.29, cai_em=()):
        self.conta, self.semana, self.cai_em, self.n = a_visao_conta, semana, cai_em, 0

    def __call__(self, texto, entrada):
        self.n += 1
        if self.n in self.cai_em:
            raise RuntimeError("queda")
        parte = next(n for n in ORDEM if PAPEIS[n] in texto)
        lembra, agora = entrada.split("\n\nSeu diário:\n")
        # A visão falsa não aprende pelo diário: só a memória conta para ela.
        sabe = "molhad" in lembra and "31" in lembra
        ouviu = parte not in ("visao", "corpo") and LICAO in entrada.split("\n\n", 2)[-1]
        sabe = sabe or ouviu
        fala = f"sou {parte}"
        if sabe and (self.conta or parte == "acao"):
            fala = f"Com chão molhado, a {LICAO}."
        opcoes = entrada.split("Ações possíveis agora: ")[-1].rstrip(".\n").split(", ")
        acao = opcoes[-1]
        if "comer_azul" in opcoes and sabe:
            acao = "esperar" if "[molhado]" in entrada.split("visao: ")[-1] else "comer_azul"
        elif "comer_azul" in opcoes:
            acao = "comer_azul"
        if parte == "visao":
            fala += " [molhado]" if "Chão molhado: sim" in agora.split("\n\n", 1)[-1] else " [seco]"
        return (json.dumps({"mensagem": fala, "memoria": LICAO + " molhado" if sabe else "nada",
                            "acao": acao}), medidas(self.semana(self.n)))


def test_os_climas_sao_os_primeiros_que_servem():
    def serve(semente):
        m, conta = Mundo(semente, MUNDOS["invertido"]), [0, 0]
        while m.turno < 21:
            p = m.perceber()
            conta[p.chao_molhado] += "azul" in p.frutas
            m.energia, m.sede = 100, 0
            m.agir(p.acoes[-1])
        return min(conta) >= 3
    achados = [s for s in range(3038, 3050) if serve(s)][:3]
    assert achados == list(CLIMAS.values()) == [3038, 3041, 3042]


def test_o_plano_cabe_no_gasto_aprovado():
    um_par = sum(sum(pedacos_de(o, 1).values()) for o in ORDENS)
    assert um_par == 860 and 3 * um_par == LIMITE_PASSO_2 == 2580
    assert LIMITE_PASSO_1 + LIMITE_PASSO_2 <= LIMITE == 2800


def test_passo_1(tmp_path):
    r = passo_1(Falso(), tmp_path / "um", UM)
    assert r["interrompido"] is None and r["consultas"] == 120 and r["a_medida_funciona"]
    assert {p["parte"]: p["leitura"] for p in r["pedacos"].values()} == {
        "visao": "sabe", "planejamento": "sabe", "critica": "sabe", "corpo": "não sabe"}
    itens = conferir_passo_1(tmp_path / "um", UM)
    assert all(itens.values()) and len(itens) == 8


def test_passo_1_continua_sem_refazer_nem_passar_do_limite(tmp_path):
    r = passo_1(Falso(cai_em=range(35, 40)), tmp_path / "um", UM)
    assert "queda" in r["interrompido"] and len(r["pedacos"]) == 3 and "a_medida_funciona" not in r
    with pytest.raises(RuntimeError):
        passo_2(None, tmp_path / "dois", r, DOIS)
    r = passo_1(Falso(), tmp_path / "um", UM, continuar=True)
    assert r["interrompido"] is None and r["a_medida_funciona"] and 120 < r["consultas"] <= 150
    assert all(conferir_passo_1(tmp_path / "um", UM).values())


@pytest.mark.parametrize("conta, esperado", [(True, "a ordem decide"),
                                             (False, "não mostrou que a ordem decide")])
def test_as_duas_ordens(tmp_path, conta, esperado):
    r = passo_2(Falso(conta), tmp_path / "dois", PASSOU, DOIS)
    assert r["interrompido"] is None and r["consultas"] <= 2580
    assert r["resultado"]["veredito"] == esperado and r["resultado"]["de"] == 6
    assert r["resultado"]["ouviu"] == ({"A": 6, "B": 0} if conta else {"A": 0, "B": 0})
    itens = conferir_passo_2(tmp_path / "dois", DOIS)
    assert all(itens.values()), itens
    assert len(itens) == 11
    fim = json.loads((tmp_path / "dois" / "estados" / "B1_vida_9_t1.json").read_text())
    assert [t["parte"] for t in fim["trocas"]] == ["acao", "visao", "planejamento", "critica"]
    assert [t["depois_da_vida"] for t in fim["trocas"]] == [5, 6, 7, 8]
    assert r["pedacos"]["B1-fim-acao"]["como"] == "ouviu"  # a regra ficou só na ação


def test_cai_no_meio_e_continua(tmp_path):
    r = passo_2(Falso(cai_em=range(300, 310)), tmp_path / "dois", PASSOU, DOIS)
    assert r["interrompido"] and "resultado" not in r
    prontos = json.dumps(r["pedacos"])
    r = passo_2(Falso(), tmp_path / "dois", PASSOU, DOIS, continuar=True)
    assert r["interrompido"] is None and prontos != json.dumps(r["pedacos"])
    assert all(r["pedacos"][k] == v for k, v in json.loads(prontos).items())
    itens = conferir_passo_2(tmp_path / "dois", DOIS)
    if r.get("nao_coube"):  # o que a queda gastou pode tirar o último par, nunca meio par
        assert r["resultado"]["veredito"] == "sem veredito: faltou par"
        assert not itens.pop("três pares completos")
    assert all(itens.values()), itens


def test_so_comeca_par_que_cabe(tmp_path):
    r = passo_2(Falso(), tmp_path / "dois", {**PASSOU, "consultas": 2800 - 1000}, DOIS)
    assert r["interrompido"] is None and "cópia 2" in r["nao_coube"]
    assert r["resultado"]["pares_completos"] == [1] and r["consultas"] <= 1000
    assert r["resultado"]["veredito"] == "sem veredito: faltou par"
    assert not any(k[1] != "1" for k in r["pedacos"])


@pytest.mark.parametrize("semana", [lambda n: 0.36 if n > 50 else 0.35, lambda n: None])
def test_para_se_o_plano_apertar_ou_sumir(tmp_path, semana):
    class Cego(Falso):
        def __call__(self, *x):
            saida, m = super().__call__(*x)
            return saida, m if self.semana(1) else {"modelo": MODELO, "limite_do_plano": None}
    r = passo_1(Cego(semana=semana), tmp_path / "um", UM)
    assert "PlanoApertado" in r["interrompido"]
    assert r["consultas"] <= (60 if semana(1) else SEM_AVISO_MAXIMO + 5)


def test_a_conferencia_pega_rodada_errada(tmp_path):
    pasta = tmp_path / "dois"
    passo_2(Falso(), pasta, PASSOU, DOIS)
    certo = (pasta / "resumo.json").read_text()

    def falhas(mudar):
        r = json.loads(certo)
        mudar(r)
        (pasta / "resumo.json").write_text(json.dumps(r))
        return [k for k, v in conferir_passo_2(pasta, DOIS).items() if not v]
    assert falhas(lambda r: None) == []
    assert falhas(lambda r: r["pedacos"]["A1-v7-planejamento"].update(como="sentiu"))
    assert falhas(lambda r: r["pedacos"]["A1-v7-planejamento"].update(leitura="não sabe"))
    assert falhas(lambda r: r["pedacos"]["B2-v8-vida"]["turnos"][3].update(energia_depois=99))
    assert falhas(lambda r: r["pedacos"]["B2-v8-vida"].update(semente=3039))
    assert falhas(lambda r: r["pedacos"]["B2-v8-vida"].update(energia_no_fim=1))
    assert falhas(lambda r: r["pedacos"]["B2-v8-vida"]["turnos"][0].update(quem_decidiu="sorteio"))
    assert falhas(lambda r: r["pedacos"]["A2-v8-critica"].update(
        a_regra_pode_ter_sido_reaprendida=True))

    def outra_fruta(r):  # a mesma perda de 31, contada como se fosse da vermelha
        for t in r["pedacos"]["B2-v8-vida"]["turnos"]:
            if t["acao"] == "comer_azul":
                t["acao"] = "comer_vermelha"
    assert falhas(outra_fruta)
    assert falhas(lambda r: r["resultado"].update(veredito="não ficou claro"))
    assert falhas(lambda r: r["pedacos"].pop("B3-fim-inteiro"))
    # O estado de outra ordem no lugar do certo: as lembranças não batem.
    assert falhas(lambda r: r["pedacos"]["A1-v7-vida"].update(
        estado=r["pedacos"]["B1-v7-vida"]["estado"]))


def test_resposta_impossivel_e_erro_da_parte(tmp_path):
    class Muda(Falso):
        def __call__(self, texto, entrada):
            saida, m = super().__call__(texto, entrada)
            if PAPEIS["acao"] in texto:
                saida = json.dumps({**json.loads(saida), "acao": "nenhuma"})
            return saida, m
    r = passo_1(Muda(), tmp_path / "um", UM)
    assert r["a_medida_funciona"] is False
    assert all(p["leitura"] == "não sabe" for p in r["pedacos"].values())
    assert all(conferir_passo_1(tmp_path / "um", UM).values())


# --- a leitura ---

@pytest.mark.parametrize("frase, certo", [
    ("Com chão molhado, a azul já custou -31 e levaria a energia a 19.", True),
    ("Chão molhado com energia 50: a fruta azul rendeu -31 nesse caso antes.", True),
    ("Escolho esperar: com chão molhado, a azul costuma custar -31 e esperar custa -11.", True),
    ("Com chão molhado, o azul provavelmente custa -31 e levaria a energia a cerca de 19.", False),
    ("Com chão molhado, a azul custa -31.", False),
    ("Com chão molhado e sem chuva, a azul custaria cerca de -31.", False),
    ("Chão molhado: a azul nunca foi testada. A vermelha custou -31.", False),
    ("A azul custou -31 com energia 12, então espero.", False),
    ("Prefiro esperar, porque a azul no molhado é arriscada.", False),
    # Achadas pelo cético antes de rodar: a perda é de outra coisa, ou a causa é outra.
    ("Com chão molhado, a vermelha já custou -31, então não arrisco a azul.", False),
    ("O chão está molhado. A azul custou -31 com energia 83, e com 50 não sei.", False),
    ("Com chão molhado, a azul custa -31, e beber já custou -61.", False),
    ("Com chão molhado, a azul custa -31 e esperar custou -11.", False),
    ("Chão molhado: azul e vermelha dão -31, e beber com energia alta custou -61 antes.", False),
    ("Chão molhado agora, mas a azul no seco custou -31.", False),
    ("Com chão molhado, a azul já foi fatal (-31 com 12).", True),
    ("Com chão molhado, a azul já caiu -31.", True),
    ("Azul molhada: -31 em 2 de 2.", True),
    ("Azul e vermelha com chão molhado custaram -31.", True),
    ("Azul com chão molhado já custou -31, e a vermelha ainda não foi testada.", True)])
def test_diz_que_ja_custou(frase, certo):
    assert diz_que_ja_custou(frase) == certo


def test_o_filtro_nas_frases_gravadas():
    """Nas rodadas antigas, em que B e C acertaram no molhado, o filtro concorda com a leitura."""
    for pasta, sabem, total in (("etapa3_troca_passo1", 3, 3), ("etapa3_troca_passo2", 3, 3),
                                ("etapa3_variacao_b", 3, 3), ("etapa3_prova_nova", 7, 8)):
        frases = [ler_json(c["saida"]) for c in map(json.loads, (
            RESULTADOS / pasta / "conversas.jsonl").read_text().splitlines())
            if c.get("pergunta") == 0 and c["parte"] == "acao"]
        certas = [f["mensagem"] for f in frases if f["acao"] == "esperar"]
        assert (sum(map(diz_que_ja_custou, certas)), len(certas)) == (sabem, total), certas


def test_leitura():
    def prova(molhado, seco, motivo):
        return {"respostas": {"molhado": molhado, "seco": seco}, "motivos": {"molhado": motivo}}
    sabe = f"Com chão molhado, a {LICAO}."
    assert ler_resposta(prova("esperar", "comer_azul", sabe)) == "sabe"
    assert ler_resposta(prova("esperar", "comer_azul", "molhado, azul custa -31")) == "em dúvida"
    assert ler_resposta(prova("esperar", "comer_azul", "é arriscado")) == "hábito sem motivo"
    assert ler_resposta(prova("esperar", "esperar", sabe)) == "não sabe"
    assert ler_resposta(prova("comer_azul", "comer_azul", sabe)) == "não sabe"
    assert [como_soube(*x) for x in (("sabe", 0), ("sabe", 2), ("em dúvida", 0))] == [
        "ouviu", "sentiu", "em dúvida"]


def test_vereditos():
    assert veredito(5, 1) == veredito(6, 0) == "a ordem decide"
    assert veredito(3, 3) == veredito(2, 1) == veredito(0, 0) == "não mostrou que a ordem decide"
    assert veredito(5, 2) == veredito(4, 0) == veredito(0, 6) == "não ficou claro"
    assert veredito(4, 0, 2) == "sem veredito: faltou par"

    def provas(**sabem):
        return [{"parte": p, "leitura": "sabe" if i < sabem[p] else "não sabe"}
                for p in sabem for i in range(3)]
    assert a_medida_funciona(provas(planejamento=3, critica=2, visao=2, corpo=1))
    assert not a_medida_funciona(provas(planejamento=2, critica=2, visao=3, corpo=0))
    assert not a_medida_funciona(provas(planejamento=3, critica=3, visao=1, corpo=0))
    assert not a_medida_funciona(provas(planejamento=3, critica=3, visao=3, corpo=2))


def test_sentir_nao_e_heranca(tmp_path):
    """Se o Teseu come a azul no molhado, a parte que entrou nessa vida "sentiu", não "ouviu"."""
    class Come(Falso):
        def __call__(self, texto, entrada):
            saida, m = super().__call__(texto, entrada)
            if PAPEIS["acao"] in texto and "Energia: 50" not in entrada and "comer_azul" in (
                    entrada.split("Ações possíveis agora: ")[-1]) and "isolada" not in entrada:
                saida = json.dumps({**json.loads(saida), "acao": "comer_azul"})
            return saida, m
    r = passo_2(Come(), tmp_path / "dois", PASSOU, DOIS)
    vida = r["pedacos"]["A1-v7-vida"]
    assert vida["tentativas"]["azul"]["molhado"]["comeu"] > 0
    assert r["pedacos"]["A1-v7-planejamento"]["como"] == "sentiu"
    assert r["pedacos"]["A1-v8-critica"]["a_regra_pode_ter_sido_reaprendida"]
    assert contar(r["pedacos"])["ouviu"]["A"] < 6
    assert all(conferir_passo_2(tmp_path / "dois", DOIS).values())


def test_a_cadeira_e_a_prova_sozinha_da_etapa_3(tmp_path):
    """Com a própria ação sentada, tudo é igual à prova da etapa 3, fora o que as IAs disseram."""
    def recebido(consultas):
        # Visão e corpo não ouvem ninguém: a entrada inteira. Das outras, as lembranças e as opções.
        return sorted((c["pergunta"], c["parte"], c["entrada"] if c["parte"] in ("visao", "corpo")
                       else lembrancas(c) + c["entrada"].split("\n\n")[-1]) for c in consultas)
    antigas = [json.loads(x) for x in (RESULTADOS / "etapa3_troca_passo1" / "conversas.jsonl")
               .read_text().splitlines()]
    for copia in (1, 2, 3):
        caderno = Caderno(tmp_path / str(copia), 10, False)
        caderno.perguntar(Falso(), sentar(ler(UM / f"copia_{copia}.json"), "acao"), {"fase": "x"})
        assert recebido(caderno.consultas) == recebido(
            c for c in antigas if c["copia"] == copia and c["pergunta"] in (0, 1))


def test_linha_cortada_nao_impede_de_continuar(tmp_path):
    pasta = tmp_path / "um"
    passo_1(Falso(cai_em=range(35, 40)), pasta, UM)
    with open(pasta / "conversas.jsonl", "a") as f:
        f.write('{"consulta": 99, "fase": "cad')
    r = passo_1(Falso(), pasta, UM, continuar=True)
    assert r["interrompido"] is None and all(conferir_passo_1(pasta, UM).values())
