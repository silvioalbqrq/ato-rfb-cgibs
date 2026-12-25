# Nota Técnica 2026.005 v1.01 — Simples Nacional na NF-e e na NFC-e

> Análise didática incluída em 25/12/2026, a partir do Portal da NF-e. Nota Técnica não é Ato Conjunto nem Ato Técnico Conjunto.

## Ficha do ato

| Campo | Informação |
|---|---|
| Número | Nota Técnica 2026.005, versão 1.01, NF-e modelo 55 e NFC-e modelo 65 |
| Publicação | V1.00 em 30/10/2026; v1.01 em 02/12/2026, aprovada pelo Ato Técnico Conjunto nº 13/2026 |
| Ementa | Atualizações para o Simples Nacional: campos para apuração assistida, `tpRegimeIBSCBS`, `cAtivSN`, grupo `gTribSN` e evento 412140 |
| Série | Nota Técnica do projeto NF-e/NFC-e — não confundir com a NT 2026.005 de CT-e, BP-e e NFCom, de mesmo número |

## 1. Em linguagem simples

É a NT que diz como a empresa do Simples informa IBS e CBS na nota de mercadoria: código da atividade por item e alíquota efetiva e valor de IBS/CBS do Simples, sem usar o grupo do regime regular. Para o Simples puro, isso passa a ser exigido com o marco de 01/03/2027.

## 2. O que determina (detalhado)

- `tpRegimeIBSCBS` no emitente: 1 = Simples com regime regular; 2, 3 e 4 = regime normal com opção pelo Simples pendente. Simples puro sem regime regular não informa o campo.
- `cAtivSN` por item: 01 revenda/venda de mercadoria industrializada (Anexo I), 02 demais bens materiais sem ICMS, 03 e 04 com incentivo da Zona Franca de Manaus, 90 operações não tributáveis.
- Grupo `gTribSN` no item, com `gIBSSN` (`pIBSSN`/`vIBSSN`) e `gCBSSN` (`pCBSSN`/`vCBSSN`), e totais correspondentes. Simples puro informa `gTribSN` e não o grupo regular; com regime regular, o inverso; excesso de sublimite sem regime regular combina grupo regular com CBS zerada e `gCBSSN`; MEI não informa grupo IBSCBS; monofasia de combustíveis usa grupo próprio.
- Evento 412140, Tributação do Simples Nacional, gerado pela Administração Tributária para apuração assistida — implementação futura, sem data.
- Rejeições de totais já em produção desde 14/12/2026: 1275, 1276, 1277 e 1284, quando o grupo é informado e não fecha. Não foi localizada rejeição por ausência de `cAtivSN` ou de `gTribSN`.

## 3. Quem é afetado

Optantes do Simples que emitem NF-e/NFC-e, ERPs, hubs e marketplaces. É a NT central do comércio do caso.

## 4. Vigência e prazos

- Schema e regras de totais em produção desde 14/12/2026 (adiamento do aviso de 13/11/2026, confirmado pelo Ato Técnico Conjunto nº 13/2026).
- Obrigação do Simples puro de emitir com IBS/CBS: 01/03/2027, pelo Ato Conjunto nº 27/2026; até 28/02/2027, sem destaque obrigatório.
- Evento 412140 sem data.

## 5. O que NÃO muda

Não define quem calcula a alíquota efetiva nem quem classifica o `cAtivSN`, não trata da NFS-e da oficina, não resolve DAS de janeiro/fevereiro de 2027 nem `regApIBSCBSSN`.

## 6. Relação com outros atos

Aprovada pelos Atos Técnicos Conjuntos nº 10 (v1.00) e 13 (v1.01). Leiaute geral na NT 2025.002; cronograma legal nos Atos Conjuntos nº 4, 7 e 27/2026 e no Comunicado Conjunto de 23/12/2026.

## 7. Checklist prático de estudo

1. ERP/hub já está na v1.01 e sabe preencher `cAtivSN` e `gTribSN`?
2. Quem classifica cada SKU no `cAtivSN` e quem calcula `pIBSSN`/`pCBSSN`: contador, ERP ou marketplace?
3. Preenchimento só em 01/03/2027 ou antecipado? Se antecipado, totais fechando para não cair nas rejeições 1275–1277 e 1284.
4. Devolução e retorno por recusa espelhando o documento original.

## 8. Efeito para empresa do Simples Nacional

Direto e central para o marketplace: a partir de 01/03/2027, cada item com `cAtivSN` e `gTribSN`, sem `tpRegimeIBSCBS=1` se não houver regime regular. Para a oficina, a NFS-e segue documentação própria.

## 9. Fontes oficiais

- Lista de Notas Técnicas do Portal da NF-e: https://www.nfe.fazenda.gov.br/portal/listaConteudo.aspx?tipoConteudo=04BIflQt1aY=
- Ato Técnico Conjunto nº 13/2026: https://www.cgibs.gov.br/upload/arquivos/202612/01174325-ato-tecnico-conjunto-13-2026-dfes-nfse-dere.pdf
- Atos Técnicos Conjuntos no CGIBS: https://www.cgibs.gov.br/atos-tecnicos-conjuntos
