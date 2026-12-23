# Ato Conjunto RFB/CGIBS nº 2, de 27 de maio de 2026 — Manual e Swagger do Split Payment

## Ficha

- **Número e data:** Ato Conjunto RFB/CGIBS nº 2, de 27/05/2026.
- **Publicação/disponibilização:** publicado e disponibilizado no site do CGIBS em **03/06/2026** (página de Atos Conjuntos do CGIBS, com PDF do ato assinado). O sistema de normas da Receita também lista o ato com data de 03/06/2026; transcrição desse sistema indica DOU de 03/06/2026, seção 1, página 75 (ver observação de fonte ao final).
- **Ementa oficial:** "Dispõe sobre a autorização conjunta da Secretaria Especial da Receita Federal do Brasil (RFB) e do Comitê Gestor do Imposto sobre Bens e Serviços (CGIBS) para publicação na Internet, em domínios públicos próprios da RFB e do CGIBS, do Manual de Integração e do Swagger da solução para a Plataforma Pública do Split Payment."
  - *Nota de grafia:* na página do CGIBS a ementa aparece com "Manual de **Integrado**" (e "ComitÊ Gestor... Servigos", com erros de digitação). No sistema de normas da Receita, a ementa traz "Manual de **Integração**", que é a forma usada no art. 1º do próprio ato. Esta análise usa "Manual de Integração".
- **Fundamento citado no preâmbulo:** arts. 60, §§ 2º e 3º, e 480 da Lei Complementar nº 214, de 16/01/2025 (conforme transcrição do sistema de normas da Receita).
- **Assinantes:** Secretário Especial da Receita Federal do Brasil e Presidente do Comitê Gestor do IBS.

> **Como ler esta análise:** o ato é curto (3 artigos) e o conteúdo dele é uma **autorização de publicação**. Explicações sobre o que é split payment e o que é Swagger são contexto didático, marcadas como tal — não são texto do ato.

## 1. Em linguagem simples

Este ato **não cria imposto, não fixa data de cobrança e não obriga nenhuma empresa a fazer nada**. Ele apenas **autoriza a Receita Federal e o CGIBS a publicarem na internet** dois materiais técnicos:

1. o **Manual de Integração** da Plataforma Pública do Split Payment; e
2. o **Swagger** dessa solução (em linguagem simples: a documentação interativa das APIs — os "endereços e formatos" que os sistemas dos bancos e das instituições de pagamento vão usar para conversar com a plataforma).

Para entender o contexto (isto é explicação, não texto do ato): o **split payment** é o mecanismo, previsto na LC nº 214/2025, pelo qual, na liquidação financeira de uma transação de consumo (por exemplo, quando um pagamento é processado), a parcela correspondente ao IBS e à CBS é **segregada** (separada) e recolhida diretamente à RFB (CBS) e ao CGIBS (IBS), em vez de passar inteira pelo vendedor para ele recolher depois. Quem executa essa segregação são os **prestadores de serviços de pagamento eletrônico** e as **instituições operadoras de sistemas de pagamento** — e são eles que precisam do manual e do Swagger para começar a desenvolver seus sistemas. É exatamente esse o objetivo declarado no art. 2º do ato.

Resumindo: o Ato nº 2 é o "sinal verde oficial" para divulgar o manual técnico do split payment, para o setor de pagamentos começar a programar.

## 2. O que a norma determina

O ato tem 3 artigos.

### Art. 1º — autorização de publicação

Autoriza a publicação na internet, em domínios públicos próprios da RFB e do CGIBS, do **Manual de Integração** e do **Swagger** da solução para a Plataforma Pública do Split Payment.

### Art. 2º — objetivo da publicação

A publicação tem o objetivo de **dar conhecimento**, para **início do desenvolvimento de suas soluções**, aos:

- prestadores de serviços de pagamento eletrônico; e
- instituições operadoras de sistemas de pagamento,

que realizarão a **segregação e o recolhimento** à RFB e ao CGIBS, **na liquidação financeira das transações de consumo**, dos valores de CBS e IBS, conforme previsto na LC nº 214/2025.

### Art. 3º — vigência/efeitos

O ato será publicado no DOU e **produzirá efeitos a partir da data de sua publicação**.

### O que o texto não contém (conferido nos 3 artigos)

- Nenhuma data de início de obrigatoriedade do split payment.
- Nenhuma regra sobre quais meios de pagamento entram, em que ordem, ou sobre operações B2B/B2C.
- Nenhuma versão numerada do manual ou do Swagger (o ato não diz "versão 1.0" nem congela um conteúdo — ele autoriza a publicação dos materiais).
- Nenhuma menção a Simples Nacional, DAS ou MEI.

## 3. Quem é afetado

- **Diretamente (destinatários do conhecimento, art. 2º):** prestadores de serviços de pagamento eletrônico e instituições operadoras de sistemas de pagamento — bancos, instituições de pagamento, credenciadoras/adquirentes e congêneres, na medida em que se enquadrem nessas categorias (o ato usa as categorias genéricas, sem listar empresas).
- **Indiretamente:** desenvolvedores e fornecedores de tecnologia dessas instituições; e, mais adiante, o comércio e os prestadores de serviço em geral, porque o split payment, quando entrar em operação por normas próprias, mexerá no fluxo de caixa de quem recebe pagamentos. **Mas esse efeito futuro não nasce deste ato** — nasce da LC nº 214/2025 e dos atos que disciplinarem a implantação.

## 4. Vigência e prazos

| Marco | Data | Base |
|---|---|---|
| Assinatura do ato | 27/05/2026 | Título do ato |
| Publicação no DOU / disponibilização no site do CGIBS | 03/06/2026 | Página de Atos Conjuntos do CGIBS; sistema de normas da Receita |
| Produção de efeitos | A partir da publicação | Art. 3º |
| Prazo para desenvolver, homologar ou entrar em operação | **Não fixado neste ato** | Ausência no texto dos 3 artigos |

## 5. O que NÃO muda / limites

- **Não institui o split payment**: quem prevê o mecanismo é a LC nº 214/2025 (o art. 2º do ato remete a ela). O ato só autoriza publicar a documentação técnica.
- **Não torna o split obrigatório em nenhuma data** e não define cronograma de implantação, meios de pagamento abrangidos nem hipóteses de dispensa.
- **Não altera documento fiscal**: nada aqui muda NF-e, NFC-e, NFS-e ou seus campos.
- **Não define alíquota nem valor a segregar**: a segregação é "dos valores de CBS e IBS" conforme a LC nº 214/2025; o cálculo não está neste ato.
- **Não congela versão do manual**: como o ato não numera versão, atualizações posteriores do Manual de Integração/Swagger dependem de atos próprios (inclusive da série dos Atos Técnicos Conjuntos, que é distinta). Quem estuda deve sempre conferir qual é a versão vigente da documentação, e não presumir que a de junho/2026 é a final.
- **Não menciona Simples Nacional nem DAS** (ver seção 8).

## 6. Relação com outros atos

- **LC nº 214/2025:** fundamento do ato (arts. 60, §§ 2º e 3º, e 480) e norma que prevê a segregação/recolhimento na liquidação financeira (remissão do art. 2º).
- **Ato Conjunto nº 1/2025:** tratou dos documentos fiscais de 2026; o Ato nº 2 é o primeiro da série a tratar da **infraestrutura de pagamento** (split), tema diferente do documento fiscal em si.
- **Ato Conjunto nº 3/2026:** ato "irmão" de autorização de publicação, mas da documentação técnica da DeRE (regimes específicos), não do split payment.
- **Atos Técnicos Conjuntos sobre split payment:** a documentação da Plataforma Pública do Split Payment foi depois atualizada/aprovada por atos da série técnica (por exemplo, o Ato Técnico Conjunto nº 17/2026 aprovou novas versões da documentação da plataforma, conforme registros anteriores deste estudo). Série técnica ≠ série dos Atos Conjuntos; os números se repetem entre as séries.
- **Cronograma de implantação do split:** **não confirmado** a partir deste ato. Qualquer data de obrigatoriedade (por meio de pagamento, B2B/B2C etc.) precisa ser buscada nos atos e comunicados específicos de implantação — não deduzir do Ato nº 2.

## 7. Leitura prática para estudo (checklist)

- [ ] Sei que o Ato nº 2 é só autorização de publicação de manual + Swagger, sem obrigatoriedade nem data de split?
- [ ] Sei quem são os destinatários do art. 2º (pagamentos, não o comércio em geral)?
- [ ] Sei explicar, com minhas palavras, o que é segregar IBS/CBS na liquidação financeira?
- [ ] Não confundo "Manual de Integração" (grafia do art. 1º e das normas da Receita) com o "Manual de Integrado" da ementa na página do CGIBS?
- [ ] Se for consultar o manual, conferi a versão vigente em vez de presumir a de junho/2026?

## 8. Efeito para empresa do Simples Nacional

- O ato **não menciona Simples Nacional, DAS nem MEI** em nenhum dos seus 3 artigos. Expressamente: não há regra neste ato sobre como o split payment tratará, ou não, operações de empresa do Simples.
- **Leitura fundamentada:** para a empresa do Simples, o Ato nº 2 não gera providência, prazo nem mudança de procedimento. O interesse prático é apenas de acompanhamento: se e quando o split payment for implantado por normas próprias, a forma de recebimento das vendas (inclusive por marketplace e meios eletrônicos) pode ser afetada no fluxo de caixa — mas isso dependerá dos atos de implantação, que deverão ser lidos quando existirem, sem presumir repasse, retenção ou dispensa para o Simples a partir deste ato.

## 9. Fontes oficiais

- CGIBS — página de Atos Conjuntos (ementa e disponibilização em 03/06/2026, com PDF do ato assinado): https://cgibs.gov.br/atos-conjuntos
- Receita Federal — sistema de normas, listagem dos Atos Conjuntos RFB/CGIBS (Ato nº 2 com data de 03/06/2026 e ementa com "Manual de Integração"): https://normas.receita.fazenda.gov.br/pesquisa?tipoPesquisa=formulario&tipoData=dataPublicacao&apenasAtosVigentes=false&apenasAtosInternos=false&publicado=true&internet=true&orgaosSelecionados=RFB%3BCGIBS&tiposAtosSelecionados=100&ordenacaoColuna=publicacao&ordenacaoDirecao=desc&paginacaoPaginaAtual=1&pagin

*Observação de fonte:* o texto dos 3 artigos foi conferido em transcrições do sistema de normas da Receita retornadas na pesquisa (incluindo a indicação de DOU de 03/06/2026, seção 1, página 75) e na ementa oficial da página do CGIBS. A página individual do Ato nº 2 no sistema de normas não foi aberta diretamente nesta análise; recomenda-se, para citação formal, abrir o PDF assinado na página do CGIBS ou o DOU.
