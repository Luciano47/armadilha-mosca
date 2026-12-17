"""Armadilha da Mosca - Mosca Imune (defensivo/educacional).

A Mosca tem cabeca, corpo e asas. Cada parte nasce com assinatura
SHA-256 do seu estado legitimo. Se algo tenta entrar numa parte,
virar parasita ou alterar a Mosca, ela percebe pela assinatura,
expulsa o parasita, se autobloqueia na parte atingida e alerta
em silencio. Os ovos sao armadilhas (honeypots): quem toca num ovo
faz ele eclodir em milissegundos, fica preso no registro e tem o
IP bloqueado.

Limite honesto: nenhum programa e literalmente imune se o invasor
ja controla a maquina inteira. O que esta Mosca faz e detectar a
alteracao, expulsar o que nao e dela, bloquear e alertar - junto
com permissoes do sistema, atualizacao assinada e o Fecha Portas.
"""
import hashlib
import time

from mosca_seguranca import MoscaSeguranca

# Estudo das aberturas: por onde entram -> defesa/programa que fecha.
ABERTURAS = {
    "servidor sem atualizacao": "atualizar e reiniciar; Escudo Vite/Instalador",
    "porta perigosa aberta": "Fecha Portas: negar por padrao, so 443/8443",
    "porta escondida (backdoor)": "Fecha Portas: porta desconhecida tambem fecha",
    "senha roubada": "Cofre de Senhas Fortaleza + segundo fator",
    "instalador adulterado": "Escudo Instalador: conferir SHA-256 oficial",
    "phishing": "Detector de Phishing + nunca clicar em link de e-mail",
    "dispositivo iot fraco": "Escudo IoT 2.0: rede separada, certificado unico",
    "arquivo do programa alterado": "Guardiao dos Programas + Mosca: SHA-256",
    "wifi aberto": "Monitor Wi-Fi + senha forte WPA3",
    "golpe por telefone": "Escudo Hospital: nunca Pix/senha/codigo por telefone",
}

PARTES = ("cabeca", "corpo", "asas")
FUNCAO = {
    "cabeca": "sensores e decisao: ve a anomalia e decide bloquear",
    "corpo": "nucleo e estado: guarda assinaturas e a lista de bloqueados",
    "asas": "movimento e alerta: leva o alerta silencioso e poe os ovos",
}


def _assinatura(parte, estado):
    bruto = f"{parte}|{FUNCAO[parte]}|{sorted(estado.items())}".encode()
    return hashlib.sha256(bruto).hexdigest()


class OvoArmadilha:
    """Ovo-isca: tocar nele e confessar. Eclode em milissegundos."""

    def __init__(self, numero):
        self.numero = numero
        self.eclodiu = False

    def tocar(self, ip, acao="sondagem"):
        inicio = time.perf_counter()
        self.eclodiu = True
        # A larva que nasce e uma vigia nova: registra e bloqueia.
        resultado = {
            "preso": True,
            "ovo": self.numero,
            "ip": ip,
            "acao": acao,
            "alerta": "invasor no ovo",
            "bloquear_ip": True,
        }
        resultado["eclosao_ms"] = (time.perf_counter() - inicio) * 1000
        return resultado


class MoscaImune:
    def __init__(self, ovos=100):
        self.mosca = MoscaSeguranca()  # mosca sempre ativa, integrada
        self._estado = {p: {"funcao": FUNCAO[p], "ativa": True} for p in PARTES}
        self._assinaturas = {p: _assinatura(p, self._estado[p]) for p in PARTES}
        self._autobloqueio = set()
        self._parasitas_expulsos = []
        self.ovos = [OvoArmadilha(i) for i in range(ovos)]
        self.bloqueados = set()

    # --- anatomia imune -------------------------------------------------
    def integridade(self):
        """Confere cabeca, corpo e asas contra a assinatura de nascimento."""
        return {p: _assinatura(p, self._estado[p]) == self._assinaturas[p]
                for p in PARTES}

    def tentar_injetar(self, parte, payload, ip="desconhecido"):
        """Parasita tentando entrar numa parte: expulso, parte travada."""
        if parte not in PARTES:
            return {"expulso": True, "motivo": "parte nao existe na Mosca"}
        self._parasitas_expulsos.append((parte, str(payload)[:40], ip))
        self._autobloqueio.add(parte)
        self.bloqueados.add(ip)
        self.mosca.vigiar(ip, "invasao parasita na mosca")
        return {
            "expulso": True,
            "parte": parte,
            "autobloqueio": True,
            "ip_bloqueado": ip,
            "integridade": self.integridade(),  # estado legitimo intacto
        }

    def adulterar_para_teste(self, parte, chave, valor):
        """Simula alguem mexendo por fora (so para provar a deteccao)."""
        self._estado[parte][chave] = valor

    def restaurar(self, parte):
        self._estado[parte] = {"funcao": FUNCAO[parte], "ativa": True}
        self._autobloqueio.discard(parte)
        return self.integridade()[parte]

    # --- ovos-armadilha -------------------------------------------------
    def vigiar(self, ip, acao="sondagem", ovo=0):
        if ip in self.bloqueados:
            return {"preso": True, "ip": ip, "alerta": "ja bloqueado",
                    "bloquear_ip": True, "eclosao_ms": 0.0}
        resultado = self.ovos[ovo % len(self.ovos)].tocar(ip, acao)
        self.bloqueados.add(ip)
        self.mosca.vigiar(ip, f"invasao ovo-armadilha {acao}")
        return resultado

    def auditoria(self):
        return {
            "partes": {p: FUNCAO[p] for p in PARTES},
            "integridade": self.integridade(),
            "autobloqueio": sorted(self._autobloqueio),
            "parasitas_expulsos": len(self._parasitas_expulsos),
            "ovos": len(self.ovos),
            "ovos_eclodidos": sum(o.eclodiu for o in self.ovos),
            "ips_bloqueados": sorted(self.bloqueados),
            "aberturas_estudadas": len(ABERTURAS),
        }


if __name__ == "__main__":
    m = MoscaImune()
    print("integridade:", m.integridade())
    print("parasita:", m.tentar_injetar("corpo", "codigo estranho", "203.0.113.9"))
    print("ovo:", m.vigiar("198.51.100.7", "sondagem de porta"))
    print("auditoria:", m.auditoria())
