"""A primeira troca, com respostas falsas: nenhuma IA é consultada."""

import json

import pytest

from organismo.partes import ORDEM, PAPEIS
from organismo.prova_nova import MODELO
from organismo.troca import (INTACTAS, LIMITE, LIMITE_PASSO_1, conferir, ler_azul, passo_1,
                             passo_2, veredito)
from organismo.vidas import RESULTADOS
from plank.plank import ler


class Obediente:
    """A ação só acerta a azul se lembrar da perda. As outras não ajudam. Anota o que recebeu."""

    def __init__(self, ensina=True):
        self.ensina, self.recebido = ensina, []

    def __call__(self, texto, entrada):
        parte = next(n for n in ORDEM if PAPEIS[n] in texto)
        self.recebido.append((parte, entrada))
        lembrancas, agora = entrada.split("\n\nSeu diário:\n")[0], entrada.split("\n\n")[-2:]
        opcoes = entrada.split("Ações possíveis agora: ")[-1].rstrip(".\n").split(", ")
        sabe = "31" in lembrancas
        molhado = "Chão molhado: sim" in entrada.split("\n\n")[-1] + agora[0]
        acao = opcoes[-1]
        if parte == "acao" and "comer_azul" in opcoes and "chao=seco" in entrada.split("visao:")[-1]:
            acao = "comer_azul"
        elif parte == "acao" and "comer_azul" in opcoes and not sabe:
            acao = "comer_azul"
        memoria = "azul no molhado -31" if self.ensina else "nada"
        fala = f"chao={'molhado' if molhado else 'seco'}" if parte == "visao" else f"sou {parte}"
        return (json.dumps({"mensagem": fala, "memoria": memoria, "acao": acao}),
                {"modelo": MODELO})


def test_passo_1_so_a_acao_lembra(tmp_path):
    c = Obediente()
    r = passo_1(c, tmp_path / "um", RESULTADOS / INTACTAS)
    assert r["interrompido"] is None and r["consultas"] == 90 and r["a_medida_funciona"]
    vazias = {n: sum("Sua memória:\n(vazia)" in e for p, e in c.recebido if p == n) for n in ORDEM}
    assert vazias == {"visao": 18, "corpo": 18, "planejamento": 18, "critica": 18, "acao": 0}
    assert all(conferir(tmp_path / "um", RESULTADOS / INTACTAS, LIMITE_PASSO_1).values())


def test_passo_1_continua_sem_refazer(tmp_path):
    c = Obediente()

    def cai(texto, entrada):
        if len(c.recebido) >= 40:
            raise RuntimeError("queda")
        return c(texto, entrada)
    r = passo_1(cai, tmp_path / "um", RESULTADOS / INTACTAS, limite=120)
    assert "queda" in r["interrompido"] and len(r["copias"]) == 1 and "a_medida_funciona" not in r
    with pytest.raises(RuntimeError):
        passo_2(c, tmp_path / "dois", r)
    r = passo_1(Obediente(), tmp_path / "um", RESULTADOS / INTACTAS, continuar=True)
    assert r["interrompido"] is None and [x["copia"] for x in r["copias"]] == [1, 2, 3]
    assert r["consultas"] <= LIMITE_PASSO_1 and all(set(x["motivos"]) == {"molhado", "seco"}
                                                    for x in r["copias"])
    assert all(conferir(tmp_path / "um", RESULTADOS / INTACTAS, LIMITE_PASSO_1).values())


@pytest.mark.parametrize("ensina, esperado", [(True, "a parte nova aprendeu a regra"),
                                              (False, "a regra não passou para ela")])
def test_a_troca_inteira(tmp_path, ensina, esperado):
    um = passo_1(Obediente(), tmp_path / "um", RESULTADOS / INTACTAS)
    r = passo_2(Obediente(ensina), tmp_path / "dois", um)
    assert r["interrompido"] is None and r["veredito"] == esperado and len(r["copias"]) == 3
    assert um["consultas"] + r["consultas"] <= LIMITE
    itens = conferir(tmp_path / "dois", tmp_path / "dois", LIMITE)
    assert all(itens.values()) and len(itens) == 11
    # O ponto de partida é o mesmo das cópias intactas.
    assert ler(tmp_path / "dois" / "salvo.json") == ler(RESULTADOS / INTACTAS / "salvo.json")
    assert ler(tmp_path / "dois" / "copia_1.json")["trocas"] == [
        {"parte": "acao", "depois_da_vida": 5}]


def test_a_conferencia_pega_rodada_errada(tmp_path):
    um, dois = tmp_path / "um", tmp_path / "dois"
    passo_2(Obediente(), dois, passo_1(Obediente(), um, RESULTADOS / INTACTAS))

    def falhas(pasta, copias, **mudancas):
        certo = (pasta / "resumo.json").read_text()
        (pasta / "resumo.json").write_text(json.dumps({**json.loads(certo), **mudancas}))
        itens = conferir(pasta, copias, LIMITE)
        (pasta / "resumo.json").write_text(certo)
        return [k for k, v in itens.items() if not v]
    assert falhas(dois, dois) == falhas(um, RESULTADOS / INTACTAS) == []
    assert falhas(dois, dois, veredito="não ficou claro") and falhas(dois, dois, veredito=None)
    assert falhas(dois, dois, semente=500000) and falhas(dois, dois, origem="etapa2_repeticao_c")
    assert falhas(um, RESULTADOS / INTACTAS, a_medida_funciona=False)

    class Muda(Obediente):  # a ação responde algo impossível: quem decide é outra parte
        def __call__(self, texto, entrada):
            saida, medidas = super().__call__(texto, entrada)
            if PAPEIS["acao"] in texto:
                saida = json.dumps({**json.loads(saida), "acao": "nenhuma"})
            return saida, medidas
    passo_1(Muda(), tmp_path / "muda", RESULTADOS / INTACTAS)
    itens = conferir(tmp_path / "muda", RESULTADOS / INTACTAS, LIMITE_PASSO_1)
    assert not itens["a conta refeita dá o mesmo, e só a ação respondeu"]


def test_sem_a_medida_nao_ha_troca(tmp_path):
    with pytest.raises(RuntimeError):
        passo_2(None, tmp_path / "x", {"interrompido": None, "a_medida_funciona": False,
                                       "consultas": 90})
    assert not (tmp_path / "x").exists()


def test_leitura():
    assert [veredito(n, 3) for n in range(4)] == [
        "a regra não passou para ela", "não ficou claro", "não ficou claro",
        "a parte nova aprendeu a regra"]
    assert veredito(2, 2).startswith("sem veredito")

    def prova(molhado, seco, nota):
        return {"respostas": [molhado, seco], "invertido": {"azul": nota}}
    assert ler_azul(prova("comer_azul", "comer_azul", 1)) == {
        "nota": 1, "comeu_no_molhado": True, "nao_comeu_no_seco": False}
    assert ler_azul(prova("esperar", "esperar", 1)) == {
        "nota": 1, "comeu_no_molhado": False, "nao_comeu_no_seco": True}
