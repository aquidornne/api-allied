#!/usr/bin/env python3
"""Gera o modelo de contrato de reserva com dados genéricos."""

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Pt


def add_heading(doc: Document, text: str) -> None:
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.bold = True
    run.font.size = Pt(12)
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER


def add_clause_title(doc: Document, text: str) -> None:
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.bold = True
    run.font.size = Pt(11)


def add_body(doc: Document, text: str) -> None:
    p = doc.add_paragraph(text)
    p.paragraph_format.space_after = Pt(6)
    for run in p.runs:
        run.font.size = Pt(11)


def build_document() -> Document:
    doc = Document()

    add_heading(doc, "VERDE SL")
    add_heading(doc, "Sistema de Gestão para Loteamentos")
    doc.add_paragraph("comercial@verdesl.com.br").alignment = WD_ALIGN_PARAGRAPH.CENTER
    doc.add_paragraph()

    add_heading(doc, "CONTRATO DE PRESTAÇÃO DE SERVIÇOS")
    add_heading(doc, "DE SOFTWARE COMO SERVIÇO")
    doc.add_paragraph()

    add_body(
        doc,
        'Pelo presente instrumento particular de CONTRATO DE PRESTAÇÃO DE SERVIÇOS DE '
        'SOFTWARE COMO SERVIÇO, de um lado, QUIDORNNE SISTEMAS, pessoa jurídica de direito '
        'privado, inscrita no CNPJ sob o nº 26.912.300/0001-30, com sede na R SARGENTO MANUEL '
        'RODRIGUES, 706, CABUIS, NILÓPOLIS - RJ, CEP 26.545-787, doravante denominada '
        'CONTRATADA, e, de outro lado, [RAZÃO SOCIAL DA CONTRATANTE], pessoa jurídica de '
        'direito privado, inscrita no CNPJ sob o nº [CNPJ DA CONTRATANTE], com sede em '
        '[ENDEREÇO COMPLETO DA CONTRATANTE], representada neste ato por seu representante '
        'legal devidamente habilitado, doravante denominada CONTRATANTE, têm entre si justo e '
        'contratado o seguinte:',
    )

    add_body(doc, 'CONTRATADA: QUIDORNNE SISTEMAS')
    add_body(doc, 'CNPJ: 26.912.300/0001-30')
    add_body(doc, 'Endereço: R SARGENTO MANUEL RODRIGUES, 706, CABUIS, NILÓPOLIS - RJ, CEP 26.545-787')
    add_body(doc, 'E-mail: comercial@verdesl.com.br')
    doc.add_paragraph()

    add_body(doc, 'CONTRATANTE: [RAZÃO SOCIAL DA CONTRATANTE]')
    add_body(doc, 'CNPJ: [CNPJ DA CONTRATANTE]')
    add_body(doc, 'Endereço: [ENDEREÇO COMPLETO DA CONTRATANTE]')
    add_body(doc, 'E-mail: [E-MAIL DA CONTRATANTE]')
    add_body(doc, 'Telefone: [TELEFONE DA CONTRATANTE]')
    doc.add_paragraph()

    add_clause_title(doc, 'CLÁUSULA 1ª - DO OBJETO')
    add_body(
        doc,
        'O presente contrato tem por objeto a prestação de serviços de acesso e utilização do '
        'sistema de gestão para loteamentos denominado "Verde SL", disponibilizado na modalidade '
        'Software como Serviço, incluindo todas as funcionalidades, módulos e recursos '
        'disponíveis na plataforma, bem como suporte técnico especializado, atualizações, '
        'melhorias e manutenção do sistema.',
    )
    add_body(
        doc,
        'O sistema contempla funcionalidades relacionadas à gestão de empreendimentos '
        'imobiliários, incluindo, mas não se limitando a: gestão de lotes, controle de vendas, '
        'gestão financeira, cobrança automatizada, geração de documentos, relatórios gerenciais, '
        'portal do cliente e demais recursos disponibilizados pela plataforma.',
    )
    add_body(
        doc,
        'O presente contrato abrange a gestão de [NÚMERO DE EMPREENDIMENTOS] empreendimento(s) '
        'operado(s) pela CONTRATANTE, configurado(s) de forma independente no sistema, com '
        'cadastro, financeiro, cobrança e relatórios próprios, permitindo gestão unificada ou '
        'separada conforme a operação do cliente:',
    )
    add_body(doc, '• Empreendimento 1: [QUANTIDADE] lotes;')
    add_body(doc, '• Empreendimento 2: [QUANTIDADE] lotes;')
    add_body(
        doc,
        '(Incluir quantos empreendimentos forem necessários, conforme acordado entre as partes.)',
    )
    add_body(
        doc,
        'O presente contrato limita-se ao gerenciamento de até [LIMITE TOTAL DE LOTES] lotes '
        'ativos, no conjunto dos empreendimentos contratados. Os nomes comerciais definitivos de '
        'cada loteamento serão confirmados no processo de implementação.',
    )
    add_body(
        doc,
        'Está incluída no presente contrato a integração do sistema com WhatsApp Business API, '
        'com franquia mensal de [FRANQUIA DE MENSAGENS] mensagens incluídas na mensalidade. '
        'Mensagens excedentes à franquia serão cobradas ao valor de R$ [VALOR POR MENSAGEM '
        'EXCEDENTE] por mensagem.',
    )
    add_body(
        doc,
        'Está igualmente incluída a integração bancária (CNAB ou API, conforme banco definido '
        'pela CONTRATANTE), régua de cobrança multicanal (e-mail, WhatsApp e SMS), portal do '
        'cliente, contratos, propostas e relatórios financeiros.',
    )
    add_body(
        doc,
        'A CONTRATADA se compromete a disponibilizar o sistema com configurações específicas '
        'conforme as necessidades dos empreendimentos da CONTRATANTE, incluindo customizações de '
        'regras de negócio — desde que não afetem o sistema estruturalmente e sejam acordadas '
        'entre as partes quanto à viabilidade e prazo.',
    )
    add_body(
        doc,
        'Caso haja inclusão de novo empreendimento ou ampliação do limite de lotes além do '
        'previsto neste contrato, deverá ser celebrado novo acordo entre as partes.',
    )

    add_clause_title(doc, 'CLÁUSULA 2ª - DO PRAZO E RENOVAÇÃO')
    add_body(
        doc,
        'O presente contrato terá vigência inicial de 1 (um) ano, contado a partir da data de '
        'conclusão das configurações iniciais e ativação do sistema para utilização real pela '
        'CONTRATANTE, renovando-se automaticamente por períodos sucessivos de 1 (um) ano, salvo '
        'denúncia expressa de qualquer das partes, mediante comunicação escrita com antecedência '
        'mínima de 30 (trinta) dias do término do período vigente.',
    )
    add_body(
        doc,
        'A renovação automática ocorrerá mediante o pagamento da mensalidade correspondente ao '
        'período seguinte, mantendo-se todas as cláusulas e condições do presente contrato, '
        'exceto se houver alteração expressa e acordada entre as partes.',
    )
    add_body(
        doc,
        'Caso nenhuma das partes manifeste interesse em não renovar o contrato, o mesmo será '
        'automaticamente renovado nas mesmas condições, sendo que os valores poderão ser '
        'reajustados conforme previsto na Cláusula 3ª.',
    )
    add_body(
        doc,
        'Os empreendimentos poderão entrar em operação de forma sequencial ou simultânea, '
        'conforme disponibilidade dos documentos e definição do banco para integração, sem '
        'prejuízo da vigência contratual.',
    )

    add_clause_title(doc, 'CLÁUSULA 3ª - DOS VALORES E FORMA DE PAGAMENTO')
    add_body(
        doc,
        '3.1. Taxa de configuração inicial (setup): A CONTRATANTE pagará à CONTRATADA o valor '
        'único de R$ [VALOR DO SETUP] referente à configuração inicial do sistema para os '
        'empreendimentos contratados. O pagamento será efetuado integralmente via PIX no ato da '
        'assinatura do presente contrato, sendo condição indispensável para o início da '
        'implementação.',
    )
    add_body(
        doc,
        '3.2. Mensalidade: Pela prestação dos serviços objeto deste contrato, a CONTRATANTE '
        'pagará à CONTRATADA o valor mensal único de R$ [VALOR DA MENSALIDADE], devido a cada '
        'mês de vigência do contrato, abrangendo os empreendimentos contratados.',
    )
    add_body(
        doc,
        '3.3. Início da cobrança da mensalidade: O pagamento da mensalidade terá início somente '
        'após a conclusão das configurações iniciais e ativação do sistema para utilização real '
        'pela CONTRATANTE. A primeira parcela será cobrada em até 5 (cinco) dias úteis após a '
        'data de ativação, e as demais parcelas sempre na mesma data do mês correspondente ao '
        'vencimento da primeira mensalidade.',
    )
    add_body(
        doc,
        '3.4. O pagamento das mensalidades será efetuado mediante boleto bancário, que será '
        'enviado pela CONTRATADA com antecedência mínima de 5 (cinco) dias úteis do vencimento.',
    )
    add_body(
        doc,
        '3.5. Pagamento anual (opcional): A CONTRATANTE poderá optar, a qualquer tempo, pelo '
        'pagamento anual antecipado no valor de R$ [VALOR DO PLANO ANUAL], equivalente a '
        '[QUANTIDADE DE MESES DO PLANO ANUAL] mensalidades (desconto de [QUANTIDADE DE MESES DE '
        'DESCONTO] mensalidades, ou [PERCENTUAL DE DESCONTO]% sobre o valor de 12 meses), em '
        'substituição à cobrança mensal de R$ [VALOR DA MENSALIDADE] pelo período de 12 (doze) '
        'meses subsequentes à data do pagamento.',
    )
    add_body(
        doc,
        '3.6. Os valores da mensalidade poderão ser reajustados anualmente, a partir do '
        'primeiro mês de vigência do contrato, pelo índice IGP-M (Índice Geral de Preços do '
        'Mercado) ou, na sua ausência, por outro índice oficial que o substitua, ou ainda por '
        'percentual acordado entre as partes.',
    )
    add_body(
        doc,
        '3.7. Em caso de atraso no pagamento superior a 5 (cinco) dias do vencimento, a '
        'CONTRATADA poderá suspender o acesso ao sistema, mediante comunicação prévia de 48 '
        '(quarenta e oito) horas, sem prejuízo da cobrança de multa moratória de 2% (dois por '
        'cento) sobre o valor em atraso e juros de mora de 1% (um por cento) ao mês, calculados '
        'pro rata die.',
    )

    add_clause_title(doc, 'CLÁUSULA 4ª - DA IMPLEMENTAÇÃO E CONFIGURAÇÃO INICIAL')
    add_body(
        doc,
        'A CONTRATADA se compromete a realizar a implementação e configuração inicial do sistema '
        'para os empreendimentos contratados no prazo de até [PRAZO DE IMPLEMENTAÇÃO] dias úteis, '
        'contados exclusivamente a partir do cumprimento simultâneo das seguintes condições pela '
        'CONTRATANTE:',
    )
    add_body(doc, '• Assinatura do presente contrato por ambas as partes;')
    add_body(doc, '• Pagamento integral da taxa de configuração inicial (setup) via PIX;')
    add_body(
        doc,
        '• Fornecimento integral do material necessário para integração do sistema (informações, '
        'documentos, dados e demais insumos solicitados pela CONTRATADA).',
    )
    add_body(
        doc,
        'O prazo de implementação somente terá início quando todas as condições acima forem '
        'atendidas. A ausência ou atraso no cumprimento de qualquer uma delas implicará o não '
        'início ou a prorrogação do prazo de implementação em igual período.',
    )
    add_body(
        doc,
        'A configuração inicial inclui, para cada empreendimento contratado: criação e '
        'configuração no sistema, parametrização financeira (regras de juros, multa e correção '
        'monetária), integração bancária (CNAB ou API, conforme banco escolhido), carga inicial '
        'de lotes e precificação, configuração de régua de cobrança e portal do cliente, '
        'integração com WhatsApp Business, criação de mapas interativos, configuração de '
        'templates e treinamento da equipe.',
    )
    add_body(
        doc,
        'A CONTRATANTE se compromete a fornecer todas as informações, documentos e dados '
        'necessários para a implementação no prazo acordado, sob pena de prorrogação do prazo de '
        'implementação proporcional ao atraso.',
    )

    add_clause_title(doc, 'CLÁUSULA 5ª - DAS OBRIGAÇÕES DA CONTRATADA')
    add_body(doc, 'Constituem obrigações da CONTRATADA, sem prejuízo de outras previstas neste contrato:')
    obligations_contractor = [
        'Manter o sistema disponível e acessível 24 (vinte e quatro) horas por dia, 7 (sete) dias por semana, exceto em casos de manutenção programada, que será comunicada com antecedência mínima de 48 (quarenta e oito) horas;',
        'Fornecer suporte técnico especializado para resolução de dúvidas e problemas relacionados ao uso do sistema;',
        'Manter a confidencialidade de todos os dados e informações da CONTRATANTE;',
        'Fornecer atualizações, melhorias e correções do sistema sem custo adicional;',
        'Garantir a segurança dos dados, utilizando tecnologias adequadas de proteção e criptografia;',
        'Fornecer treinamento inicial da equipe da CONTRATANTE no uso do sistema;',
        'Manter logs e registros de todas as operações realizadas no sistema para fins de auditoria.',
    ]
    for item in obligations_contractor:
        add_body(doc, f'• {item}')

    add_clause_title(doc, 'CLÁUSULA 6ª - DAS OBRIGAÇÕES DA CONTRATANTE')
    add_body(doc, 'Constituem obrigações da CONTRATANTE, sem prejuízo de outras previstas neste contrato:')
    obligations_client = [
        'Efetuar o pagamento da taxa de configuração inicial (setup) via PIX no ato da assinatura e das mensalidades em dia, conforme estabelecido na Cláusula 3ª;',
        'Fornecer todas as informações, documentos, dados e material necessário para a implementação e funcionamento do sistema;',
        'Utilizar o sistema de forma adequada, conforme as instruções fornecidas pela CONTRATADA;',
        'Manter a confidencialidade de suas credenciais de acesso (login e senha);',
        'Responsabilizar-se pelo uso adequado do sistema por seus funcionários e terceiros autorizados;',
        'Comunicar imediatamente à CONTRATADA qualquer problema, falha ou inconsistência identificada no sistema;',
        'Não realizar tentativas de acesso não autorizado, modificação ou interferência no sistema;',
        'Garantir que os dados fornecidos sejam verdadeiros, completos e atualizados.',
    ]
    for item in obligations_client:
        add_body(doc, f'• {item}')

    add_clause_title(doc, 'CLÁUSULA 7ª - DA RESPONSABILIDADE E PROTEÇÃO CONTRA ERROS DO USUÁRIO')
    add_body(
        doc,
        '7.1. A CONTRATADA não se responsabiliza por erros, inconsistências ou prejuízos '
        'decorrentes de uso inadequado do sistema pela CONTRATANTE, seus funcionários ou terceiros '
        'autorizados, incluindo, mas não se limitando a:',
    )
    user_error_items = [
        'Inserção incorreta de dados, informações ou valores;',
        'Manipulação indevida de funcionalidades ou configurações do sistema;',
        'Uso do sistema de forma diversa das instruções fornecidas ou do treinamento realizado;',
        'Falhas na interpretação de relatórios, indicadores ou informações geradas pelo sistema;',
        'Decisões tomadas com base em informações incorretas inseridas pela CONTRATANTE;',
        'Perda de dados decorrente de exclusão acidental ou intencional realizada pela CONTRATANTE;',
        'Uso de credenciais de acesso por pessoas não autorizadas ou compartilhamento indevido de senhas;',
        'Falhas decorrentes de integração com sistemas de terceiros quando a configuração ou parametrização tenha sido realizada pela CONTRATANTE ou sob sua orientação.',
    ]
    for item in user_error_items:
        add_body(doc, f'• {item}')
    add_body(
        doc,
        '7.2. A CONTRATADA se compromete a fornecer orientações, documentação e treinamento '
        'adequados para o uso correto do sistema, porém a responsabilidade pelo uso adequado e '
        'pela veracidade dos dados inseridos é exclusiva da CONTRATANTE.',
    )
    add_body(
        doc,
        '7.3. Em caso de erro identificado pela CONTRATANTE decorrente de uso inadequado, a '
        'CONTRATADA poderá prestar serviços de correção ou recuperação de dados, que serão '
        'cobrados separadamente, conforme tabela de serviços adicionais, salvo quando o erro '
        'decorrente de falha técnica comprovada do sistema.',
    )
    add_body(
        doc,
        '7.4. A CONTRATADA não se responsabiliza por decisões comerciais, financeiras ou '
        'operacionais tomadas pela CONTRATANTE com base em informações geradas pelo sistema, '
        'sendo que o sistema é uma ferramenta de apoio à gestão e não substitui a análise crítica '
        'e a tomada de decisão responsável da CONTRATANTE.',
    )

    add_clause_title(doc, 'CLÁUSULA 8ª - DA DISPONIBILIDADE E GARANTIAS')
    add_body(
        doc,
        'A CONTRATADA se compromete a manter o sistema disponível com índice de disponibilidade '
        'mínimo de 99% (noventa e nove por cento) ao mês, calculado sobre o total de horas do '
        'mês, excluindo-se períodos de manutenção programada e comunicada previamente.',
    )
    add_body(
        doc,
        'Em caso de indisponibilidade não programada superior a 4 (quatro) horas consecutivas, '
        'a CONTRATADA se compromete a comunicar imediatamente a CONTRATANTE e tomar todas as '
        'medidas necessárias para restabelecer o serviço no menor prazo possível.',
    )
    add_body(
        doc,
        'A CONTRATADA garante que o sistema possui cobertura de testes automatizados e '
        'funcionalidades estáveis, porém não se responsabiliza por falhas decorrentes de fatores '
        'externos, como falhas de infraestrutura de internet, ataques cibernéticos, ou casos '
        'fortuitos e de força maior.',
    )

    add_clause_title(doc, 'CLÁUSULA 9ª - DA CONFIDENCIALIDADE')
    add_body(
        doc,
        'As partes se comprometem a manter absoluta confidencialidade sobre todas as informações, '
        'dados, documentos e conhecimentos de qualquer natureza que venham a ter acesso em '
        'decorrência da execução deste contrato, comprometendo-se a não divulgá-los, total ou '
        'parcialmente, a terceiros, sem prévia autorização escrita da parte interessada, mesmo '
        'após o término do contrato.',
    )
    add_body(
        doc,
        'A CONTRATADA se compromete a adotar todas as medidas técnicas e organizacionais '
        'necessárias para proteger os dados da CONTRATANTE, em conformidade com a Lei Geral de '
        'Proteção de Dados (LGPD - Lei nº 13.709/2018).',
    )

    add_clause_title(doc, 'CLÁUSULA 10ª - DA PROPRIEDADE INTELECTUAL')
    add_body(
        doc,
        'O sistema "Verde SL", incluindo seu código-fonte, design, funcionalidades, documentação '
        'e demais elementos, é de propriedade exclusiva da CONTRATADA, sendo vedada à '
        'CONTRATANTE qualquer tentativa de cópia, reprodução, modificação, engenharia reversa ou '
        'uso não autorizado.',
    )
    add_body(
        doc,
        'Os dados inseridos no sistema pela CONTRATANTE são de sua propriedade, sendo garantido '
        'o direito de exportação e portabilidade dos dados, conforme previsto na legislação '
        'aplicável.',
    )

    add_clause_title(doc, 'CLÁUSULA 11ª - DA RESCISÃO')
    add_body(doc, 'O presente contrato poderá ser rescindido:')
    rescission_items = [
        'Por qualquer das partes, mediante comunicação escrita com antecedência mínima de 30 (trinta) dias do término do período vigente, sem multa e sem necessidade de justificativa, desde que não haja pendências financeiras;',
        'Pela CONTRATADA, em caso de inadimplência da CONTRATANTE superior a 30 (trinta) dias, mediante comunicação prévia de 15 (quinze) dias;',
        'Por qualquer das partes, em caso de descumprimento grave de cláusulas contratuais, mediante comunicação escrita, após prazo de 15 (quinze) dias para regularização, sem prejuízo de indenização por perdas e danos;',
        'Por qualquer das partes, em caso de falência, concordata, dissolução ou extinção da outra parte.',
    ]
    for item in rescission_items:
        add_body(doc, f'• {item}')
    add_body(
        doc,
        'Não haverá multa ou penalidade pela rescisão antecipada, desde que observada a '
        'comunicação com antecedência mínima de 30 (trinta) dias e a inexistência de pendências '
        'financeiras.',
    )
    add_body(
        doc,
        'Em caso de rescisão, a CONTRATADA se compromete a disponibilizar os dados da '
        'CONTRATANTE em formato exportável por período de 30 (trinta) dias após a rescisão, após '
        'o qual os dados poderão ser excluídos definitivamente.',
    )

    add_clause_title(doc, 'CLÁUSULA 12ª - DAS ALTERAÇÕES CONTRATUAIS')
    add_body(
        doc,
        'As alterações ao presente contrato somente produzirão efeitos se realizadas por escrito '
        'e mediante acordo expresso entre as partes, através de aditivo contratual.',
    )
    add_body(
        doc,
        'A CONTRATADA poderá atualizar funcionalidades, melhorias e recursos do sistema sem '
        'necessidade de alteração contratual, desde que não impliquem em redução de '
        'funcionalidades já disponibilizadas ou alteração de valores sem prévio acordo.',
    )

    add_clause_title(doc, 'CLÁUSULA 13ª - DO FORO')
    add_body(
        doc,
        'Para dirimir quaisquer controvérsias oriundas do presente contrato, as partes elegem o '
        'foro da comarca de [CIDADE/UF DO FORO], renunciando a qualquer outro, por mais '
        'privilegiado que seja.',
    )

    add_clause_title(doc, 'CLÁUSULA 14ª - DAS DISPOSIÇÕES GERAIS')
    add_body(
        doc,
        'Este contrato representa o acordo integral entre as partes, substituindo todos os '
        'entendimentos anteriores, sejam verbais ou escritos, relativos ao objeto aqui tratado.',
    )
    add_body(
        doc,
        'A tolerância de qualquer das partes com o descumprimento de qualquer cláusula deste '
        'contrato não constituirá novação ou renúncia de direitos.',
    )
    add_body(
        doc,
        'Caso qualquer cláusula deste contrato seja considerada inválida ou ineficaz, as demais '
        'cláusulas permanecerão em pleno vigor e efeito.',
    )
    add_body(
        doc,
        'As comunicações entre as partes deverão ser realizadas por escrito, através de e-mail, '
        'carta registrada ou outro meio que comprove o recebimento.',
    )
    doc.add_paragraph()
    add_body(
        doc,
        'E, por estarem assim justos e contratados, as partes assinam o presente instrumento em 2 '
        '(duas) vias de igual teor e forma.',
    )
    doc.add_paragraph()
    add_body(doc, '[CIDADE], [DATA DA ASSINATURA].')
    doc.add_paragraph()
    doc.add_paragraph()
    add_body(doc, '_________________________________________')
    add_body(doc, 'QUIDORNNE SISTEMAS')
    add_body(doc, 'CONTRATADA')
    doc.add_paragraph()
    doc.add_paragraph()
    add_body(doc, '_________________________________________')
    add_body(doc, '[RAZÃO SOCIAL DA CONTRATANTE]')
    add_body(doc, 'CNPJ: [CNPJ DA CONTRATANTE]')
    add_body(doc, 'CONTRATANTE')
    doc.add_paragraph()
    p = doc.add_paragraph('Verde SL - Sistema de Gestão para Loteamentos')
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p = doc.add_paragraph('comercial@verdesl.com.br | www.verdesl.com.br')
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p = doc.add_paragraph('Este documento é um modelo genérico para fins comerciais.')
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER

    return doc


if __name__ == '__main__':
    output = '/workspace/documentos/contratos/contrato_reserva_modelo.docx'
    build_document().save(output)
    print(f'Modelo gerado em: {output}')
