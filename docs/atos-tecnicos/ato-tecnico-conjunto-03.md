# Ato Técnico Conjunto RFB/SUFIS/CGIBS/DIRETORIA-EXECUTIVA nº 3, de 2 de setembro de 2026 — Documentação técnica da DeRE

> Análise didática para estudo e leitura posterior, elaborada em 23/12/2026 a partir da lista oficial do CGIBS, da lista da RFB e dos textos/reproduções oficiais localizados. Resumo com palavras próprias, sem reproduzir o ato na íntegra. **Atenção à série:** é Ato **Técnico** Conjunto, não Ato Conjunto normativo — as duas séries têm numeração própria e o mesmo número pode tratar de temas totalmente diferentes.

## Ficha

| Item | Informação |
|---|---|
| Ato | Ato Técnico Conjunto RFB/SUFIS/CGIBS/DIRETORIA-EXECUTIVA nº 3, de 2 de setembro de 2026 |
| Série | Atos Técnicos Conjuntos RFB/CGIBS (variantes SUFIS, SUANA e SUARA conforme o tema) |
| Data do ato | 2 de setembro de 2026 |
| Publicação/disponibilização | 11/12/2026 na lista do CGIBS consultada (data de disponibilização registrada na lista; DOU de 04/09/2026 conforme reprodução do texto) |
| Tema em uma frase | Ver ementa e seção 1 |

## Ementa

> Dispõe sobre a aprovação conjunta da Secretaria Especial da Receita Federal do Brasil (RFB) e do Comitê Gestor do Imposto sobre Bens e Serviços (CGIBS) da documentação técnica da Declaração de Regimes Específicos - DeRE.

## 1. Em linguagem simples

Primeiro ato da DeRE, a declaração dos **regimes específicos** (ex.: serviços financeiros, planos de saúde, concursos de prognósticos, conforme regulamentação própria). Em linguagem simples: quem apura IBS/CBS por regime específico não usa só nota fiscal; presta uma declaração estruturada por eventos. Este ato aprova o pacote técnico versão 1.2.0 e ratifica nota orientativa anterior.

**Diferença que importa em toda a série:** o **Ato Conjunto normativo** (RFB/CGIBS, assinado pelas cúpulas) cria disciplina, cronograma, prazo e obrigação. O **Ato Técnico Conjunto** aprova ou ratifica **documentação técnica** — Nota Técnica, leiaute, manual, tabela, XSD, OpenAPI — ou, excepcionalmente como no nº 9, organiza o trabalho interno dos fiscos. Ler um ato técnico como se fosse cronograma de obrigatoriedade é o erro mais comum; ler um ato normativo como se trouxesse o leiaute é o erro inverso.

## 2. Documentação técnica aprovada/ratificada

- Leiautes da DeRE – Especificação Técnica dos Eventos versão 1.2.0; Anexo I Tabelas versão 1.2.0; Anexo II Regras de Validação versão 1.2.0; Arquivos XSD (sem número de versão expresso no inciso IV do texto reproduzido); Manual do Desenvolvedor versão 1.0.2.
- Ratifica (art. 2º) a Nota Orientativa DeRE nº 2026.001, de 18/08/2026, cujos ajustes já estão consolidados na documentação aprovada.
- Especificações aplicáveis a IBS, CBS e Imposto Seletivo, segundo o art. 1º reproduzido. Onde baixar: https://www.gov.br/sped e https://www.cgibs.gov.br .
- Observação didática: o Manual de Orientação do Usuário (MOD) atualizado não integrava este pacote, segundo comunicado oficial reproduzido por fontes secundárias; ele entra no Ato Técnico nº 6.

> Versões acima são as confirmadas nas fontes da seção 9. Conteúdo interno de cada NT/manual (campos, fórmulas, regras de validação) só se afirma com a leitura do documento técnico correspondente; esta análise não inventa esse detalhe.

## 3. Quem deve agir

Contribuintes enquadrados em regimes específicos sujeitos à DeRE e seus ERPs/desenvolvedores. Quem não está em regime específico não entrega DeRE por este ato.

## 4. Vigência e prazos

Art. 3º: vigência na publicação no DOU e no site do CGIBS. Prazos de entrega da DeRE estão no cronograma normativo (Ato Conjunto nº 4/2026 e alterações, p. ex. nº 7/2026), não neste ato técnico.

Regra de leitura: **vigência do ato ≠ implantação de cada regra**. Homologação, produção e ativação de validações costumam estar na própria Nota Técnica ou em cronograma normativo. Sempre confira as três datas separadamente: data do ato, publicação e implantação técnica.

## 5. O que NÃO muda

- Não cria tributo nem alíquota por si só.
- Não enquadra ninguém em regime específico nem cria a obrigação de entregar DeRE; só aprova leiaute, tabelas, validações, XSD e manual do desenvolvedor.
- Não substitui a leitura da documentação técnica aprovada nem do Ato Conjunto normativo que fixa cronograma/obrigação, quando houver.

## 6. Relação com os Atos Conjuntos (normativos) e com a série técnica

Série DeRE: nº 3 (v1.2.0) → nº 6 (v1.3) → nº 13 (v1.4.0, junto com DF-e/NFS-e). Cronograma de obrigatoriedade: Atos Conjuntos nº 4 e 7/2026.

## 7. Checklist

- [ ] A empresa está em algum regime específico sujeito à DeRE? Se não, apenas arquivar.
- [ ] Se sim, ERP já lê eventos/tabelas/validações v1.2.0 ou versão posterior vigente?
- [ ] Confirmar a versão hoje implantada no sistema (a série técnica evolui rápido; a versão deste ato pode já ter sido sucedida).
- [ ] Separar, ao arquivar, Ato Técnico Conjunto nº 3 de Ato Conjunto normativo nº 3, se existir.

## 8. Efeito no caso Simples Nacional / marketplace / oficina NFS-e

Simples/marketplace/oficina: sem efeito direto fundamentado; comércio de mercadorias e serviço de oficina do caso não são, por si, regimes específicos da DeRE. Não menciona Simples/DAS.

> Caso de referência: comércio optante do Simples Nacional que vende por marketplace e presta serviços de oficina com NFS-e pelo Emissor Nacional web, sem presumir opção pelo regime regular de IBS/CBS. Quando o ato não menciona Simples/DAS, esta seção diz isso expressamente em vez de presumir dispensa ou incidência.

## 9. Fontes oficiais

- Lista oficial de Atos Técnicos Conjuntos do CGIBS: https://www.cgibs.gov.br/atos-tecnicos-conjuntos
- Lista oficial de Atos Técnicos Conjuntos da Receita Federal: https://www.gov.br/receitafederal/pt-br/acesso-a-informacao/acoes-e-programas/reforma-tributaria-do-consumo/legislacao/atos-tecnicos-conjuntos

## Lacunas e pontos não confirmados

Data de disponibilização no CGIBS (11/12/2026) diverge do DOU (04/09/2026) nas fontes consultadas; registrar ambas sem presumir erro. Versão dos XSD não expressa no inciso reproduzido.
