# Ato Técnico Conjunto RFB/SUARA/CGIBS/DIRETORIA-EXECUTIVA nº 5, de 22 de setembro de 2026 — Split Payment: manuais de integração

> Análise didática para estudo e leitura posterior, elaborada em 23/12/2026 a partir da lista oficial do CGIBS, da lista da RFB e dos textos/reproduções oficiais localizados. Resumo com palavras próprias, sem reproduzir o ato na íntegra. **Atenção à série:** é Ato **Técnico** Conjunto, não Ato Conjunto normativo — as duas séries têm numeração própria e o mesmo número pode tratar de temas totalmente diferentes.

## Ficha

| Item | Informação |
|---|---|
| Ato | Ato Técnico Conjunto RFB/SUARA/CGIBS/DIRETORIA-EXECUTIVA nº 5, de 22 de setembro de 2026 |
| Série | Atos Técnicos Conjuntos RFB/CGIBS (variantes SUFIS, SUANA e SUARA conforme o tema) |
| Data do ato | 22 de setembro de 2026 |
| Publicação/disponibilização | 24/09/2026 na lista do CGIBS; DOU edição extra de 23/09/2026 conforme reprodução |
| Tema em uma frase | Ver ementa e seção 1 |

## Ementa

> Dispõe sobre a aprovação conjunta da Secretaria Especial da Receita Federal do Brasil (RFB) e do Comitê Gestor do Imposto sobre Bens e Serviços (CGIBS) da documentação técnica que especifica referente a procedimentos e padrões operacionais aplicáveis à Plataforma Pública do Split Payment.

## 1. Em linguagem simples

Consolida o conjunto de manuais da Plataforma Pública do Split Payment e cria uma regra de governança de versões muito didática: correção de erro material/redação pode sair em versão sequencial, mas **mudar regra exige novo ato**. É a trava que impede 'mudança de obrigação disfarçada de errata'.

**Diferença que importa em toda a série:** o **Ato Conjunto normativo** (RFB/CGIBS, assinado pelas cúpulas) cria disciplina, cronograma, prazo e obrigação. O **Ato Técnico Conjunto** aprova ou ratifica **documentação técnica** — Nota Técnica, leiaute, manual, tabela, XSD, OpenAPI — ou, excepcionalmente como no nº 9, organiza o trabalho interno dos fiscos. Ler um ato técnico como se fosse cronograma de obrigatoriedade é o erro mais comum; ler um ato normativo como se trouxesse o leiaute é o erro inverso.

## 2. Documentação técnica aprovada/ratificada

- Manual de Operações versão 1.0.1; Manual de Integração versão 1.1.1; Documento OpenAPI versão 1.1.1; Manual de Tempos versão 1.0.1; Manual de Redes versão 1.0.1 (sucede a 1.0.0 do nº 4); Manual de Segurança versão 1.0.0.
- Ratifica (art. 3º) Manual de Operações versão 1.0.0 e Manual de Tempos versão 1.0.0, antes disponibilizados como minuta.
- Art. 2º: versões sequenciais só para correção de erros materiais e ajustes redacionais/de formatação; convenção X.Y.Z, com Z vedado para criar/alterar/suprimir requisitos, obrigações, procedimentos, regras ou funcionalidades. A regra alcança também o Manual de Habilitação v1.0.0 do Ato Técnico nº 4 (art. 2º, § 3º).
- Onde baixar: https://consumo.tributos.gov.br/ e https://www.cgibs.gov.br .

> Versões acima são as confirmadas nas fontes da seção 9. Conteúdo interno de cada NT/manual (campos, fórmulas, regras de validação) só se afirma com a leitura do documento técnico correspondente; esta análise não inventa esse detalhe.

## 3. Quem deve agir

Instituições de pagamento, plataforma, ERP/hub/marketplace em preparação técnica. Contribuinte final: nenhum dever direto neste ato.

## 4. Vigência e prazos

Art. 4º: vigência na publicação no DOU e no site do CGIBS (setembro/2026). Sem cronograma de obrigatoriedade do split.

Regra de leitura: **vigência do ato ≠ implantação de cada regra**. Homologação, produção e ativação de validações costumam estar na própria Nota Técnica ou em cronograma normativo. Sempre confira as três datas separadamente: data do ato, publicação e implantação técnica.

## 5. O que NÃO muda

- Não cria tributo nem alíquota por si só.
- Não inicia o split, não define fases/arranjos, não obriga lojista a segregar valores.
- Não substitui a leitura da documentação técnica aprovada nem do Ato Conjunto normativo que fixa cronograma/obrigação, quando houver.

## 6. Relação com os Atos Conjuntos (normativos) e com a série técnica

Completa o nº 4 e é sucedido, nas versões, pelo nº 17. Relação com documento fiscal: NT 2026.006 (vinculação nota–pagamento) nos Atos Técnicos nº 2, 10 e 13.

## 7. Checklist

- [ ] ERP/hub/marketplace já conhecem Integração/OpenAPI 1.1.1 (hoje superadas pelo nº 17)?
- [ ] Registrar a regra X.Y.Z para ler futuras 'versões de correção'.
- [ ] Confirmar a versão hoje implantada no sistema (a série técnica evolui rápido; a versão deste ato pode já ter sido sucedida).
- [ ] Separar, ao arquivar, Ato Técnico Conjunto nº 5 de Ato Conjunto normativo nº 5, se existir.

## 8. Efeito no caso Simples Nacional / marketplace / oficina NFS-e

Marketplace: preparatório. Oficina: sem efeito direto. Simples: não menciona Simples/DAS.

> Caso de referência: comércio optante do Simples Nacional que vende por marketplace e presta serviços de oficina com NFS-e pelo Emissor Nacional web, sem presumir opção pelo regime regular de IBS/CBS. Quando o ato não menciona Simples/DAS, esta seção diz isso expressamente em vez de presumir dispensa ou incidência.

## 9. Fontes oficiais

- Lista oficial de Atos Técnicos Conjuntos do CGIBS: https://www.cgibs.gov.br/atos-tecnicos-conjuntos
- Lista oficial de Atos Técnicos Conjuntos da Receita Federal: https://www.gov.br/receitafederal/pt-br/acesso-a-informacao/acoes-e-programas/reforma-tributaria-do-consumo/legislacao/atos-tecnicos-conjuntos
- https://www.cgibs.gov.br/split-payment
- https://consumo.tributos.gov.br/

## Lacunas e pontos não confirmados

Datas DOU 23/09 e CGIBS 24/09 registradas como constam das fontes.
