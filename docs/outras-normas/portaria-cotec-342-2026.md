# Portaria Cotec nº 342/2026 — Calculadora de Tributos e gerador de DANFSe em código aberto no GitHub

> Análise didática para estudo e leitura posterior, incluída no site em 25/12/2026, localizada na varredura por data do sistema Normas da Receita Federal (novembro–dezembro/2026). Esta portaria **não** é Ato Conjunto RFB/CGIBS, Ato Técnico Conjunto nem Portaria Conjunta: é ato da Coordenação-Geral de Tecnologia e Segurança da Informação (Cotec) da Receita Federal, incluído por tratar expressamente da reforma tributária do consumo. Sem inventar: texto da norma, interpretação e lacunas vêm separados.

## Ficha do ato

| Campo | Informação |
|---|---|
| Número | Portaria Cotec nº 342, de 12/11/2026 |
| Publicação | DOU de 13/11/2026, edição 214-B, Seção 1 - Extra B, página 10, órgão Ministério da Fazenda/Secretaria Especial da Receita Federal do Brasil/Secretaria-Adjunta/Subsecretaria de Gestão Corporativa/Coordenação-Geral de Tecnologia e Segurança da Informação |
| Ementa | Dispõe sobre a publicação, em repositórios públicos do github.com, dos projetos de código-fonte "Calculadora de Tributos - Regime Regular", "Calculadora de Tributos - Simples Nacional" e "DANFSe Service", de titularidade da Secretaria Especial da Receita Federal do Brasil. |
| Série | Portaria Cotec (Coordenação-Geral de Tecnologia e Segurança da Informação da Receita Federal) — não confundir com Ato Conjunto RFB/CGIBS, Ato Técnico Conjunto nem Portaria Conjunta de mesmo número |

## 1. Em linguagem simples

A Receita Federal tem um motor oficial de cálculo dos tributos da reforma — a Calculadora de Tributos — e um gerador do DANFSe, o documento auxiliar da NFS-e. Esta portaria autoriza tornar **públicos** os repositórios de código-fonte desses três projetos no GitHub, na organização "ReceitaFederal": a calculadora do regime regular (CBS, IBS e Imposto Seletivo), a calculadora do Simples Nacional (CBS e IBS nas operações do regime) e o DANFSe Service (gera o PDF do DANFSe a partir do XML da NFS-e). O código sai sob licença livre MIT, com os hashes das versões iniciais registrados na própria portaria para conferência de autenticidade. Mas atenção ao limite que a portaria faz questão de escrever: publicar o código **não** significa suporte técnico ao público, compromisso de manutenção, validação de usos externos nem efeito vinculante ou normativo do código. Quem manda continua sendo a lei e os regulamentos; a calculadora é ferramenta de apoio, não norma.

## 2. O que determina (detalhado)

Assina a Coordenadora-Geral de Tecnologia e Segurança da Informação, com fundamento no inciso III do art. 358 do Regimento Interno da Receita Federal (Portaria ME nº 284, de 27/07/2020) e na Portaria Cotec nº 301, de 03/06/2026 (especialmente arts. 2º, inciso VIII, 7º e 23), invocando os princípios da transparência, da publicidade administrativa, da interoperabilidade e da segurança da informação. São sete artigos.

#### Art. 1º — os três repositórios tornados públicos

Fica autorizada a conversão de privados para públicos e a consequente publicação, na organização "ReceitaFederal" do github.com (https://github.com/ReceitaFederal), de três repositórios institucionais de código-fonte desenvolvidos no âmbito da Receita Federal:

- **I — "Calculadora de Tributos - Regime Regular"**: API REST que realiza o cálculo da CBS, do IBS e do Imposto Seletivo, no contexto da reforma tributária do consumo e da LC nº 214/2025, consulta as tabelas oficiais utilizadas no cálculo e gera e valida os grupos de tributação dos documentos fiscais eletrônicos. Disponível em https://github.com/ReceitaFederal/calculadora-rtc-regime-regular
- **II — "Calculadora de Tributos - Simples Nacional"**: API REST que realiza o cálculo da CBS e do IBS, no contexto da reforma e da LC nº 214/2025, nas operações submetidas ao regime do Simples Nacional. Disponível em https://github.com/ReceitaFederal/calculadora-rtc-simples-nacional
- **III — "DANFSe Service"**: serviço HTTP desenvolvido na linguagem Go para gerar o Documento Auxiliar da Nota Fiscal de Serviço eletrônica (DANFSe), em formato PDF, a partir do arquivo XML de uma NFS-e. Disponível em https://github.com/ReceitaFederal/calculadora-rtc-gerador-danfse

Os projetos dos incisos I e II destinam-se a empresas de tecnologia, desenvolvedores e contribuintes em geral (§ 1º); o do inciso III, aos usuários e integradores de soluções relacionadas à NFS-e (§ 2º).

#### Art. 2º — só repositório, com hashes das versões iniciais

Os projetos são disponibilizados exclusivamente na forma de repositórios eletrônicos; o código-fonte não é reproduzido na portaria. Para verificação de autenticidade, integridade e rastreabilidade, ficam registrados os hashes criptográficos das versões iniciais tornadas públicas (SHA-512 do pacote e SHA-1 do commit Git de cada projeto): regime regular, versão 1.6.1, commit SHA-1 150cccbe414d4a5edea703e4f7a424af5aa222c7; Simples Nacional, versão 0.0.6, commit SHA-1 c5b0f01c8351c3f0d0795cc617b29d233e9f98df; DANFSe Service, versão 1.0.0, commit SHA-1 8d79e6b2f7fad6375340afcb51c85ed370c64a14. Os hashes SHA-512 completos estão no texto oficial. O hash SHA-1 observa as regras e convenções padrão do Git (§ 2º).

#### Arts. 3º a 5º — titularidade e licença

Os códigos-fonte são de propriedade intelectual da Receita Federal, vedada interpretação que implique renúncia à titularidade dos direitos autorais (art. 3º). Os projetos são distribuídos nos termos da **licença de software livre MIT**, conforme o art. 7º da Portaria Cotec nº 301/2026 (art. 4º). Bibliotecas e componentes de terceiros permanecem sujeitos às respectivas licenças, conforme indicado nos repositórios e na documentação técnica (art. 5º).

#### Art. 6º — o que a publicação NÃO implica

A publicação em repositórios públicos não implica: **I** — garantia de suporte técnico ao público externo; **II** — compromisso de manutenção evolutiva ou corretiva; **III** — validação automática de usos externos não previstos pela Administração; ou **IV** — reconhecimento de **efeito vinculante ou normativo** dos códigos-fonte disponibilizados.

#### Art. 7º — vigência

Entra em vigor na data da publicação no DOU, ou seja, **13/11/2026** (edição extra B).

## 3. Quem é afetado

- **Empresas de tecnologia, desenvolvedores e contribuintes em geral**: destinatários expressos das duas calculadoras (art. 1º, § 1º) — podem baixar, estudar e integrar o código, sob licença MIT e sem garantia de suporte.
- **Usuários e integradores de soluções de NFS-e**: destinatários do DANFSe Service (art. 1º, § 2º), para gerar o PDF do DANFSe a partir do XML.
- **ERPs, hubs e sistemas emissores**: ganham uma referência oficial e aberta da lógica de cálculo e de geração/validação dos grupos de tributação, útil para conferir implementações — sem que isso transfira a responsabilidade pelo cálculo.
- **Receita Federal**: mantém a titularidade dos direitos autorais e não assume suporte nem manutenção perante o público externo.

## 4. Vigência e prazos

- **Data do ato:** 12/11/2026.
- **Publicação e vigência (art. 7º):** DOU de 13/11/2026, edição extra B (214-B); vigência imediata, na publicação.
- A portaria não fixa prazo para ninguém baixar ou adotar o código: é autorização de publicação, não obrigação de uso.
- Alerta de leitura: pelo Comunicado Conjunto RFB/CGIBS de 23/12/2026, a **cobrança** de CBS, IBS e Imposto Seletivo começa em 01/03/2027, com destaque apenas em teste até 28/02/2027. Esta portaria não foi alterada por aquele comunicado; as versões iniciais registradas são as de novembro/2026, e conferir se o código acompanhou ajustes posteriores — inclusive os do marco de 01/03/2027 — é tarefa de quem for usar os repositórios, sem compromisso de manutenção assumido pela Receita (art. 6º, inciso II).

## 5. O que NÃO muda

- **O código não vira norma**: o art. 6º, inciso IV, nega efeito vinculante ou normativo aos códigos-fonte. Em divergência entre calculadora e legislação, vale a legislação.
- **Não há suporte nem manutenção garantidos** ao público externo (art. 6º, incisos I e II), nem validação automática de usos não previstos (inciso III).
- **Não substitui o sistema da empresa nem do ERP**: a portaria autoriza publicar repositórios; não obriga usar, não homologa integração e não transfere responsabilidade pelo cálculo ou pelo documento.
- **Não altera alíquota, crédito, documento fiscal nem prazo** da reforma; e, fora o nome do projeto do inciso II, não regula o Simples Nacional nem o DAS.

## 6. Relação com outros atos

- **LC nº 214/2025**: contexto normativo das duas calculadoras, citado expressamente nos incisos I e II do art. 1º.
- **Portaria Cotec nº 301, de 03/06/2026**: fundamento da publicação e da licença MIT (arts. 2º, inciso VIII, 7º e 23, citados no preâmbulo; art. 7º citado no art. 4º).
- **Calculadora do regime regular × calculadora do Simples Nacional**: são projetos separados, com versões iniciais diferentes (1.6.1 e 0.0.6) — não confundir os repositórios nem usar um pelo outro.
- **DANFSe Service e a NFS-e da oficina**: o serviço gera o PDF do DANFSe a partir do XML; quem emite pelo Emissor Nacional web não precisa dele para emitir, mas integradores de NFS-e podem usá-lo para gerar o documento auxiliar.
- Não confundir com Ato Conjunto, Ato Técnico Conjunto ou Portaria Conjunta de nº 342, se vierem a existir — séries diferentes.

## 7. Checklist prático de estudo

1. Identifique o repositório certo para cada caso: regime regular, Simples Nacional ou DANFSe Service — são três projetos, três endereços.
2. Ao citar uma versão, confira o hash registrado no art. 2º para saber se é a versão inicial tornada pública ou uma posterior.
3. Lembre a licença (MIT, art. 4º) e os limites do art. 6º: sem suporte, sem manutenção garantida e sem efeito vinculante ou normativo.
4. Em qualquer divergência de cálculo, volte à LC nº 214/2025 e aos regulamentos: a calculadora materializa regras, não as cria.
5. Antes de usar o código em produção, verifique se houve atualização após o marco de cobrança de 01/03/2027 — a portaria não promete manutenção.

## 8. Efeito para empresa do Simples Nacional

Efeito direto apenas como ferramenta disponível, sem obrigação: a portaria não impõe cadastro, prazo ou uso obrigatório à empresa do Simples — nem à que vende por marketplace, nem à oficina que emite NFS-e pelo Emissor Nacional web. O ponto de atenção é prático e indireto: existe uma "Calculadora de Tributos - Simples Nacional" oficial e aberta (versão inicial 0.0.6), que o ERP ou o hub da empresa pode usar como referência para o cálculo de CBS e IBS nas operações do regime, e um gerador de DANFSe em código aberto para integradores de NFS-e. Como o código não tem efeito vinculante nem suporte garantido, a conferência com o contador e com o ERP continua necessária. Para o Simples puro, o marco prático de documentos com CBS/IBS segue sendo 01/03/2027, pelo Ato Conjunto RFB/CGIBS nº 27/2026 e pelo Comunicado Conjunto de 23/12/2026.

## 9. Fontes oficiais

- Texto no DOU de 13/11/2026, edição 214-B, Seção 1 - Extra B, página 10: https://www.in.gov.br/web/dou/-/portaria-cotec-n-342-de-12-de-novembro-de-2026-744398356
- Organização da Receita Federal no GitHub (art. 1º): https://github.com/ReceitaFederal
- Repositório "Calculadora de Tributos - Regime Regular": https://github.com/ReceitaFederal/calculadora-rtc-regime-regular
- Repositório "Calculadora de Tributos - Simples Nacional": https://github.com/ReceitaFederal/calculadora-rtc-simples-nacional
- Repositório "DANFSe Service": https://github.com/ReceitaFederal/calculadora-rtc-gerador-danfse
- Notícia oficial da Receita Federal sobre a publicação do código-fonte (16/11/2026, atualizada em 03/12/2026): https://www.gov.br/fazenda/pt-br/assuntos/noticias/2026/novembro/receita-federal-publica-primeiro-codigo-fonte-aberto-no-github-e-amplia-transparencia-da-reforma-tributaria
