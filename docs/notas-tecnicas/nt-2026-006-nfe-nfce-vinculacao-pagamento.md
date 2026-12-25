# Nota Técnica 2026.006 v1.02 — Vinculação da NF-e e da NFC-e com a transação de pagamento

> Análise didática incluída em 25/12/2026, a partir do Portal da NF-e. Nota Técnica não é Ato Conjunto nem Ato Técnico Conjunto.

## Ficha do ato

| Campo | Informação |
|---|---|
| Número | Nota Técnica 2026.006, versão 1.02, NF-e modelo 55 e NFC-e modelo 65 |
| Publicação | V1.00 em 25/08/2026; v1.02 em 02/12/2026, aprovada pelo Ato Técnico Conjunto nº 13/2026 |
| Ementa | Vinculação com a Transação de Pagamento do DF-e, peça preparatória do split payment: grupo `gPgtoVinc` e evento 110300 |
| Série | Nota Técnica do projeto NF-e/NFC-e — não confundir com a NT 2026.006 do BP-e, confirmação de embarque |

## 1. Em linguagem simples

Cria o lugar na nota, ou em evento posterior, para informar qual transação de pagamento corresponde àquela venda: identificador, meio de pagamento, CNPJ de quem recebe e instituição de pagamento. É a preparação técnica do split payment, ainda sem exigência de preenchimento em 2026.

## 2. O que determina (detalhado)

- Grupo opcional `gPgtoVinc` (YC), com até 99 pagamentos: `nPag`, `idTransacao`, `tpMeioPgto`, `CNPJReceb` e `CNPJBasePSP`.
- Evento 110300, Vinculação Pagamento, do emitente, para transação iniciada depois da autorização ou correção de vínculo.
- Meios localizados no Informe Técnico 2026.001: boleto, Pix QR Code, TED, Pix chave/estático, Pix automático e TEF/booktransfer. Cartão de crédito e dinheiro não aparecem na lista localizada — lacuna a confirmar.
- Rejeições só quando o grupo ou evento é usado: duplicidade de `nPag`/`idTransacao`, meio inválido (1273) e CNPJ do recebedor inválido (1274). Divergência localizada: o informe cita rejeição 1003 para meio inválido.

## 3. Quem é afetado

Emissores, ERPs, hubs, marketplaces e prestadores de pagamento. No marketplace, o ponto é quem é o `CNPJReceb`: plataforma ou lojista.

## 4. Vigência e prazos

- Produção do schema e das regras condicionais desde 14/12/2026, sem exigência de preenchimento em 2026.
- Obrigatoriedade ligada à entrada do split payment, com cronograma próprio ainda não fechado nesta NT. Marco de cobrança de 01/03/2027 não define, sozinho, o split.

## 5. O que NÃO muda

Não cria retenção, não define alcance do split payment sobre o Simples puro que recolhe no DAS e não substitui os grupos de pagamento e intermediador já existentes.

## 6. Relação com outros atos

Aprovada pelos Atos Técnicos Conjuntos nº 2 (v1.00), 10 (v1.01) e 13 (v1.02); Plataforma Pública do Split Payment no Ato Técnico Conjunto nº 17/2026.

## 7. Checklist prático de estudo

1. O hub guarda `idTransacao`, meio de pagamento e instituição de cada cobrança?
2. Quem será `CNPJReceb` na venda de marketplace?
3. Vínculo no XML ou pelo evento 110300, conforme a ordem cobrança/nota?

## 8. Efeito para empresa do Simples Nacional

Sem regra própria por regime e sem obrigação em 2026. O efeito futuro depende de como o split payment alcançar o Simples puro, ponto não fechado nesta NT — não presumir retenção sobre a parcela do DAS.

## 9. Fontes oficiais

- Lista de Notas Técnicas do Portal da NF-e: https://www.nfe.fazenda.gov.br/portal/listaConteudo.aspx?tipoConteudo=04BIflQt1aY=
- Ato Técnico Conjunto nº 2/2026: https://www.cgibs.gov.br/upload/arquivos/202608/24185346-20260821-ato-tecnico-conjunto-n-2-assinado-cgibs.pdf
- Ato Técnico Conjunto nº 13/2026: https://www.cgibs.gov.br/upload/arquivos/202612/01174325-ato-tecnico-conjunto-13-2026-dfes-nfse-dere.pdf
