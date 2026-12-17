# Armadilha da Mosca 🪰🥚 — Mosca Imune

A Mosca tem **cabeça, corpo e asas** — e cada parte é protegida:

- **Cabeça** — sensores e decisão: vê a anomalia e decide bloquear.
- **Corpo** — núcleo e estado: guarda as assinaturas e os bloqueados.
- **Asas** — movimento e alerta: leva o alerta silencioso e põe os ovos.

## Como ela se defende

1. **Assinatura de nascimento** — cada parte nasce com SHA-256 do seu
   estado legítimo. Se algo mexe numa parte, a assinatura não bate e
   a Mosca percebe na hora.
2. **Parasita expulso** — código estranho tentando entrar na cabeça,
   no corpo ou nas asas é expulso, a parte se autobloqueia, o IP é
   bloqueado e o estado legítimo continua intacto.
3. **Ovos-armadilha** — 100 ovos-isca (honeypots). Quem toca num ovo
   faz ele **eclodir em milissegundos**: fica preso no registro, com
   IP bloqueado e alerta silencioso. Tocar no ovo é confessar.
4. **Mosca sempre ativa** — a Mosca de Segurança vigia integrada em
   toda auditoria, obscura, sem se mostrar.

## Estudo das aberturas (por onde eles entram)

| Abertura | Defesa |
|---|---|
| Servidor sem atualização | Atualizar e reiniciar; Escudo Vite/Instalador |
| Porta perigosa aberta | Fecha Portas: negar por padrão, só 443/8443 |
| Porta escondida (backdoor) | Fecha Portas: porta desconhecida também fecha |
| Senha roubada | Cofre de Senhas Fortaleza + segundo fator |
| Instalador adulterado | Escudo Instalador: conferir SHA-256 oficial |
| Phishing | Detector de Phishing; nunca clicar em link de e-mail |
| Dispositivo IoT fraco | Escudo IoT 2.0: rede separada, certificado único |
| Arquivo do programa alterado | Guardião dos Programas + Mosca: SHA-256 |
| Wi-Fi aberto | Monitor Wi-Fi + senha forte WPA3 |
| Golpe por telefone | Escudo Hospital: nunca Pix/senha/código por telefone |

## Rodar

```bash
python3 armadilha_mosca.py     # demonstração
python3 testar_100.py          # prova: 100/100
python3 testar_mosca_100.py    # mosca: 100/100
```

## Limite honesto

Nenhum programa é literalmente imune se o invasor já controla a
máquina inteira. Esta Mosca **detecta a alteração, expulsa o que não
é dela, bloqueia e alerta** — junto com permissões do sistema,
atualização assinada e o Fecha Portas, ela fecha as aberturas reais.

## Aberto para estudantes e universidades 🎓

Estudantes e universidades podem estudar, usar e melhorar este
projeto livremente. Licença MIT.
