# Nota Técnica 2026.007 v1.12 — Emissão por contribuinte exclusivo do IBS e da CBS

> Análise didática incluída em 25/12/2026, a partir do Portal da NF-e. Nota Técnica não é Ato Conjunto nem Ato Técnico Conjunto.

## Ficha do ato

| Campo | Informação |
|---|---|
| Número | Nota Técnica 2026.007, versão 1.12, principalmente NF-e modelo 55, com regras também para NFC-e |
| Publicação | V1.00 em 04/08/2026; v1.12 em 23/12/2026 |
| Ementa | Emissão de NF-e por contribuinte exclusivo do IBS/CBS, sem inscrição estadual, e validações cadastrais no CCC e na LCC-RFB |
| Série | Nota Técnica do projeto NF-e/NFC-e |

## 1. Em linguagem simples

Quem é contribuinte só de IBS/CBS, sem inscrição estadual de ICMS, passa a poder emitir NF-e sem informar IE, com autorização centralizada. Ao mesmo tempo, a NT cria conferências cadastrais que alcançam todo emissor: CNPJ ativo e CRT compatível com o cadastro da Receita.

## 2. O que determina (detalhado)

- Contribuinte exclusivo: sem `emit/IE`, CNPJ ativo e sem IE habilitada na UF. CNPJ obrigatório, `IEST` proibida, NFC-e vedada a esse perfil até 2033, CFOP restrito à tabela `indExcIBSCBS`, grupo IBS/CBS obrigatório em todos os itens e ICMS em regra proibido, com exceções.
- V1.12, produção em 18/01/2027: ICMS permitido na importação, ICMSUFDest não exigido e permitido na devolução, consultas cadastrais só por CNPJ e orientação de autorizador para contribuintes do Rio Grande do Sul — aparente tensão com a regra de SVRS registrada como lacuna.
- Validações gerais: CNPJ do emitente, destinatário e locais de retirada/entrega na LCC-RFB e CRT da nota compatível com o regime cadastrado, rejeição 180.

## 3. Quem é afetado

Contribuintes exclusivos de IBS/CBS e, pelas validações cadastrais, todos os emissores, inclusive Simples com IE, ERPs e hubs de marketplace.

## 4. Vigência e prazos

- Validações principais em produção desde 16/11/2026, sem adiamento para 14/12/2026.
- V1.12: homologação até 11/01/2027, produção em 18/01/2027.
- Obrigação de NF-e do sujeito passivo IBS/CBS não contribuinte do ICMS desde 01/12/2026, pelo Ato Conjunto nº 4/2026. Cobrança de IBS/CBS só em 01/03/2027.

## 5. O que NÃO muda

Não transforma lojista do Simples com IE em contribuinte exclusivo, não cria destaque novo para o Simples puro antes de 01/03/2027 e não trata da NFS-e.

## 6. Relação com outros atos

Aprovada pelos Atos Técnicos Conjuntos nº 1 (v1.00) e 10 (v1.11); ato aprovador da v1.12 não localizado até 25/12/2026.

## 7. Checklist prático de estudo

1. CRT do emissor confere com o cadastro da Receita, para não cair na rejeição 180?
2. CNPJ de destinatário e locais de retirada/entrega ativos e cadastrados?
3. Não omitir IE de quem a tem para usar o caminho do contribuinte exclusivo.

## 8. Efeito para empresa do Simples Nacional

Indireto, mas imediato: cadastro desatualizado de CRT ou CNPJ pode rejeitar a nota do marketplace desde novembro de 2026. O perfil exclusivo não é o do lojista do Simples com IE.

## 9. Fontes oficiais

- Lista de Notas Técnicas do Portal da NF-e: https://www.nfe.fazenda.gov.br/portal/listaConteudo.aspx?tipoConteudo=04BIflQt1aY=
- PDF da v1.12 no Portal da NF-e: https://www.nfe.fazenda.gov.br/portal/exibirArquivo.aspx?conteudo=nr7t7tVofDY=
- Atos Técnicos Conjuntos no CGIBS: https://www.cgibs.gov.br/atos-tecnicos-conjuntos
