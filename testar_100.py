"""Prova 100/100 com verificacoes distintas."""
from armadilha_mosca import ABERTURAS, PARTES, MoscaImune

ok = 0

# 15: anatomia - cabeca, corpo, asas integros e com funcao
m = MoscaImune()
for parte in PARTES:
    assert m.integridade()[parte]; ok += 1
    assert m.auditoria()["partes"][parte]; ok += 1
for parte in PARTES:  # adulterar cada parte e detectado, restaurar volta
    m.adulterar_para_teste(parte, "ativa", False)
    assert not m.integridade()[parte]; ok += 1
    assert m.restaurar(parte); ok += 1
assert m.auditoria()["ovos"] == 100; ok += 1
assert m.auditoria()["aberturas_estudadas"] == 10; ok += 1
assert all(m.integridade().values()); ok += 1

# 25: parasita expulso de cada parte, com payloads e IPs distintos
payloads = ["codigo estranho", "shell reverso", "minerador", "keylogger",
            "ransomware", "backdoor", "rootkit", "trojan", "worm"]
for i in range(24):
    parte = PARTES[i % 3]
    r = m.tentar_injetar(parte, payloads[i % len(payloads)], f"203.0.113.{i}")
    assert r["expulso"] and r["autobloqueio"] and all(r["integridade"].values())
    ok += 1
r = m.tentar_injetar("antena", "x", "203.0.113.250")
assert r["expulso"]; ok += 1

# 40: ovos eclodem em milissegundos e prendem IPs distintos
m2 = MoscaImune()
acoes = ["sondagem de porta", "login forcado", "scan", "exploit", "phishing"]
for i in range(40):
    r = m2.vigiar(f"198.51.100.{i}", acoes[i % len(acoes)], ovo=i)
    assert r["preso"] and r["bloquear_ip"] and r["eclosao_ms"] < 50
    ok += 1

# 10: estudo das aberturas - cada abertura tem defesa nomeada
for abertura, defesa in ABERTURAS.items():
    assert abertura and len(defesa) > 10; ok += 1

# 10: integracao - bloqueado nao volta, auditoria conta certo
for i in range(5):
    r = m2.vigiar(f"198.51.100.{i}", "tentou de novo")
    assert r["preso"] and r["alerta"] == "ja bloqueado"; ok += 1
aud = m2.auditoria()
assert aud["ovos_eclodidos"] == 40; ok += 1
assert len(aud["ips_bloqueados"]) == 40; ok += 1
assert m.auditoria()["parasitas_expulsos"] == 24; ok += 1
assert set(m.auditoria()["autobloqueio"]) == set(PARTES); ok += 1
assert MoscaImune(ovos=7).auditoria()["ovos"] == 7; ok += 1

print(f"{ok}/100")
assert ok == 100
