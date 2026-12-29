# Informe Técnico 2025.002 v1.80 — Tabela cClassTrib: 9 códigos novos e indicadores alterados

> Análise didática incluída em 29/12/2026. O Informe Técnico 2025.002
> divulga as tabelas de classificação tributária do IBS e da CBS que os
> documentos fiscais eletrônicos mandam usar; a versão 1.80, divulgada em
> 23/12/2026, é a atualização mais recente localizada. Informe Técnico não
> é Nota Técnica, Ato Conjunto nem Ato Técnico Conjunto: divulga a tabela,
> não cria obrigação nem alíquota. A visão geral dos informes de tabelas
> segue na página [Informes Técnicos de tabelas](informes-tecnicos-tabelas-rtc.html);
> esta página detalha só a versão 1.80.

## Ficha do ato

| Campo | Informação |
|---|---|
| Número | Informe Técnico 2025.002, versão 1.80 |
| Publicação | Divulgado em 23/12/2026 no Portal Nacional da NF-e (Documentos, Informes Técnicos); planilha da tabela em Documentos, Diversos |
| Ementa | Atualiza a tabela de Código de Classificação Tributária do IBS e da CBS (cClassTrib): 9 códigos novos, indicadores por documento alterados em 6 códigos e descrições atualizadas; 182 códigos, 179 vigentes, 18 CST sem mudança |
| Implantação | Homologação e produção até 04/01/2027 |
| Série | Informes Técnicos dos projetos DF-e |

## 1. Em linguagem simples

Cada item da nota fiscal da reforma carrega dois códigos: o CST, de três
dígitos, que diz a situação tributária (tributação integral, alíquota
reduzida, isenção, diferimento e assim por diante), e o `cClassTrib`, de
seis dígitos, que detalha o motivo e aponta o artigo da Lei Complementar
nº 214/2025 — os três primeiros dígitos do `cClassTrib` repetem o CST.
A versão 1.80 acrescenta nove situações que ainda não tinham código
próprio, muda em quais documentos seis códigos já existentes podem ser
informados e atualiza descrições. A tabela passa de 173 para 182 códigos
(179 vigentes); os 18 CST não mudam e nenhum código foi encerrado nesta
versão, segundo as conferências da planilha v1.80.

## 2. O que determina (detalhado)

### 2.1 Os 9 códigos novos

| Código | Situação | Documento | Base na LC nº 214/2025 |
|---|---|---|---|
| 200057 | Venda de automóvel de passageiros de fabricação nacional a pessoa com deficiência física, visual ou auditiva (alíquota zero) | NF-e | art. 149, II, a |
| 200058 | Venda de automóvel de passageiros de fabricação nacional a pessoa com deficiência mental severa ou profunda (alíquota zero) | NF-e | art. 149, II, b |
| 200059 | Venda de automóvel de passageiros de fabricação nacional a pessoa com transtorno do espectro autista — TEA (alíquota zero) | NF-e | art. 149, II, c |
| 410038 | Incorporação do bem ao ativo imobilizado pelo próprio fabricante | NF-e | art. 412, IV |
| 410039 | Extração de bem mineral | NF-e | art. 412, V |
| 510002 | Diferimento de insumos agropecuários e aquícolas (Anexo IX) na importação | Duimp | art. 138, § 2º |
| 550030 | Permanência temporária para uso econômico, com pagamento proporcional | NF-e e Duimp | art. 89 |
| 550031 | Permanência temporária de aeronaves, componentes e motores, com dispensa de pagamento | NF-e e Duimp | art. 89, § 4º |
| 820010 | Contranota de aquisição de produtor rural contribuinte | NF-e | art. 60 |

- Os três códigos de automóvel (200057 a 200059) têm redução de 100% no
  IBS e na CBS e separam por público o que antes estava reunido no
  200015, que na v1.80 passa a citar só os motoristas profissionais
  (táxi, art. 149, I). As demais condições do art. 149, como o limite de
  preço do automóvel, seguem na lei, não na tabela.
- Os códigos 410038 e 410039 têm CST 410 (imunidade e não incidência)
  para IBS e CBS, sem alíquota; o art. 412 citado é o dos momentos do
  fato gerador do Imposto Seletivo.
- No 820010, a tributação é declarada no documento fiscal do fornecedor
  (contranota do produtor rural).
- A planilha marca início de vigência em 01/01/2026 para os nove
  códigos, sem data final; na prática, o uso depende de o autorizador já
  ter carregado a versão 1.80.

### 2.2 Indicadores alterados em 6 códigos existentes

Cada código tem, na planilha, um indicador por documento dizendo se ele
pode ser informado naquele modelo. A v1.80 muda essa permissão em seis
códigos:

| Código | Assunto | Mudança na v1.80 |
|---|---|---|
| 550024 | Renaval (art. 107, II) | Passa a valer na NF-e |
| 550025 | Renaval (art. 107, III) | Passa a valer na NF-e |
| 410029 | Operações acobertadas somente pelo ICMS | Passa a valer na NFCom |
| 200015 | Automóveis para motoristas profissionais | Deixa de valer na NFC-e |
| 200032 | Medicamentos registrados na Anvisa ou de farmácia de manipulação | Deixa de valer na DIR |
| 515001 | Diferimento de insumos agropecuários e aquícolas | Deixa de valer na Duimp (na importação, o código próprio passa a ser o 510002) |

Na NF-e e na NFC-e, código não permitido no modelo gera a rejeição 1025
(regra UB14-25 da NT 2025.002-RTC v1.62). Para o 200015 na NFC-e, a
recusa começa quando o autorizador atualizar a tabela — o informe dá
prazo até 04/01/2027, sem um dia único.

### 2.3 Descrições atualizadas

A versão também atualiza descrições e corrige grafia e redação em outros
códigos (por exemplo, "deterioração" nos códigos 410030 e 620007, e o
link do 550029 apontando para o art. 102 da lei), sem mudar a situação
tributária desses códigos.

## 3. Quem é afetado

ERPs, hubs e cadastros fiscais que mantêm a tabela `cClassTrib` no
sistema, e os emitentes das operações alcançadas: concessionárias e
fabricantes de automóveis, fabricantes que incorporam bem ao ativo
imobilizado, extrativas minerais, importadores de insumos agropecuários
e aquícolas e de bens em permanência temporária, e adquirentes que
emitem contranota de produtor rural. Código de classificação é decisão
fiscal, não só técnica: a escolha do código de cada operação continua
sendo do contador.

## 4. Vigência e prazos

- Divulgação da versão 1.80 em 23/12/2026.
- Implantação em homologação e em produção até 04/01/2027, nos dois
  ambientes, sem dia único fixado no informe.
- Cobrança de IBS, CBS e Imposto Seletivo só em 01/03/2027, pelo
  Comunicado Conjunto RFB/CGIBS de 23/12/2026; até 28/02/2027 o destaque
  é apenas em teste, com exceção expressa para o Simples puro. A
  atualização da tabela até 04/01/2027 é prontidão técnica dos
  autorizadores e dos sistemas, não antecipação da cobrança.

## 5. O que NÃO muda

- Os 18 CST seguem os mesmos; nenhum código foi encerrado ou removido
  nesta versão — os 173 anteriores continuam na planilha, que passa a
  182 códigos, 179 vigentes.
- Informe não cria obrigação, alíquota nem benefício: divulga a tabela
  que a Lei Complementar nº 214/2025 e as notas técnicas pressupõem. A
  tabela de alíquotas dentro do próprio informe ainda mostra "Aguardar
  Legislação" para a CBS de 2027; a alíquota oficial de 10,4% está no
  Informe Técnico 2026.002 v2.00.
- Nenhum código novo alcança comércio de marketplace nem serviço de
  oficina do subitem 14.01 da Lei Complementar nº 116/2003, e nenhum dos
  nove vale em CT-e ou NFCom — valem só na NF-e, na Duimp ou nas duas.
- O marco do Simples puro segue 01/03/2027, com a exceção de destaque
  até 28/02/2027.

## 6. Relação com outros atos

A versão 1.71 do Informe Técnico 2025.002 e a tabela `cClassTrib` foram
aprovadas pelo Ato Técnico Conjunto RFB/CGIBS nº 10/2026; ato aprovador
específico da versão 1.80 não foi localizado até 29/12/2026 — lacuna
registrada. A rejeição por código não permitido no modelo é a 1025, da
NT 2025.002-RTC v1.62 da NF-e/NFC-e. A tabela oficial também é
consultável on-line, com filtros, no portal da SVRS (Classificação
Tributária) e nos portais dos documentos fiscais eletrônicos.

## 7. Checklist prático de estudo

1. ERP/hub atualizado para a tabela v1.80 até 04/01/2027, em homologação
   e produção?
2. Itens com 200015 revistos, em especial os de NFC-e e os de venda a
   pessoa com deficiência ou com transtorno do espectro autista, que
   ganharam os códigos 200057 a 200059?
3. Itens que usam 200032, 410029, 515001, 550024 e 550025 revistos pelo
   indicador novo de documento?
4. Alguma operação concreta se enquadra nos nove códigos novos, com
   confirmação do contador antes de cadastrar?

## 8. Efeito para empresa do Simples Nacional

Nenhum dos nove códigos novos alcança o comércio por marketplace nem o
serviço de oficina do subitem 14.01, e os indicadores alterados também
não tratam dessas operações. Para a empresa do Simples puro, nada muda
nesta versão: segue sem destaque obrigatório de IBS/CBS até 28/02/2027 e
o marco único de 01/03/2027 para NFS-e e NF-e/NFC-e permanece. A
classificação da operação continua sendo a referência do tratamento a
partir de 01/03/2027, sem afirmar código de item concreto sem a tabela e
o caso.

## 9. Fontes oficiais

- Informe Técnico 2025.002 v1.80 (PDF, Portal Nacional da NF-e): https://www.nfe.fazenda.gov.br/portal/exibirArquivo.aspx?conteudo=RdNyv0aHySw=
- Tabela cClassTrib v1.80 (planilha, Portal Nacional da NF-e, Documentos, Diversos): https://www.nfe.fazenda.gov.br/portal/exibirArquivo.aspx?conteudo=twJ9haV4jgE=
- Informes Técnicos do Portal Nacional da NF-e: https://www.nfe.fazenda.gov.br/portal/listaConteudo.aspx?AspxAutoDetectCookieSupport=1&tipoConteudo=B%2F6oigHgyAw%3D
- Tabela on-line de Classificação Tributária (SVRS): https://dfe-portal.svrs.rs.gov.br/DFE/TabelaClassificacaoTributaria
- Lei Complementar nº 214/2025: https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp214.htm

Lacuna registrada em 29/12/2026: na consulta aberta, a lista de Informes
Técnicos do Portal da NF-e servia cópia anterior a dezembro de 2026 (a
mais recente exibida era a v1.71, de 30/10/2026) e a leitura direta do
PDF oficial da v1.80 não respondeu; os endereços exatos do PDF e da
planilha acima e o conteúdo da versão foram conferidos contra fontes
técnicas que declaram leitura do documento oficial (TOTVS e Migrate,
23–28/12/2026), convergentes nos nove códigos, nos seis indicadores e
no prazo de 04/01/2027. Ato aprovador específico da v1.80 não
localizado até 29/12/2026.
