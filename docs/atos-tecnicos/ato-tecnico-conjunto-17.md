# Ato Técnico Conjunto RFB/SUARA/CGIBS/DIRETORIA-EXECUTIVA nº 17, de 17 de dezembro de 2026 — Split Payment: nova documentação

> Análise didática para estudo e leitura posterior, elaborada em 23/12/2026 a partir da lista oficial do CGIBS, da lista da RFB e dos textos/reproduções oficiais localizados. Resumo com palavras próprias, sem reproduzir o ato na íntegra. **Atenção à série:** é Ato **Técnico** Conjunto, não Ato Conjunto normativo — as duas séries têm numeração própria e o mesmo número pode tratar de temas totalmente diferentes.

## Ficha

| Item | Informação |
|---|---|
| Ato | Ato Técnico Conjunto RFB/SUARA/CGIBS/DIRETORIA-EXECUTIVA nº 17, de 17 de dezembro de 2026 |
| Série | Atos Técnicos Conjuntos RFB/CGIBS (variantes SUFIS, SUANA e SUARA conforme o tema) |
| Data do ato | 17 de dezembro de 2026 |
| Publicação/disponibilização | 21/12/2026 (lista do CGIBS; DOU de 21/12/2026 confirmado em fontes secundárias convergentes na análise local prévia) |
| Tema em uma frase | Ver ementa e seção 1 |

## Ementa

> Dispõe sobre a aprovação, pela Secretaria Especial da Receita Federal do Brasil – RFB e pelo Comitê Gestor do Imposto sobre Bens e Serviços – CGIBS, da documentação técnica que especifica, referente a procedimentos e padrões operacionais aplicáveis à Plataforma Pública do Split Payment.

## 1. Em linguagem simples

Atualiza os manuais da Plataforma Pública do Split Payment e acrescenta o Guia Introdutório. Reafirma a trava de versões: correção (Z) não muda regra. Continua sem dizer quando o split será obrigatório — essa é a leitura mais importante para não antecipar obrigação.

**Diferença que importa em toda a série:** o **Ato Conjunto normativo** (RFB/CGIBS, assinado pelas cúpulas) cria disciplina, cronograma, prazo e obrigação. O **Ato Técnico Conjunto** aprova ou ratifica **documentação técnica** — Nota Técnica, leiaute, manual, tabela, XSD, OpenAPI — ou, excepcionalmente como no nº 9, organiza o trabalho interno dos fiscos. Ler um ato técnico como se fosse cronograma de obrigatoriedade é o erro mais comum; ler um ato normativo como se trouxesse o leiaute é o erro inverso.

## 2. Documentação técnica aprovada/ratificada

- Guia Introdutório versão 1.0.0; Manual de Integração versão 1.2.0; Documento OpenAPI versão 1.2.0; Manual de Operações versão 1.1.0; Manual de Segurança versão 1.1.0; Manual de Tempos versão 1.1.0.
- Art. 2º: versões sequenciais só para erro material/redação/formatação; convenção X.Y.Z com Z vedado para criar/alterar/suprimir requisitos, obrigações, procedimentos, regras ou funcionalidades.
- Manuais de Redes e Habilitação de Participantes não constam do art. 1º; seguiam, na análise local de 22/12/2026, nas versões anteriores aprovadas nos nº 4 e 5.
- Onde baixar: https://consumo.tributos.gov.br e https://www.cgibs.gov.br (página Split Payment).

> Versões acima são as confirmadas nas fontes da seção 9. Conteúdo interno de cada NT/manual (campos, fórmulas, regras de validação) só se afirma com a leitura do documento técnico correspondente; esta análise não inventa esse detalhe.

## 3. Quem deve agir

Instituições de pagamento, plataforma, ERP/hub/marketplace em preparação. Lojista/oficina: nenhum dever direto neste ato.

## 4. Vigência e prazos

Art. 3º: vigência na publicação no DOU e no site do CGIBS (21/12/2026 pelas datas registradas). Sem cronograma de obrigatoriedade do split.

Regra de leitura: **vigência do ato ≠ implantação de cada regra**. Homologação, produção e ativação de validações costumam estar na própria Nota Técnica ou em cronograma normativo. Sempre confira as três datas separadamente: data do ato, publicação e implantação técnica.

## 5. O que NÃO muda

- Não cria tributo nem alíquota por si só.
- Não fixa início/fases/arranjos do split, não menciona Simples/DAS, marketplace, NF-e/NFC-e ou NFS-e, não altera calendário de documentos nem alíquotas.
- Não substitui a leitura da documentação técnica aprovada nem do Ato Conjunto normativo que fixa cronograma/obrigação, quando houver.

## 6. Relação com os Atos Conjuntos (normativos) e com a série técnica

Split: nº 4 → nº 5 → nº 17. Vinculação nota–pagamento: NT 2026.006 nos nº 2, 10 e 13. Implantação gradual depende de Ato Conjunto normativo próprio. Não confundir com Ato Conjunto nº 17/2026 (drawback).

## 7. Checklist

- [ ] Complementar pergunta ao ERP/hub: já trabalham com Integração/OpenAPI v1.2.0 e manuais v1.1.0? Quem integra no fluxo marketplace?
- [ ] Não planejar adaptação de caixa sem cronograma oficial do split.
- [ ] Confirmar a versão hoje implantada no sistema (a série técnica evolui rápido; a versão deste ato pode já ter sido sucedida).
- [ ] Separar, ao arquivar, Ato Técnico Conjunto nº 17 de Ato Conjunto normativo nº 17, se existir.

## 8. Efeito no caso Simples Nacional / marketplace / oficina NFS-e

Marketplace: relevância preparatória (recebimento/conciliação futura). Simples puro: lacuna — ato não diz como split trataria IBS/CBS dentro do DAS. Híbrido: preparação interessa mais, sem prazo neste ato. Oficina NFS-e: sem mudança de emissão.

> Caso de referência: comércio optante do Simples Nacional que vende por marketplace e presta serviços de oficina com NFS-e pelo Emissor Nacional web, sem presumir opção pelo regime regular de IBS/CBS. Quando o ato não menciona Simples/DAS, esta seção diz isso expressamente em vez de presumir dispensa ou incidência.

## 9. Fontes oficiais

- Lista oficial de Atos Técnicos Conjuntos do CGIBS: https://www.cgibs.gov.br/atos-tecnicos-conjuntos
- Lista oficial de Atos Técnicos Conjuntos da Receita Federal: https://www.gov.br/receitafederal/pt-br/acesso-a-informacao/acoes-e-programas/reforma-tributaria-do-consumo/legislacao/atos-tecnicos-conjuntos
- https://www.cgibs.gov.br/upload/arquivos/202612/21073949-ato-tecnico-conjunto-atc-17-assinado-assinado-assinado-assinado.pdf
- https://www.cgibs.gov.br/split-payment
- https://consumo.tributos.gov.br/

## Lacunas e pontos não confirmados

DOU 21/12/2026 por fontes secundárias convergentes na análise local; PDF oficial sem cabeçalho do DOU. Conteúdo interno dos manuais não resumido.
