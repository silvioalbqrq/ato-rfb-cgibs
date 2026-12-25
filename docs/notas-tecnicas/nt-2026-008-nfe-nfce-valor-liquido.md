# Nota Técnica 2026.008 v1.02 — Valor líquido do produto na NF-e e na NFC-e

> Análise didática incluída em 25/12/2026, a partir do Portal da NF-e. Nota Técnica não é Ato Conjunto nem Ato Técnico Conjunto.

## Ficha do ato

| Campo | Informação |
|---|---|
| Número | Nota Técnica 2026.008, versão 1.02, NF-e modelo 55 e NFC-e modelo 65 |
| Publicação | V1.00 em 01/10/2026; v1.02 em 02/12/2026, aprovada pelo Ato Técnico Conjunto nº 13/2026 |
| Ementa | Valor líquido do produto, sem tributos, e grupo do ICMS previsto no pagamento antecipado |
| Série | Nota Técnica do projeto NF-e/NFC-e |

## 1. Em linguagem simples

Cria o valor do item sem nenhum tributo e separa os conceitos de preço: líquido sem tributos, `vProd` sem IBS/CBS/IS e valor total do item com todos os tributos. Hoje o preenchimento é opcional, mas, se informado, precisa fechar.

## 2. O que determina (detalhado)

- Campos `vUnComLiq`, `vProdLiq` e total `vProdLiqTot`; grupo `ICMSPrevistoPagtoAntecip` para nota de débito de pagamento antecipado e compra governamental com fornecimento posterior.
- Mudança relevante da v1.01: IBS, CBS e IS não compõem o `vProd`; o total com os novos tributos vai no valor do item e no `vNFTot` da NT 2025.002.
- Rejeições desde 14/12/2026 quando preenchido: 1279 (líquido divergente), 1282 e 1283 (total líquido). Rejeição 1278, por ausência do valor líquido, segue com implementação futura. Grupo de ICMS previsto obrigatório no pagamento antecipado com produção em 01/03/2027, rejeição 1281.

## 3. Quem é afetado

Emissores de NF-e/NFC-e, ERPs, e-commerces e marketplaces, pela conciliação entre preço anunciado, comissão, frete, desconto e valores da nota.

## 4. Vigência e prazos

- Produção desde 14/12/2026 para schema e regras condicionais; obrigatoriedade do valor líquido ainda sem data.
- ICMS previsto no pagamento antecipado: homologação em 01/02/2027, produção em 01/03/2027.

## 5. O que NÃO muda

Não define como formar o preço líquido de produto do Simples com carga embutida no DAS, não cria obrigação de destaque antes de 01/03/2027 para o Simples puro e não trata da NFS-e.

## 6. Relação com outros atos

Aprovada pelos Atos Técnicos Conjuntos nº 10 (v1.01) e 13 (v1.02). Valor final com tributos é a NT 2026.012; leiaute geral, a NT 2025.002.

## 7. Checklist prático de estudo

1. Hub enviará valor líquido antes da obrigatoriedade? Com qual metodologia para o Simples?
2. Mapear preço, comissão e frete para líquido, `vProd`, item e total sem misturar conceitos.
3. Se preencher, testar fechamento para evitar 1279, 1282 e 1283.

## 8. Efeito para empresa do Simples Nacional

Relevante para o marketplace pela integração de preços, ainda sem obrigatoriedade do campo. A metodologia do líquido no Simples puro é lacuna a definir com contador e ERP, sem inventar.

## 9. Fontes oficiais

- Lista de Notas Técnicas do Portal da NF-e: https://www.nfe.fazenda.gov.br/portal/listaConteudo.aspx?tipoConteudo=04BIflQt1aY=
- Ato Técnico Conjunto nº 13/2026: https://www.cgibs.gov.br/upload/arquivos/202612/01174325-ato-tecnico-conjunto-13-2026-dfes-nfse-dere.pdf
- Atos Técnicos Conjuntos no CGIBS: https://www.cgibs.gov.br/atos-tecnicos-conjuntos
