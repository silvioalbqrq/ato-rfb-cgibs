# Ato Conjunto RFB/CGIBS nº 3, de 19 de junho de 2026 — Documentação técnica da DeRE

## Ficha

- **Número e data:** Ato Conjunto RFB/CGIBS nº 3, de 19/06/2026.
- **Publicação/disponibilização:** publicado e disponibilizado no site do CGIBS em **22/06/2026** (página de Atos Conjuntos do CGIBS). O sistema de normas da Receita lista o ato com data de 22/06/2026, e transcrição do DOU indica Diário Oficial da União de 22/06/2026, seção 1.
- **Ementa oficial:** "Dispõe sobre a autorização conjunta do Comitê Gestor do Imposto sobre Bens e Serviços (CGIBS) e da Secretaria Especial da Receita Federal do Brasil (RFB) para publicação na Internet, em domínios públicos próprios do CGIBS e da RFB, da documentação técnica da Declaração de Regimes Específicos (DeRE), e ratifica suas versões preliminares."
- **Fundamento citado no preâmbulo:** arts. 60, 305 e 480 da Lei Complementar nº 214, de 16/01/2025.
- **Assinantes:** Presidente do Comitê Gestor do IBS e Secretário Especial da Receita Federal do Brasil.

> **Como ler esta análise:** como o Ato nº 2, este é um ato de **autorização de publicação de documentação técnica** — aqui, da DeRE. O texto dos 5 artigos foi conferido no sistema de normas da Receita Federal (que ressalva: "Este texto não substitui o publicado oficialmente"). Explicações sobre o que é a DeRE são contexto didático marcado como tal.

## 1. Em linguagem simples

A **DeRE (Declaração de Regimes Específicos)** é um dos 4 documentos novos anunciados pelo Ato Conjunto nº 1/2025 (art. 2º, § 2º, II). Em linguagem simples (contexto, não texto do ato): ela é a declaração pela qual contribuintes de **regimes específicos** de tributação do IBS/CBS — notadamente **serviços financeiros, planos de assistência à saúde e concursos de prognósticos** (apostas/loterias) — prestam as informações necessárias para apurar os tributos nesses regimes, que não seguem a lógica comum de nota por operação.

O Ato nº 3 faz três coisas:

1. **Autoriza publicar** na internet (domínios do CGIBS e da RFB) o pacote de documentação técnica da DeRE na **versão 1.1.0**;
2. **Lista do que esse pacote é feito** (manual do usuário, leiautes, tabelas, regras de validação, arquivos XSD, mais um pacote para desenvolvedores); e
3. **Ratifica** as versões preliminares anteriores (1.0.0 e 1.0.1), que tinham sido divulgadas como minuta, consolidando tudo na versão oficial 1.1.0.

Objetivo declarado: dar conhecimento aos contribuintes dos regimes específicos para que **comecem a desenvolver e adaptar seus sistemas**. O ato não fixa, ele mesmo, a data em que entregar a DeRE se torna obrigatório — esse calendário veio no Ato Conjunto nº 4/2026 (inciso XVII).

## 2. O que a norma determina

O ato tem 5 artigos.

### Art. 1º — autorização e versão

Autoriza a publicação na internet, em domínios públicos próprios do CGIBS e da RFB, do pacote de documentação técnica da DeRE na **versão 1.1.0**.

### Art. 2º — composição do pacote

A documentação técnica é constituída por:

1. **Manual de Orientação do Usuário da DeRE (MOD)**;
2. **Leiautes da DeRE (Especificação Técnica dos Eventos)**;
3. **Anexo I – Tabelas**;
4. **Anexo II – Regras de Validação**; e
5. **Arquivos XSD** (XML Schema Definition — em linguagem simples, os arquivos que definem a estrutura/formato válido dos XMLs da declaração).

**Parágrafo único:** integra também a publicação o **pacote técnico direcionado aos desenvolvedores, na versão 1.0.0**, composto por:

1. Manual do Desenvolvedor;
2. Mensagens de Erro do Sistema; e
3. Manual de Integração Técnica – Receita Integra.

*Detalhe que merece atenção no estudo:* as versões não são iguais — o pacote principal é **1.1.0** e o pacote de desenvolvedores é **1.0.0**. Não é erro de leitura; é o que o art. 2º e seu parágrafo único dizem.

### Art. 3º — ratificação das versões preliminares

Ficam **ratificadas** as publicações das versões **1.0.0 e 1.0.1** do pacote técnico, disponibilizadas anteriormente em caráter preliminar (minuta) para conhecimento inicial da sociedade, restando a documentação técnica, as regras de negócio e os leiautes da DeRE **consolidados na versão oficial 1.1.0**, objeto desta publicação.

Em linguagem simples: quem já tinha estudado ou começado a desenvolver com base nas minutas não perdeu o trabalho por um ato "novo do zero" — o ato reconhece aquelas versões e declara que a referência oficial consolidada passa a ser a 1.1.0.

### Art. 4º — propósito e destinatários

A publicação tem o propósito de dar conhecimento, para **início do desenvolvimento e da adaptação de seus sistemas corporativos**, aos contribuintes sujeitos aos **regimes específicos de tributação**, notadamente:

- prestadores de serviços financeiros;
- operadoras de planos de assistência à saúde; e
- entidades exploradoras de concursos de prognósticos.

*Nota de leitura:* o "notadamente" indica que a lista é exemplificativa dos principais destinatários, não necessariamente exaustiva de todos os regimes específicos da LC nº 214/2025. Quem está ou não em regime específico é definição da lei e dos regulamentos, não deste ato.

### Art. 5º — vigência/efeitos

O ato será publicado no DOU e no sítio eletrônico do CGIBS, **produzindo efeitos a partir da data de sua publicação**.

## 3. Quem é afetado

- **Diretamente:** contribuintes sujeitos aos regimes específicos de tributação do IBS/CBS — notadamente serviços financeiros, operadoras de planos de assistência à saúde e entidades exploradoras de concursos de prognósticos (art. 4º) — e suas áreas de tecnologia/contabilidade, que passam a ter a documentação oficial 1.1.0 para desenvolver.
- **Indiretamente:** desenvolvedores de software que atendem esses setores (pacote de desenvolvedores 1.0.0, art. 2º, parágrafo único).
- **Não é o público deste ato:** o comércio e os serviços em geral, que registram operações por NF-e/NFS-e e demais documentos — a DeRE é declaração de regimes específicos, não documento de venda comum.

## 4. Vigência e prazos

| Marco | Data | Base |
|---|---|---|
| Assinatura do ato | 19/06/2026 | Título do ato |
| Publicação (DOU, seção 1) e disponibilização no site do CGIBS | 22/06/2026 | Página de Atos Conjuntos do CGIBS; sistema de normas da Receita; transcrição do DOU |
| Produção de efeitos | A partir da publicação | Art. 5º |
| Versão oficial consolidada da documentação | 1.1.0 (pacote principal); 1.0.0 (pacote de desenvolvedores) | Arts. 1º e 2º |
| Data de obrigatoriedade de entrega da DeRE | **Não fixada neste ato** — ver Ato Conjunto nº 4/2026, art. 1º, XVII (eventos de tabela, eventos periódicos mensais e demais eventos, com alterações posteriores do Ato nº 7/2026) | Ausência no texto; calendário no Ato nº 4 |

## 5. O que NÃO muda / limites

- **Não cria a DeRE nem define quem deve entregá-la**: a DeRE foi anunciada no Ato nº 1/2025 como documento a ser instituído pelos regulamentos, e os regimes específicos são da LC nº 214/2025 (o preâmbulo cita também o art. 305 da lei). Este ato só publica e consolida a documentação técnica.
- **Não fixa prazo de entrega, periodicidade nem penalidade**: calendário de eventos está no Ato nº 4/2026; regras de negócio e leiautes estão nos documentos do pacote (MOD, leiautes, tabelas, validações, XSD), que **não foram lidos** para esta análise — portanto, nada aqui afirma conteúdo interno do manual.
- **Não congela a documentação para sempre**: ratifica as minutas e consolida a 1.1.0 como oficial nesta publicação; versões futuras dependem de novos atos. Para estudo e desenvolvimento, conferir sempre a versão vigente.
- **Não trata de NF-e, NFS-e ou split payment**: temas dos Atos nº 1, 4 e 2, respectivamente.
- **Não menciona Simples Nacional nem DAS** (ver seção 8).

## 6. Relação com outros atos

- **Ato Conjunto nº 1/2025, art. 2º, § 2º, II:** anunciou a DeRE entre os documentos a serem instituídos pelos regulamentos. O Ato nº 3 é a etapa de documentação técnica desse documento.
- **Ato Conjunto nº 2/2026:** ato "irmão" de autorização de publicação — lá, Manual de Integração e Swagger do split payment; aqui, pacote técnico da DeRE. Diferença: o Ato nº 3 também **ratifica versões preliminares** e numera as versões; o Ato nº 2 não faz nenhuma das duas coisas.
- **Ato Conjunto nº 4/2026, art. 1º, XVII:** fixa as datas de início da obrigatoriedade da DeRE por tipo de evento (tabela do contribuinte, periódicos mensais — com a regra de entrega até o dia 15 do mês seguinte no § 5º — e demais eventos), depois alteradas em parte pelo Ato nº 7/2026. Ver análise do Ato nº 4.
- **LC nº 214/2025:** fundamento (arts. 60, 305 e 480) e norma dos regimes específicos.
- **Atos Técnicos Conjuntos:** série distinta; documentação técnica de outros documentos e atualizações posteriores podem vir por ela — não confundir numeração.

## 7. Leitura prática para estudo (checklist)

- [ ] Sei que o Ato nº 3 publica documentação (versão 1.1.0) e ratifica minutas (1.0.0/1.0.1), sem fixar data de entrega?
- [ ] Sei listar os 5 itens do pacote principal e os 3 do pacote de desenvolvedores — e que as versões são diferentes (1.1.0 × 1.0.0)?
- [ ] Sei quem são os destinatários do art. 4º e o sentido do "notadamente"?
- [ ] Não confundo DeRE (regimes específicos) com documento de venda do comércio/serviço comum?
- [ ] Para saber quando entregar, vou ao Ato nº 4, XVII — e não a este ato?

## 8. Efeito para empresa do Simples Nacional

- O ato **não menciona Simples Nacional, DAS nem MEI** em nenhum dos seus 5 artigos. Expressamente: não há regra neste ato ligando a DeRE a empresa do Simples.
- **Leitura fundamentada:** a DeRE, pelo art. 4º, é voltada a contribuintes de regimes específicos (serviços financeiros, saúde suplementar, prognósticos). Uma empresa do Simples de comércio/serviço comum não é destinatária deste ato e não tem providência a tomar por causa dele. Se uma empresa concreta, mesmo no Simples, exercesse atividade de regime específico, o enquadramento dependeria da LC nº 214/2025 e dos regulamentos — **não confirmado** e fora do alcance deste ato; seria caso para confirmação específica com o contador, sem presumir nem a obrigação nem a dispensa a partir do Ato nº 3.

## 9. Fontes oficiais

- CGIBS — página de Atos Conjuntos (ementa e disponibilização em 22/06/2026): https://cgibs.gov.br/atos-conjuntos
- Receita Federal — sistema de normas, texto do Ato Conj. RFB/CGIBS nº 3/2026 (arts. 1º a 5º): https://normas.receita.fazenda.gov.br/sijut2consulta/link.action?idAto=151927

*Observação de fonte:* a indicação de DOU de 22/06/2026, seção 1, vem de transcrição do DOU retornada na pesquisa e é coerente com a data de disponibilização no CGIBS e com a listagem do sistema de normas da Receita. O conteúdo interno do pacote técnico da DeRE (MOD, leiautes, XSD etc.) não foi aberto para esta análise.
