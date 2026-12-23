# Ato Técnico Conjunto RFB/SUFIS/CGIBS/DIRETORIA-EXECUTIVA nº 2, de 21 de agosto de 2026 — Documentação técnica dos DF-e

> Análise didática para estudo e leitura posterior, elaborada em 23/12/2026 a partir da lista oficial do CGIBS, da lista da RFB e dos textos/reproduções oficiais localizados. Resumo com palavras próprias, sem reproduzir o ato na íntegra. **Atenção à série:** é Ato **Técnico** Conjunto, não Ato Conjunto normativo — as duas séries têm numeração própria e o mesmo número pode tratar de temas totalmente diferentes.

## Ficha

| Item | Informação |
|---|---|
| Ato | Ato Técnico Conjunto RFB/SUFIS/CGIBS/DIRETORIA-EXECUTIVA nº 2, de 21 de agosto de 2026 |
| Série | Atos Técnicos Conjuntos RFB/CGIBS (variantes SUFIS, SUANA e SUARA conforme o tema) |
| Data do ato | 21 de agosto de 2026 |
| Publicação/disponibilização | 24/08/2026 (lista do CGIBS); DOU de 24/08/2026, Edição 159-A, Seção 1 Extra A, p. 30, conforme reprodução oficial localizada |
| Tema em uma frase | Ver ementa e seção 1 |

## Ementa

> Dispõe sobre a aprovação conjunta da Secretaria Especial da Receita Federal do Brasil (RFB) e do Comitê Gestor do Imposto sobre Bens e Serviços (CGIBS) da documentação técnica dos documentos fiscais que especifica.

## 1. Em linguagem simples

Segundo pacote técnico dos documentos fiscais. O destaque didático é a entrada da **vinculação da nota à transação de pagamento** (NT 2026.006), peça preparatória do split payment: a nota passa a ter onde informar o vínculo com o pagamento. Também aprova manuais (MOC) de documentos novos ou reformulados: NFAg, NFGas e NF-e ABI (alienação de bens imóveis).

**Diferença que importa em toda a série:** o **Ato Conjunto normativo** (RFB/CGIBS, assinado pelas cúpulas) cria disciplina, cronograma, prazo e obrigação. O **Ato Técnico Conjunto** aprova ou ratifica **documentação técnica** — Nota Técnica, leiaute, manual, tabela, XSD, OpenAPI — ou, excepcionalmente como no nº 9, organiza o trabalho interno dos fiscos. Ler um ato técnico como se fosse cronograma de obrigatoriedade é o erro mais comum; ler um ato normativo como se trouxesse o leiaute é o erro inverso.

## 2. Documentação técnica aprovada/ratificada

- **NF-e 55 / NFC-e 65:** NT 2026.006 versão 1.00 (Vinculação com a Transação de Pagamento do DF-e); NT 2026.002 versão 1.10a (Emissão Offline, Autorização com Alerta e DANFE Simplificado Tipo 2); Informe Técnico 2023.002 versão 2.00 (Tabela de CFOP); Informe Técnico 2025.004 versão 1.20 (Tabela Índice de Mistura de Biocombustível); Informe Técnico 2026.001 versão 1.01 (Tabelas de Meios de Pagamento para Vinculação Pagamento).
- **BP-e modelo 63:** NT 2025.002 versão 2.00 (BP-e TA).
- **NFAg modelo 75:** MOC Visão Geral versão 1.00l; MOC Anexo I Leiaute e Regras de Validação versão 1.00l; MOC Anexo II Leiaute DANFAG versão 1.02. (Grafia da letra final da versão conforme reproduções; conferir no PDF oficial se 'l' minúsculo.)
- **NFGas modelo 76:** MOC Visão Geral versão 1.00g; MOC Anexo I versão 1.00g; MOC Anexo II Leiaute DANFGas versão 1.00a.
- **NF-e ABI modelo 77:** MOC Visão Geral versão 1.00a; MOC Anexo I versão 1.00a; Tabela de Códigos da NF-e ABI versão 1.00a.
- Onde baixar: https://dfe-portal.svrs.rs.gov.br e https://www.nfe.fazenda.gov.br .

> Versões acima são as confirmadas nas fontes da seção 9. Conteúdo interno de cada NT/manual (campos, fórmulas, regras de validação) só se afirma com a leitura do documento técnico correspondente; esta análise não inventa esse detalhe.

## 3. Quem deve agir

ERP/hub de NF-e/NFC-e (vinculação pagamento, offline, tabelas); emissores de BP-e, NFAg, NFGas e NF-e ABI. Contribuinte de varejo/marketplace: perguntar ao ERP/hub sobre o grupo de vinculação ao pagamento e meios de pagamento.

## 4. Vigência e prazos

Art. 2º: vigência na publicação no DOU e no site do CGIBS (24/08/2026). Cronogramas de homologação/produção de cada NT estão nas NTs, não resumidos aqui sem confirmação item a item.

Regra de leitura: **vigência do ato ≠ implantação de cada regra**. Homologação, produção e ativação de validações costumam estar na própria Nota Técnica ou em cronograma normativo. Sempre confira as três datas separadamente: data do ato, publicação e implantação técnica.

## 5. O que NÃO muda

- Não cria tributo nem alíquota por si só.
- Não fixa data de obrigatoriedade do split payment nem de cada documento; não cria obrigação de segregar tributo no pagamento.
- Não substitui a leitura da documentação técnica aprovada nem do Ato Conjunto normativo que fixa cronograma/obrigação, quando houver.

## 6. Relação com os Atos Conjuntos (normativos) e com a série técnica

Complementa o Ato Técnico nº 1 (novas versões/tabelas) e prepara, no documento fiscal, o split payment cuja plataforma é tratada nos Atos Técnicos nº 4, 5 e 17. Cronograma: Ato Conjunto nº 4/2026 e alterações. Não confundir com Ato Conjunto nº 2/2026 (split payment, série normativa).

## 7. Checklist

- [ ] ERP/hub já trata NT 2026.006 (vinculação) e Informe 2026.001 (meios de pagamento)? Em qual versão hoje (evoluiu para 1.01 no nº 10 e 1.02 no nº 13)?
- [ ] Tabelas CFOP/biocombustível atualizadas no cadastro?
- [ ] Confirmar a versão hoje implantada no sistema (a série técnica evolui rápido; a versão deste ato pode já ter sido sucedida).
- [ ] Separar, ao arquivar, Ato Técnico Conjunto nº 2 de Ato Conjunto normativo nº 2, se existir.

## 8. Efeito no caso Simples Nacional / marketplace / oficina NFS-e

Marketplace: relevante porque a vinculação nota–pagamento é a ponte futura com o split; sem cronograma neste ato. Oficina NFS-e: não trata de NFS-e. Simples: não menciona Simples/DAS.

> Caso de referência: comércio optante do Simples Nacional que vende por marketplace e presta serviços de oficina com NFS-e pelo Emissor Nacional web, sem presumir opção pelo regime regular de IBS/CBS. Quando o ato não menciona Simples/DAS, esta seção diz isso expressamente em vez de presumir dispensa ou incidência.

## 9. Fontes oficiais

- Lista oficial de Atos Técnicos Conjuntos do CGIBS: https://www.cgibs.gov.br/atos-tecnicos-conjuntos
- Lista oficial de Atos Técnicos Conjuntos da Receita Federal: https://www.gov.br/receitafederal/pt-br/acesso-a-informacao/acoes-e-programas/reforma-tributaria-do-consumo/legislacao/atos-tecnicos-conjuntos
- https://www.in.gov.br/web/dou/-/ato-tecnico-conjunto-rfb/sufis/cgibs/diretoria-executiva-n-2-de-21-de-agosto-de-2026-727518371

## Lacunas e pontos não confirmados

Grafia exata da versão 1.00l da NFAg (letra) a conferir no PDF oficial; demais versões confirmadas em reproduções convergentes do texto do DOU.
