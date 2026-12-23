# Ato Técnico Conjunto RFB/CGIBS nº 1, de 31 de julho de 2026 — Documentação técnica dos DF-e

> Análise didática para estudo e leitura posterior, elaborada em 23/12/2026 a partir da lista oficial do CGIBS, da lista da RFB e dos textos/reproduções oficiais localizados. Resumo com palavras próprias, sem reproduzir o ato na íntegra. **Atenção à série:** é Ato **Técnico** Conjunto, não Ato Conjunto normativo — as duas séries têm numeração própria e o mesmo número pode tratar de temas totalmente diferentes.

## Ficha

| Item | Informação |
|---|---|
| Ato | Ato Técnico Conjunto RFB/CGIBS nº 1, de 31 de julho de 2026 |
| Série | Atos Técnicos Conjuntos RFB/CGIBS (variantes SUFIS, SUANA e SUARA conforme o tema) |
| Data do ato | 31 de julho de 2026 |
| Publicação/disponibilização | não informada na lista do CGIBS consultada em 23/12/2026; DOU de 03/08/2026 (edição extra, conforme reprodução do texto oficial) |
| Tema em uma frase | Ver ementa e seção 1 |

## Ementa

> Dispõe sobre a aprovação conjunta do Comitê Gestor do Imposto sobre Bens e Serviços (CGIBS) e da Secretaria Especial da Receita Federal do Brasil (RFB) da documentação técnica dos documentos fiscais que especifica e ratifica a documentação técnica anteriormente disponibilizada, conforme especifica.

## 1. Em linguagem simples

É o ato inaugural da série técnica. Ele faz dois movimentos distintos: **aprova** versões novas (art. 1º) e **ratifica** versões que já haviam sido disponibilizadas antes (arts. 2º e 3º), dando-lhes chancela formal conjunta de RFB e CGIBS. Ratificar não é republicar conteúdo novo: é confirmar oficialmente o que já circulava. Para o leitor, a lição prática é separar sempre 'versão aprovada agora' de 'versão ratificada'.

**Diferença que importa em toda a série:** o **Ato Conjunto normativo** (RFB/CGIBS, assinado pelas cúpulas) cria disciplina, cronograma, prazo e obrigação. O **Ato Técnico Conjunto** aprova ou ratifica **documentação técnica** — Nota Técnica, leiaute, manual, tabela, XSD, OpenAPI — ou, excepcionalmente como no nº 9, organiza o trabalho interno dos fiscos. Ler um ato técnico como se fosse cronograma de obrigatoriedade é o erro mais comum; ler um ato normativo como se trouxesse o leiaute é o erro inverso.

## 2. Documentação técnica aprovada/ratificada

- **Aprovadas (art. 1º) — NF-e modelo 55 e NFC-e modelo 65:** Nota Técnica 2026.002 versão 1.10; Nota Técnica 2025.002 versão 1.51; Nota Técnica 2026.007 versão 1.00.
- **Aprovada (art. 1º) — CT-e modelo 57, CT-e OS modelo 67 e GTV-e modelo 64:** Nota Técnica 2026.002 versão 1.01.
- **Aprovada (art. 1º) — BP-e modelo 63:** Nota Técnica 2026.002 versão 1.01. **NF3e modelo 66:** NT 2026.002 versão 1.01. **NFCom modelo 62:** NT 2026.002 versão 1.01.
- **Ratificadas (art. 2º) — NF-e/NFC-e:** NT 2025.002-RTC versões 1.40 e 1.50; NT 2026.001 versão 1.02b.
- **Ratificadas (art. 2º):** CT-e/CT-e OS/GTV-e NT 2026.002-RTC versão 1.00; BP-e NT 2025.002-RTC versão 1.06a e NT 2026.002-RTC versão 1.00; NF3e, NFCom, NFGas modelo 76 e NFAg modelo 75, cada um NT 2026.002-RTC versão 1.00.
- **Ratificadas (art. 3º) — NFS-e:** Nota Técnica SE/CGNFS-e nº 009 versão 1.0 e Nota Técnica SE/CGNFS-e nº 008 versão 1.02.
- Onde baixar, segundo o ato: https://dfe-portal.svrs.rs.gov.br , https://www.cte.fazenda.gov.br e https://www.nfe.fazenda.gov.br ; para NFS-e, https://www.gov.br/nfse/pt-br/biblioteca/documentacao-tecnica .

> Versões acima são as confirmadas nas fontes da seção 9. Conteúdo interno de cada NT/manual (campos, fórmulas, regras de validação) só se afirma com a leitura do documento técnico correspondente; esta análise não inventa esse detalhe.

## 3. Quem deve agir

ERP/emissor de NF-e, NFC-e, CT-e, BP-e, NF3e, NFCom, NFGas, NFAg e NFS-e: conferir se trabalha com as versões aprovadas/ratificadas. Contribuinte: não preenche NT; cobra do fornecedor do sistema a versão implantada e testa rejeições em homologação.

## 4. Vigência e prazos

Art. 4º: entra em vigor e produz efeitos na data da publicação no DOU e no sítio do CGIBS. As datas de homologação/produção de cada regra estão nas próprias Notas Técnicas, não neste ato — não confundir vigência do ato com ativação de cada validação.

Regra de leitura: **vigência do ato ≠ implantação de cada regra**. Homologação, produção e ativação de validações costumam estar na própria Nota Técnica ou em cronograma normativo. Sempre confira as três datas separadamente: data do ato, publicação e implantação técnica.

## 5. O que NÃO muda

- Não cria tributo nem alíquota por si só.
- Não fixa, por si, o cronograma de obrigatoriedade dos documentos (esse é papel do Ato Conjunto normativo, em especial o nº 4/2026 e alterações). Não cria tributo, alíquota nem dispensa.
- Não substitui a leitura da documentação técnica aprovada nem do Ato Conjunto normativo que fixa cronograma/obrigação, quando houver.

## 6. Relação com os Atos Conjuntos (normativos) e com a série técnica

Relaciona-se diretamente ao Ato Conjunto RFB/CGIBS nº 4/2026 (cronograma dos documentos fiscais): o Ato Conjunto diz **quando**; este Ato Técnico diz **com qual leiaute/versão**. Não confundir com Ato Conjunto nº 1/2026, de outra série e outro tema.

## 7. Checklist

- [ ] Confirmar no ERP/hub quais versões da NT 2025.002 e 2026.002 estavam implantadas à época e qual versão está hoje (a série evoluiu nos Atos Técnicos nº 2, 8, 10, 13, 14 e 16).
- [ ] Guardar a distinção aprova × ratifica ao ler atos seguintes.
- [ ] Confirmar a versão hoje implantada no sistema (a série técnica evolui rápido; a versão deste ato pode já ter sido sucedida).
- [ ] Separar, ao arquivar, Ato Técnico Conjunto nº 1 de Ato Conjunto normativo nº 1, se existir.

## 8. Efeito no caso Simples Nacional / marketplace / oficina NFS-e

Marketplace (NF-e/NFC-e): relevância preparatória direta, pois aprova a NT 2025.002 v1.51, base das adequações IBS/CBS da nota de mercadoria. Oficina (NFS-e): ratifica NT 009 v1.0 e NT 008 v1.02, antecessoras das versões dos Atos Técnicos nº 7, 13 e 15; quem emite pelo Emissor Nacional web não adapta sistema por este ato. Simples puro: o ato não menciona Simples/DAS; efeito é via leiaute do documento, não via DAS.

> Caso de referência: comércio optante do Simples Nacional que vende por marketplace e presta serviços de oficina com NFS-e pelo Emissor Nacional web, sem presumir opção pelo regime regular de IBS/CBS. Quando o ato não menciona Simples/DAS, esta seção diz isso expressamente em vez de presumir dispensa ou incidência.

## 9. Fontes oficiais

- Lista oficial de Atos Técnicos Conjuntos do CGIBS: https://www.cgibs.gov.br/atos-tecnicos-conjuntos
- Lista oficial de Atos Técnicos Conjuntos da Receita Federal: https://www.gov.br/receitafederal/pt-br/acesso-a-informacao/acoes-e-programas/reforma-tributaria-do-consumo/legislacao/atos-tecnicos-conjuntos
- https://www.in.gov.br/web/dou/-/ato-tecnico-conjunto-rfb/cgibs-n-1-de-31-de-julho-de-2026-722990495

## Lacunas e pontos não confirmados

Ementa ausente na lista do CGIBS, mas confirmada no DOU e na lista da RFB. Data de disponibilização no site do CGIBS não informada na lista consultada.
