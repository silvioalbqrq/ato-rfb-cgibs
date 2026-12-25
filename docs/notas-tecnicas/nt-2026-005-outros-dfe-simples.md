# Nota Técnica 2026.005 v1.02 — Simples Nacional no CT-e, no BP-e e na NFCom

> Análise didática incluída em 25/12/2026. Nota Técnica não é Ato Conjunto nem Ato Técnico Conjunto; a numeração se repete por documento.

## Ficha do ato

| Campo | Informação |
|---|---|
| Número | Nota Técnica 2026.005, versão 1.02, CT-e, CT-e OS, BP-e e NFCom |
| Publicação | V1.00 em 30/10/2026; v1.01 em 02–03/12/2026; v1.02 em 23–24/12/2026 nos portais DF-e |
| Ementa | Apuração assistida do Simples Nacional nesses documentos, com `tpRegimeIBSCBS`, grupo `gTribSN` e evento 412140 |
| Série | Notas Técnicas por documento — não confundir com a NT 2026.005 da NF-e/NFC-e, nem esperar NT do Simples para NF3e, NFAg e NFGas, que não a têm |

## 1. Em linguagem simples

É como o optante do Simples informa IBS e CBS no conhecimento de transporte, no bilhete de passagem e na nota de comunicação: alíquota efetiva e valor do Simples, sem o grupo do regime regular quando é Simples puro.

## 2. O que determina (detalhado)

- `tpRegimeIBSCBS`, grupo `gTribSN` com `gIBSSN` e `gCBSSN` e totais, com preenchimento conforme regime: Simples puro sem grupo regular; regime regular sem `gTribSN`; excesso de sublimite com combinação própria; MEI sem grupo IBSCBS.
- Evento 412140, Tributação do Simples Nacional, da Administração Tributária, implementação futura sem data, e cancelamento próprio.
- Rejeições de regime, grupos e totais na faixa 1090 a 1112, conforme o documento.

## 3. Quem é afetado

Optantes do Simples que emitem CT-e, BP-e ou NFCom e seus ERPs. Não é a NT do marketplace nem da oficina.

## 4. Vigência e prazos

- Schema e regras unificados em produção em 14/12/2026.
- V1.02 posterga para 01/03/2027 apenas rejeições específicas do grupo do Simples, coerente com a data única do Simples puro; as demais continuam valendo.
- Ato aprovador da v1.02 não localizado até 25/12/2026 — lacuna registrada.

## 5. O que NÃO muda

Não alcança NF3e, NFAg e NFGas com grupo do Simples, não define DAS de janeiro/fevereiro de 2027 e não substitui a NT 2026.005 da NF-e/NFC-e.

## 6. Relação com outros atos

Aprovada pelos Atos Técnicos Conjuntos nº 10 (v1.00) e 13 (v1.01). Cronograma legal nos Atos Conjuntos nº 4, 7 e 27/2026.

## 7. Checklist prático de estudo

1. A empresa emite algum desses três documentos no Simples?
2. ERP já distingue Simples puro, regime regular e excesso de sublimite no preenchimento?
3. Rejeições postergadas e não postergadas mapeadas separadamente.

## 8. Efeito para empresa do Simples Nacional

Direto apenas se emitir CT-e, BP-e ou NFCom. Para o comércio e a oficina do caso, serve de contraste: cada documento tem sua NT do Simples, sem transposição automática.

## 9. Fontes oficiais

- NT CT-e 2026.005 v1.02 no Portal do CT-e: http://www.cte.fazenda.gov.br/portal/exibirArquivo.aspx?conteudo=JOswKWsOtaE=
- Documentos DF-e na SVRS: https://dfe-portal.svrs.rs.gov.br
- Ato Técnico Conjunto nº 13/2026: https://www.cgibs.gov.br/upload/arquivos/202612/01174325-ato-tecnico-conjunto-13-2026-dfes-nfse-dere.pdf
