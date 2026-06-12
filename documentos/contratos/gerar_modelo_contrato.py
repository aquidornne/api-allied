#!/usr/bin/env python3
"""Gera o modelo de contrato de reserva com layout e marca Verde SL."""

from __future__ import annotations

from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor
from weasyprint import HTML

BASE_DIR = Path(__file__).resolve().parent
HTML_TEMPLATE = BASE_DIR / 'contrato_reserva_modelo.html'
LOGO_PATH = BASE_DIR / 'assets' / 'logo_verde_sl.jpg'
DOCX_OUTPUT = BASE_DIR / 'contrato_reserva_modelo.docx'
PDF_OUTPUT = BASE_DIR / 'contrato_reserva_modelo.pdf'

GRAY = RGBColor(0x33, 0x33, 0x33)
LIGHT_GRAY = RGBColor(0x88, 0x88, 0x88)


def generate_pdf() -> None:
    HTML(filename=str(HTML_TEMPLATE), base_url=str(BASE_DIR)).write_pdf(str(PDF_OUTPUT))


def _set_paragraph_border_left(paragraph, color: str = 'D4D4D4', size: int = 12) -> None:
    p_pr = paragraph._p.get_or_add_pPr()
    p_bdr = OxmlElement('w:pBdr')
    left = OxmlElement('w:left')
    left.set(qn('w:val'), 'single')
    left.set(qn('w:sz'), str(size))
    left.set(qn('w:space'), '12')
    left.set(qn('w:color'), color)
    p_bdr.append(left)
    p_pr.append(p_bdr)


def _add_run(paragraph, text: str, *, bold: bool = False, size: int = 11, color: RGBColor = GRAY) -> None:
    run = paragraph.add_run(text)
    run.bold = bold
    run.font.size = Pt(size)
    run.font.color.rgb = color
    run.font.name = 'Arial'


def _add_body(doc: Document, text: str) -> None:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.space_after = Pt(8)
    _add_run(p, text)


def _add_clause_title(doc: Document, text: str) -> None:
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(14)
    p.paragraph_format.space_after = Pt(6)
    _add_run(p, text, bold=True)
    border = doc.add_paragraph()
    border.paragraph_format.space_after = Pt(10)
    _set_paragraph_border_left(border, color='FFFFFF', size=1)
    bottom = doc.add_paragraph()
    bottom.paragraph_format.space_after = Pt(10)
    p_pr = bottom._p.get_or_add_pPr()
    p_bdr = OxmlElement('w:pBdr')
    bottom_border = OxmlElement('w:bottom')
    bottom_border.set(qn('w:val'), 'single')
    bottom_border.set(qn('w:sz'), '4')
    bottom_border.set(qn('w:space'), '1')
    bottom_border.set(qn('w:color'), 'D4D4D4')
    p_bdr.append(bottom_border)
    p_pr.append(p_bdr)


def generate_docx() -> None:
    doc = Document()
    section = doc.sections[0]
    section.top_margin = Inches(0.8)
    section.bottom_margin = Inches(0.8)
    section.left_margin = Inches(0.9)
    section.right_margin = Inches(0.9)

    header_table = doc.add_table(rows=1, cols=2)
    header_table.autofit = False
    header_table.columns[0].width = Inches(3.4)
    header_table.columns[1].width = Inches(3.0)
    left_cell = header_table.cell(0, 0)
    right_cell = header_table.cell(0, 1)
    left_cell.paragraphs[0].add_run().add_picture(str(LOGO_PATH), width=Inches(2.3))
    right = right_cell.paragraphs[0]
    right.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    run = right.add_run('VERDE SL\n')
    run.bold = True
    run.font.size = Pt(11)
    run.font.color.rgb = GRAY
    run = right.add_run('Sistema de Gestão para Loteamentos\ncomercial@verdesl.com.br')
    run.font.size = Pt(9.5)
    run.font.color.rgb = RGBColor(0x44, 0x44, 0x44)

    line = doc.add_paragraph()
    p_pr = line._p.get_or_add_pPr()
    p_bdr = OxmlElement('w:pBdr')
    bottom_border = OxmlElement('w:bottom')
    bottom_border.set(qn('w:val'), 'single')
    bottom_border.set(qn('w:sz'), '4')
    bottom_border.set(qn('w:space'), '1')
    bottom_border.set(qn('w:color'), 'D4D4D4')
    p_bdr.append(bottom_border)
    p_pr.append(p_bdr)
    line.paragraph_format.space_after = Pt(18)

    title = doc.add_paragraph()
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = title.add_run('CONTRATO DE PRESTAÇÃO DE SERVIÇOS\nDE SOFTWARE COMO SERVIÇO')
    run.bold = True
    run.font.size = Pt(13)
    run.font.color.rgb = GRAY
    title.paragraph_format.space_after = Pt(16)

    _add_body(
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

    parties = doc.add_paragraph()
    parties.paragraph_format.left_indent = Inches(0.15)
    parties.paragraph_format.space_after = Pt(4)
    _set_paragraph_border_left(parties)
    _add_run(parties, 'CONTRATADA: QUIDORNNE SISTEMAS\n', bold=True)
    _add_run(parties, 'CNPJ: 26.912.300/0001-30\n')
    _add_run(parties, 'Endereço: R SARGENTO MANUEL RODRIGUES, 706, CABUIS, NILÓPOLIS - RJ, CEP 26.545-787\n')
    _add_run(parties, 'E-mail: comercial@verdesl.com.br\n\n')
    _add_run(parties, 'CONTRATANTE: [RAZÃO SOCIAL DA CONTRATANTE]\n', bold=True)
    _add_run(parties, 'CNPJ: [CNPJ DA CONTRATANTE]\n')
    _add_run(parties, 'Endereço: [ENDEREÇO COMPLETO DA CONTRATANTE]\n')
    _add_run(parties, 'E-mail: [E-MAIL DA CONTRATANTE]\n')
    _add_run(parties, 'Telefone: [TELEFONE DA CONTRATANTE]')

    clauses = [
        (
            'CLÁUSULA 1ª - DO OBJETO',
            'O presente contrato tem por objeto a prestação de serviços de acesso e utilização do '
            'sistema "Verde SL", com suporte, atualizações e manutenção. Abrange [NÚMERO DE '
            'EMPREENDIMENTOS] empreendimento(s), com limite de [LIMITE TOTAL DE LOTES] lotes ativos, '
            'franquia de [FRANQUIA DE MENSAGENS] mensagens WhatsApp e valor excedente de R$ '
            '[VALOR POR MENSAGEM EXCEDENTE] por mensagem.',
        ),
        (
            'CLÁUSULA 2ª - DO PRAZO E RENOVAÇÃO',
            'Vigência inicial de 1 (um) ano a partir da ativação do sistema, com renovação automática '
            'por períodos sucessivos de 1 (um) ano, salvo denúncia com 30 (trinta) dias de antecedência.',
        ),
        (
            'CLÁUSULA 3ª - DOS VALORES E FORMA DE PAGAMENTO',
            'Setup: R$ [VALOR DO SETUP]. Mensalidade: R$ [VALOR DA MENSALIDADE]. Plano anual '
            'opcional: R$ [VALOR DO PLANO ANUAL]. Reajuste anual pelo IGP-M.',
        ),
        (
            'CLÁUSULA 4ª - DA IMPLEMENTAÇÃO E CONFIGURAÇÃO INICIAL',
            'Implementação em até [PRAZO DE IMPLEMENTAÇÃO] dias úteis após assinatura, pagamento '
            'do setup e entrega do material necessário.',
        ),
        (
            'CLÁUSULA 13ª - DO FORO',
            'Foro da comarca de [CIDADE/UF DO FORO].',
        ),
        (
            'CLÁUSULA 14ª - DAS DISPOSIÇÕES GERAIS',
            'Este contrato representa o acordo integral entre as partes.',
        ),
    ]

    for title_text, body_text in clauses:
        _add_clause_title(doc, title_text)
        _add_body(doc, body_text)

    _add_body(
        doc,
        'E, por estarem assim justos e contratados, as partes assinam o presente instrumento em 2 '
        '(duas) vias de igual teor e forma.',
    )
    date = doc.add_paragraph('[CIDADE], [DATA DA ASSINATURA].')
    date.alignment = WD_ALIGN_PARAGRAPH.CENTER
    date.paragraph_format.space_before = Pt(16)
    date.paragraph_format.space_after = Pt(24)

    for name, role in [
        ('QUIDORNNE SISTEMAS', 'CONTRATADA'),
        ('[RAZÃO SOCIAL DA CONTRATANTE]', 'CNPJ: [CNPJ DA CONTRATANTE]\nCONTRATANTE'),
    ]:
        block = doc.add_paragraph()
        block.alignment = WD_ALIGN_PARAGRAPH.CENTER
        block.paragraph_format.space_before = Pt(18)
        _add_run(block, '______________________________\n', size=10)
        _add_run(block, f'{name}\n', bold=True)
        _add_run(block, role, size=10)

    footer_line = doc.add_paragraph()
    p_pr = footer_line._p.get_or_add_pPr()
    p_bdr = OxmlElement('w:pBdr')
    top_border = OxmlElement('w:top')
    top_border.set(qn('w:val'), 'single')
    top_border.set(qn('w:sz'), '4')
    top_border.set(qn('w:space'), '1')
    top_border.set(qn('w:color'), 'D4D4D4')
    p_bdr.append(top_border)
    p_pr.append(p_bdr)
    footer_line.paragraph_format.space_before = Pt(24)
    footer_line.paragraph_format.space_after = Pt(8)

    brand = doc.add_paragraph()
    brand.alignment = WD_ALIGN_PARAGRAPH.CENTER
    _add_run(brand, 'Verde SL - Sistema de Gestão para Loteamentos', bold=True, size=10)
    contact = doc.add_paragraph()
    contact.alignment = WD_ALIGN_PARAGRAPH.CENTER
    _add_run(contact, 'comercial@verdesl.com.br | www.verdesl.com.br', size=9.5, color=RGBColor(0x55, 0x55, 0x55))
    note = doc.add_paragraph()
    note.alignment = WD_ALIGN_PARAGRAPH.CENTER
    _add_run(note, 'Este documento é um modelo genérico para fins comerciais.', size=8.5, color=LIGHT_GRAY)

    doc.save(DOCX_OUTPUT)


def main() -> None:
    generate_pdf()
    generate_docx()
    print(f'PDF gerado em: {PDF_OUTPUT}')
    print(f'DOCX gerado em: {DOCX_OUTPUT}')


if __name__ == '__main__':
    main()
