# Nota Técnica 2025.002-RTC v1.62 — Adequações da NF-e e da NFC-e ao IBS e à CBS

> Análise didática incluída em 25/12/2026, a partir da lista indicada por Silvio no Portal da NF-e. Nota Técnica não é Ato Conjunto nem Ato Técnico Conjunto: é a especificação técnica aprovada/ratificada por atos técnicos. Sem inventar: lacunas vêm registradas.

## Ficha do ato

| Campo | Informação |
|---|---|
| Número | Nota Técnica 2025.002-RTC, versão 1.62, NF-e modelo 55 e NFC-e modelo 65 |
| Publicação | 23/12/2026 no portal DF-e/SVRS; fonte secundária registra 24/12/2026 em outro portal — divergência mantida |
| Ementa | Adequações dos leiautes da NF-e e da NFC-e à Reforma Tributária do Consumo: grupo IBS/CBS por item, totais, notas de débito e crédito e casos especiais; a v1.62 ajusta regras pela prorrogação para 01/03/2027 |
| Série | Nota Técnica do projeto NF-e/NFC-e — não confundir com Informe Técnico 2025.002 (tabelas) |

## 1. Em linguagem simples

É a NT estrutural da reforma na nota de mercadoria: cria onde informar CST, cClassTrib, base, alíquotas e valores de IBS estadual, IBS municipal e CBS em cada item, os totais novos e as notas de débito e crédito. A versão 1.62, de 23/12/2026, não cria campo novo: adapta seis regras ao adiamento, aceitando até 28/02/2027 as alíquotas de teste de 2026 ou as de 2027 sem rejeição.

## 2. O que determina (detalhado)

- Grupo `IBSCBS` por item, com `CST`, `cClassTrib`, `vBC`, `gIBSUF`, `gIBSMun`, `gCBS` e subgrupos de diferimento, devolução de tributo e redução; grupos especiais de tributação regular, compra governamental, monofasia de combustíveis, transferência e estorno de crédito e crédito presumido.
- Totais com `vNFTot` (total com os novos tributos) e notas de débito (`finNFe=6`, tipos 01 a 09, incluindo pagamento antecipado, perda em estoque, desenquadramento do Simples e retorno por recusa parcial) e de crédito (`finNFe=5`, tipos 01 a 06).
- Compra governamental, data prevista de entrega, município do fato gerador, `cIndOp`, contranota de produtor rural, pagamento antecipado por item e demais campos de casos especiais incorporados até a v1.60.
- Eventos saíram para a NT 2026.011, o DANFE para a NT 2026.010 e o Imposto Seletivo para a NT 2026.013: ler só esta NT não basta.
- V1.62: regras B25-80, UB18-10, UB37-10, UB56-20, UB95a-20 e UB100-10 alteradas. Até 28/02/2027 a produção aceita IBS estadual 0,1% ou 0,05%, IBS municipal 0% ou 0,05% e CBS 0,9% ou 10,40%; o período é só de teste, sem cobrança nem repasse ao comprador. Nota de débito tipo 06 pode levar PIS/Cofins até 28/02/2027; regras da CBS monofásica ad rem valem em produção em 01/03/2027.

## 3. Quem é afetado

Emissores de NF-e/NFC-e do regime regular, ERPs, hubs e marketplaces. Para o Simples puro, os campos próprios estão na NT 2026.005; preencher grupo do regime regular em nota do Simples puro pode gerar inconsistência.

## 4. Vigência e prazos

- V1.60 em três etapas: produção em 14/12/2026, 22/03/2027 e 26/04/2027. V1.61 e v1.62 imediatas.
- Rejeição 1115 (grupo IBSCBS não informado, regra UB12-10): homologação desde 01/07/2026 para regime normal, produção ainda sem data — a NT, sozinha, ainda não rejeita em produção a nota sem o grupo.
- Marco legal: cobrança só em 01/03/2027; Simples puro sem destaque obrigatório até 28/02/2027. Aceitar alíquota não é obrigação de destacar.

## 5. O que NÃO muda

Não fixa alíquota nem obrigação legal de destaque (isso é dos atos conjuntos e da lei), não trata da NFS-e da oficina e não resolve DAS de janeiro/fevereiro de 2027, `regApIBSCBSSN` nem `cAtvSN` — este último é da NT 2026.005.

## 6. Relação com outros atos

Aprovada em versões sucessivas pelos Atos Técnicos Conjuntos nº 1 (v1.51), 8 (v1.52), 10 (v1.53), 14 (v1.60) e 16 (v1.61); ato aprovador da v1.62 não localizado até 25/12/2026. Cronograma legal: Atos Conjuntos nº 4, 7 e 27/2026 e Comunicado Conjunto de 23/12/2026.

## 7. Checklist prático de estudo

1. Confirmar com ERP/hub a versão implantada (v1.62) e o PDF usado, pois houve relato de divergência na v1.61 entre portais.
2. Separar três datas: schema em produção, validação ativa e obrigação legal de destacar.
3. Não preencher grupo do regime regular em nota do Simples puro antes de 01/03/2027 sem definição do contador.
4. Testar devolução, retorno por recusa e nota de débito tipo 06 com o marco de 01/03/2027.

## 8. Efeito para empresa do Simples Nacional

Direto para o marketplace como leiaute de fundo, mas o preenchimento do Simples puro segue a NT 2026.005 a partir de 01/03/2027. Até 28/02/2027, exceção expressa de destaque; se o hub preencher grupos novos antes, as validações de totais e alíquotas já podem rejeitar.

## 9. Fontes oficiais

- Lista de Notas Técnicas do Portal da NF-e indicada por Silvio: https://www.nfe.fazenda.gov.br/portal/listaConteudo.aspx?tipoConteudo=04BIflQt1aY=
- Avisos do Portal da NF-e: https://www.nfe.fazenda.gov.br/portal/informe.aspx?AspxAutoDetectCookieSupport=1&ehCTG=false&page=0&pagesize=10
- Atos Técnicos Conjuntos no CGIBS: https://www.cgibs.gov.br/atos-tecnicos-conjuntos
- PDF oficial da v1.62 no Portal da NF-e (publicada em 24/12/2026; URL capturada na verificação de 26/12/2026): https://www.nfe.fazenda.gov.br/portal/exibirArquivo.aspx?conteudo=jSbrC2dPO8M=
- Lacuna: ato aprovador da v1.62 não localizado até 26/12/2026; detalhamento de regras conferido contra resumos técnicos que declaram leitura do PDF.
