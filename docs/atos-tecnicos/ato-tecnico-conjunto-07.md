# Ato Técnico Conjunto RFB/SUFIS/CGIBS/DIRETORIA-EXECUTIVA nº 7, de 28 de setembro de 2026 — NFS-e e NFS-e Via

> Análise didática para estudo e leitura posterior, elaborada em 23/12/2026 a partir da lista oficial do CGIBS, da lista da RFB e dos textos/reproduções oficiais localizados. Resumo com palavras próprias, sem reproduzir o ato na íntegra. **Atenção à série:** é Ato **Técnico** Conjunto, não Ato Conjunto normativo — as duas séries têm numeração própria e o mesmo número pode tratar de temas totalmente diferentes.

## Ficha

| Item | Informação |
|---|---|
| Ato | Ato Técnico Conjunto RFB/SUFIS/CGIBS/DIRETORIA-EXECUTIVA nº 7, de 28 de setembro de 2026 |
| Série | Atos Técnicos Conjuntos RFB/CGIBS (variantes SUFIS, SUANA e SUARA conforme o tema) |
| Data do ato | 28 de setembro de 2026 |
| Publicação/disponibilização | 01/10/2026 (lista do CGIBS; DOU de 01/10/2026 conforme reprodução) |
| Tema em uma frase | Ver ementa e seção 1 |

## Ementa

> Dispõe sobre a aprovação conjunta da Secretaria Especial da Receita Federal do Brasil - RFB e do Comitê Gestor do Imposto sobre Bens e Serviços - CGIBS da documentação técnica dos documentos fiscais que especifica.

## 1. Em linguagem simples

Ato da **NFS-e**: aprova a evolução da NT 009 (leiautes e regras de negócio IBS/CBS da NFS-e nacional) e a documentação da NFS-e Via (exploração de via, ex. pedágio). Para quem presta serviço, é um dos atos técnicos mais próximos da rotina — mas quem emite pelo Emissor Nacional web usa a tela do governo, não implanta leiaute.

**Diferença que importa em toda a série:** o **Ato Conjunto normativo** (RFB/CGIBS, assinado pelas cúpulas) cria disciplina, cronograma, prazo e obrigação. O **Ato Técnico Conjunto** aprova ou ratifica **documentação técnica** — Nota Técnica, leiaute, manual, tabela, XSD, OpenAPI — ou, excepcionalmente como no nº 9, organiza o trabalho interno dos fiscos. Ler um ato técnico como se fosse cronograma de obrigatoriedade é o erro mais comum; ler um ato normativo como se trouxesse o leiaute é o erro inverso.

## 2. Documentação técnica aprovada/ratificada

- NFS-e: Nota Técnica SE/CGNFS-e nº 009 versão 1.01, composta por Anexo VI Leiautes e Regras de Negócio da NFS-e (RTC IBS/CBS) versão 1.04 e Anexo VII Tabela de Indicadores da Operação (cIndOp) versão 1.02.
- NFS-e Via: Nota Técnica SE/CGNFS-e nº 010 versão 1.00 e Manual para Emissão da NFS-e Via versão 1.02.
- Onde baixar: https://www.gov.br/nfse e https://www.cgibs.gov.br .

> Versões acima são as confirmadas nas fontes da seção 9. Conteúdo interno de cada NT/manual (campos, fórmulas, regras de validação) só se afirma com a leitura do documento técnico correspondente; esta análise não inventa esse detalhe.

## 3. Quem deve agir

Desenvolvedores de emissor de NFS-e, municípios/sistemas integrados e prestadores que emitem por API/sistema próprio. Emissor Nacional web: adaptação é da plataforma nacional.

## 4. Vigência e prazos

Art. 2º: vigência na publicação no DOU e no site do CGIBS (01/10/2026). Obrigatoriedade de campos IBS/CBS na NFS-e segue cronograma normativo e releases da NT 009, não apenas este ato.

Regra de leitura: **vigência do ato ≠ implantação de cada regra**. Homologação, produção e ativação de validações costumam estar na própria Nota Técnica ou em cronograma normativo. Sempre confira as três datas separadamente: data do ato, publicação e implantação técnica.

## 5. O que NÃO muda

- Não cria tributo nem alíquota por si só.
- Não muda alíquota, não define sozinho a data de exigência para cada prestador, não trata de NF-e de mercadorias.
- Não substitui a leitura da documentação técnica aprovada nem do Ato Conjunto normativo que fixa cronograma/obrigação, quando houver.

## 6. Relação com os Atos Conjuntos (normativos) e com a série técnica

NFS-e: nº 1 ratifica NT 009 v1.0/NT 008 v1.02 → nº 7 aprova NT 009 v1.01 → nº 13 aprova NT 009 v1.02/Anexo VI v1.04.02 → nº 15 aprova NT 008 v1.03 (DANFSe). Cronograma: Ato Conjunto nº 4/2026 e alterações.

## 7. Checklist

- [ ] Oficina no Emissor Nacional web: nenhuma adaptação de sistema; conferir DANFSe quando releases entrarem.
- [ ] Se um dia emitir por sistema próprio, exigir NT 009 na versão vigente.
- [ ] Confirmar a versão hoje implantada no sistema (a série técnica evolui rápido; a versão deste ato pode já ter sido sucedida).
- [ ] Separar, ao arquivar, Ato Técnico Conjunto nº 7 de Ato Conjunto normativo nº 7, se existir.

## 8. Efeito no caso Simples Nacional / marketplace / oficina NFS-e

Oficina NFS-e: relevância direta de leiaute, mas sem ação de sistema no Emissor Nacional web. Marketplace: não trata de NF-e. Simples: campos do Simples na NFS-e evoluem depois (NT 009 releases e DANFSe no nº 15); este ato, no texto reproduzido, não detalha DAS.

> Caso de referência: comércio optante do Simples Nacional que vende por marketplace e presta serviços de oficina com NFS-e pelo Emissor Nacional web, sem presumir opção pelo regime regular de IBS/CBS. Quando o ato não menciona Simples/DAS, esta seção diz isso expressamente em vez de presumir dispensa ou incidência.

## 9. Fontes oficiais

- Lista oficial de Atos Técnicos Conjuntos do CGIBS: https://www.cgibs.gov.br/atos-tecnicos-conjuntos
- Lista oficial de Atos Técnicos Conjuntos da Receita Federal: https://www.gov.br/receitafederal/pt-br/acesso-a-informacao/acoes-e-programas/reforma-tributaria-do-consumo/legislacao/atos-tecnicos-conjuntos
- https://www.gov.br/nfse

## Lacunas e pontos não confirmados

Conteúdo interno dos anexos não resumido além dos títulos/versões confirmados.
