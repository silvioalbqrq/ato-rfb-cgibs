# Ato Técnico Conjunto RFB/SUFIS/CGIBS/DIRETORIA-EXECUTIVA nº 13, de 30 de novembro de 2026 — DF-e, NFS-e e DeRE em produção

> Análise didática para estudo e leitura posterior, elaborada em 23/12/2026 a partir da lista oficial do CGIBS, da lista da RFB e dos textos/reproduções oficiais localizados. Resumo com palavras próprias, sem reproduzir o ato na íntegra. **Atenção à série:** é Ato **Técnico** Conjunto, não Ato Conjunto normativo — as duas séries têm numeração própria e o mesmo número pode tratar de temas totalmente diferentes.

## Ficha

| Item | Informação |
|---|---|
| Ato | Ato Técnico Conjunto RFB/SUFIS/CGIBS/DIRETORIA-EXECUTIVA nº 13, de 30 de novembro de 2026 |
| Série | Atos Técnicos Conjuntos RFB/CGIBS (variantes SUFIS, SUANA e SUARA conforme o tema) |
| Data do ato | 30 de novembro de 2026 |
| Publicação/disponibilização | DOU de 02/12/2026 conforme fontes convergentes; lista do CGIBS sem ementa/data na consulta de 23/12/2026 |
| Tema em uma frase | Ver ementa e seção 1 |

## Ementa

> Dispõe sobre a aprovação, pela Secretaria Especial da Receita Federal do Brasil e pelo Comitê Gestor do Imposto sobre Bens e Serviços, da documentação técnica dos documentos fiscais eletrônicos que especifica.

## 1. Em linguagem simples

O ato mais abrangente de dezembro: junta DF-e de mercadorias/transporte/utilidades, NFS-e e DeRE num só pacote e, excepcionalmente para ato técnico, **posterga implantação em produção** das NTs dos incisos I a VII para 14/12/2026. Didaticamente, é a data que explica por que validações novas entraram em produção em 14/12/2026 sem obrigatoriedade geral de preencher tudo naquele dia.

**Diferença que importa em toda a série:** o **Ato Conjunto normativo** (RFB/CGIBS, assinado pelas cúpulas) cria disciplina, cronograma, prazo e obrigação. O **Ato Técnico Conjunto** aprova ou ratifica **documentação técnica** — Nota Técnica, leiaute, manual, tabela, XSD, OpenAPI — ou, excepcionalmente como no nº 9, organiza o trabalho interno dos fiscos. Ler um ato técnico como se fosse cronograma de obrigatoriedade é o erro mais comum; ler um ato normativo como se trouxesse o leiaute é o erro inverso.

## 2. Documentação técnica aprovada/ratificada

- NF-e 55/NFC-e 65: NT 2026.005 Simples Nacional versão 1.01; NT 2026.006 Vinculação com Transação de Pagamento versão 1.02; NT 2026.008 Valor Líquido versão 1.02.
- CT-e 57/CT-e OS 67: NT 2026.004 Valor Líquido versão 1.02 e NT 2026.005 Simples Nacional versão 1.01. BP-e 63 e NFCom 62: NT 2026.004 versão 1.02 e NT 2026.005 versão 1.01, conforme texto oficial reproduzido e fontes convergentes.
- NF3e 66, NFAg 75 e NFGas 76: NT 2026.004 Valor Líquido versão 1.02 para cada modelo.
- NFS-e: NT SE/CGNFS-e nº 009 versão 1.02, com Anexo VI Leiautes e Regras de Negócio (RTC IBS/CBS) versão 1.04.02.
- DeRE: MOD, Leiautes Eventos, Anexo I Tabelas, Anexo II Regras de Validação e Arquivos XSD, todos versão 1.4.0. Documentação DeRE também em formato eletrônico interativo no site do CGIBS, com recursos de apoio de caráter orientativo (arts. 2º e 3º reproduzidos).

> Versões acima são as confirmadas nas fontes da seção 9. Conteúdo interno de cada NT/manual (campos, fórmulas, regras de validação) só se afirma com a leitura do documento técnico correspondente; esta análise não inventa esse detalhe.

## 3. Quem deve agir

ERP/hub/emissores de NF-e/NFC-e e demais DF-e; desenvolvedores NFS-e; contribuintes DeRE. Contador/empresa do Simples: conferir campos do Simples e valor líquido com ERP/hub.

## 4. Vigência e prazos

Art. 1º, parágrafo único: NTs dos incisos I a VII postergam para 14/12/2026 a implantação em produção, ressalvadas datas diversas nas próprias NTs. NFS-e (inciso VIII) e DeRE (inciso IX) não estão nessa postergação. Art. 4º reproduzido: vigência na publicação no DOU e no site do CGIBS (02/12/2026).

Regra de leitura: **vigência do ato ≠ implantação de cada regra**. Homologação, produção e ativação de validações costumam estar na própria Nota Técnica ou em cronograma normativo. Sempre confira as três datas separadamente: data do ato, publicação e implantação técnica.

## 5. O que NÃO muda

- Não cria tributo nem alíquota por si só.
- Não torna obrigatório preencher todos os campos novos em 14/12/2026 por si só; se o sistema já informar grupos novos com totais que não fecham, validações podem rejeitar — detalhe está nas NTs. Não fixa alíquota/DAS.
- Não substitui a leitura da documentação técnica aprovada nem do Ato Conjunto normativo que fixa cronograma/obrigação, quando houver.

## 6. Relação com os Atos Conjuntos (normativos) e com a série técnica

Evolui nº 10 (DF-e), nº 7 (NFS-e NT 009) e nº 6 (DeRE). Não confundir com Ato Conjunto nº 13/2026 (IPCA, série normativa) nem com Ato Técnico nº 13 de outra denominação. Cronograma geral: Ato Conjunto nº 4/2026 alterado pelos nº 7 e 27/2026.

## 7. Checklist

- [ ] ERP/hub confirmou produção 14/12/2026 das NTs 2026.005/006/008 e totais fechando?
- [ ] Se rejeitar, guardar código da rejeição e voltar ao padrão anterior conforme orientação do ERP/contador.
- [ ] NFS-e/DeRE: não aplicar a data 14/12 automaticamente.
- [ ] Confirmar a versão hoje implantada no sistema (a série técnica evolui rápido; a versão deste ato pode já ter sido sucedida).
- [ ] Separar, ao arquivar, Ato Técnico Conjunto nº 13 de Ato Conjunto normativo nº 13, se existir.

## 8. Efeito no caso Simples Nacional / marketplace / oficina NFS-e

Simples/marketplace: relevância direta (NT do Simples v1.01, vinculação, valor líquido, produção 14/12). Oficina NFS-e: NT 009 v1.02/Anexo VI v1.04.02 relevantes ao leiaute; Emissor Nacional web sem adaptação própria. DeRE: sem efeito para o caso, salvo regime específico.

> Caso de referência: comércio optante do Simples Nacional que vende por marketplace e presta serviços de oficina com NFS-e pelo Emissor Nacional web, sem presumir opção pelo regime regular de IBS/CBS. Quando o ato não menciona Simples/DAS, esta seção diz isso expressamente em vez de presumir dispensa ou incidência.

## 9. Fontes oficiais

- Lista oficial de Atos Técnicos Conjuntos do CGIBS: https://www.cgibs.gov.br/atos-tecnicos-conjuntos
- Lista oficial de Atos Técnicos Conjuntos da Receita Federal: https://www.gov.br/receitafederal/pt-br/acesso-a-informacao/acoes-e-programas/reforma-tributaria-do-consumo/legislacao/atos-tecnicos-conjuntos
- https://www.cgibs.gov.br/upload/arquivos/202612/01174325-ato-tecnico-conjunto-13-2026-dfes-nfse-dere.pdf

## Lacunas e pontos não confirmados

Ementa ausente na lista do CGIBS, confirmada no PDF oficial do CGIBS. Incisos II–IV truncados em algumas reproduções; complementados por fontes convergentes e marcados como tal.
