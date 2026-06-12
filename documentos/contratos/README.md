# Modelo de Contrato de Reserva - Verde SL

Este diretório contém o modelo genérico do contrato de prestação de serviços de Software como Serviço (SaaS) do sistema Verde SL.

## Arquivo principal

- `contrato_reserva_modelo.docx` — modelo pronto para envio ao cliente, com placeholders no lugar de dados sensíveis.

## Campos a preencher

Antes de enviar a um cliente, substitua os placeholders abaixo pelos dados reais da proposta:

| Placeholder | Descrição |
|---|---|
| `[RAZÃO SOCIAL DA CONTRATANTE]` | Nome jurídico do cliente |
| `[CNPJ DA CONTRATANTE]` | CNPJ do cliente |
| `[ENDEREÇO COMPLETO DA CONTRATANTE]` | Endereço completo com CEP |
| `[E-MAIL DA CONTRATANTE]` | E-mail de contato |
| `[TELEFONE DA CONTRATANTE]` | Telefone de contato |
| `[NÚMERO DE EMPREENDIMENTOS]` | Quantidade de empreendimentos |
| `[QUANTIDADE]` | Quantidade de lotes por empreendimento |
| `[LIMITE TOTAL DE LOTES]` | Limite total de lotes ativos |
| `[FRANQUIA DE MENSAGENS]` | Franquia mensal de WhatsApp |
| `[VALOR POR MENSAGEM EXCEDENTE]` | Valor por mensagem excedente |
| `[VALOR DO SETUP]` | Taxa de configuração inicial |
| `[VALOR DA MENSALIDADE]` | Valor mensal |
| `[VALOR DO PLANO ANUAL]` | Valor do plano anual opcional |
| `[QUANTIDADE DE MESES DO PLANO ANUAL]` | Meses cobertos no plano anual |
| `[QUANTIDADE DE MESES DE DESCONTO]` | Meses de desconto no plano anual |
| `[PERCENTUAL DE DESCONTO]` | Percentual de desconto no plano anual |
| `[PRAZO DE IMPLEMENTAÇÃO]` | Prazo em dias úteis |
| `[CIDADE/UF DO FORO]` | Comarca eleita para foro |
| `[CIDADE]` | Cidade da assinatura |
| `[DATA DA ASSINATURA]` | Data de assinatura |

## Regenerar o documento

```bash
python3 documentos/contratos/gerar_modelo_contrato.py
```
