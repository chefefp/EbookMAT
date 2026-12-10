import os
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Image, Table, TableStyle, PageBreak, KeepTogether, HRFlowable
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm, mm
from reportlab.pdfgen import canvas

# ==================== DARK THEME CANVAS ====================

def draw_dark_background(canvas_obj, doc_obj):
    """Fundo escuro absoluto (#07090e) desenhado na base de cada página."""
    canvas_obj.saveState()
    canvas_obj.setFillColor(colors.HexColor("#07090e"))
    canvas_obj.rect(0, 0, A4[0], A4[1], fill=1, stroke=0)
    canvas_obj.restoreState()


class NumberedCanvas(canvas.Canvas):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_page_decorations(num_pages)
            super().showPage()
        super().save()

    def draw_page_decorations(self, page_count):
        if self._pageNumber == 1:
            # Primeira página é a capa completa; sem cabeçalhos ou rodapés
            return

        self.saveState()

        # Linha divisória superior (Header)
        self.setStrokeColor(colors.HexColor("#1e293b"))
        self.setLineWidth(0.75)
        self.line(1.5 * cm, A4[1] - 1.35 * cm, A4[0] - 1.5 * cm, A4[1] - 1.35 * cm)

        # Cabeçalho - Título em Esmeralda Neon
        self.setFont("Helvetica-Bold", 8)
        self.setFillColor(colors.HexColor("#10b981"))
        self.drawString(1.5 * cm, A4[1] - 1.15 * cm, "MILLIONAIRE AFFILIATE TRADERS — THE BLACK EDITION")

        # Cabeçalho - Autor em Dourado
        self.setFont("Helvetica", 8)
        self.setFillColor(colors.HexColor("#fbbf24"))
        self.drawRightString(A4[0] - 1.5 * cm, A4[1] - 1.15 * cm, "FP TRADER — Felipe Vieira")

        # Linha divisória inferior (Footer)
        self.line(1.5 * cm, 1.4 * cm, A4[0] - 1.5 * cm, 1.4 * cm)

        # Rodapé - Texto descritivo
        self.setFont("Helvetica", 8)
        self.setFillColor(colors.HexColor("#64748b"))
        self.drawString(1.5 * cm, 0.95 * cm, "Material educativo gratuito • Trading & Afiliados")

        # Rodapé - Número da página
        page_text = f"Página {self._pageNumber} de {page_count}"
        self.setFillColor(colors.HexColor("#94a3b8"))
        self.drawRightString(A4[0] - 1.5 * cm, 0.95 * cm, page_text)

        self.restoreState()


def build_pdf():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    pdf_filename = os.path.join(base_dir, "Millionaire_Affiliate_Traders_FP_Trader.pdf")
    cover_image_path = os.path.join(base_dir, "capa_black_edition.jpg")
    if not os.path.exists(cover_image_path):
        cover_image_path = os.path.join(base_dir, "capa_ebook.jpg")
    if not os.path.exists(cover_image_path):
        cover_image_path = os.path.join(
            os.path.dirname(base_dir), "media_library", "image", "capa_ebook.jpg"
        )
    author_photo_path = os.path.join(base_dir, "FP_TRADER.jpeg")

    doc = SimpleDocTemplate(
        pdf_filename,
        pagesize=A4,
        leftMargin=1.5 * cm,
        rightMargin=1.5 * cm,
        topMargin=1.8 * cm,
        bottomMargin=1.8 * cm,
    )

    styles = getSampleStyleSheet()

    # ==================== PALETA DE CORES TEMA ESCURO ====================
    bg_surface = colors.HexColor("#0d1527")      # Fundo de cards/tabelas (Navy/Slate profundo)
    bg_elevated = colors.HexColor("#111c33")     # Linhas alternadas de tabelas
    border_slate = colors.HexColor("#1e293b")    # Bordas e grids elegantes
    
    accent_emerald = colors.HexColor("#00e676")  # Verde Neon vibrante
    accent_green = colors.HexColor("#10b981")    # Esmeralda moderna
    accent_gold = colors.HexColor("#fbbf24")     # Dourado âmbar luxuoso
    accent_cyan = colors.HexColor("#38bdf8")     # Ciano brilhante para links e destaques
    
    text_white = colors.HexColor("#ffffff")      # Branco puro para títulos
    text_body = colors.HexColor("#e2e8f0")       # Slate 200 de alto contraste e leitura suave
    text_bullets = colors.HexColor("#cbd5e1")    # Slate 300 para listas
    text_muted = colors.HexColor("#94a3b8")      # Slate 400
    
    # Cores de caixas de destaque
    dica_bg = colors.HexColor("#062419")         # Fundo verde floresta escuro
    dica_border = colors.HexColor("#059669")     # Borda esmeralda
    dica_text = colors.HexColor("#d1fae5")       # Texto menta claro
    
    alerta_bg = colors.HexColor("#260b0b")       # Fundo vermelho vinho escuro
    alerta_border = colors.HexColor("#dc2626")   # Borda vermelha
    alerta_text = colors.HexColor("#fca5a5")     # Texto coral suave
    
    table_header_bg = colors.HexColor("#064e3b") # Fundo de cabeçalho de tabela

    # ==================== ESTILOS TIPOGRÁFICOS ====================
    title_style = ParagraphStyle(
        'DocTitleDark',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=21,
        leading=25,
        textColor=text_white,
        spaceAfter=4
    )

    subtitle_style = ParagraphStyle(
        'DocSubtitleDark',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=11,
        leading=15,
        textColor=accent_gold,
        spaceAfter=12
    )

    h1_style = ParagraphStyle(
        'ChapterH1Dark',
        parent=styles['Heading1'],
        fontName='Helvetica-Bold',
        fontSize=15,
        leading=19,
        textColor=text_white,
        spaceBefore=12,
        spaceAfter=6,
        keepWithNext=True
    )

    h2_style = ParagraphStyle(
        'SectionH2Dark',
        parent=styles['Heading2'],
        fontName='Helvetica-Bold',
        fontSize=11.5,
        leading=15.5,
        textColor=accent_green,
        spaceBefore=9,
        spaceAfter=5,
        keepWithNext=True
    )

    body_style = ParagraphStyle(
        'BodyDark',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9.5,
        leading=14.5,
        textColor=text_body,
        spaceAfter=7
    )

    bullet_style = ParagraphStyle(
        'BulletDark',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9.2,
        leading=13.5,
        textColor=text_bullets,
        leftIndent=12,
        firstLineIndent=-8,
        spaceAfter=3.5
    )

    link_style = ParagraphStyle(
        'LinkTextDark',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=8.8,
        leading=12.5,
        textColor=accent_cyan
    )

    table_header_style = ParagraphStyle(
        'TableHeaderDark',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=9,
        leading=13,
        textColor=text_white
    )

    table_cell_style = ParagraphStyle(
        'TableCellDark',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8.8,
        leading=12.5,
        textColor=text_body
    )

    table_gold_style = ParagraphStyle(
        'TableGoldDark',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=8.8,
        leading=12.5,
        textColor=accent_gold
    )

    table_green_style = ParagraphStyle(
        'TableGreenDark',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=8.8,
        leading=12.5,
        textColor=accent_green
    )

    table_cyan_style = ParagraphStyle(
        'TableCyanDark',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=8.8,
        leading=12.5,
        textColor=accent_cyan
    )

    callout_text = ParagraphStyle(
        'CalloutRedDark',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8.8,
        leading=13,
        textColor=alerta_text
    )

    callout_green_text = ParagraphStyle(
        'CalloutGreenDark',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8.8,
        leading=13,
        textColor=dica_text
    )

    story = []

    # ==================== PÁGINA 1: CAPA OFICIAL ====================
    if os.path.exists(cover_image_path):
        story.append(Spacer(1, 0.6 * cm))
        story.append(Image(cover_image_path, width=18.0 * cm, height=24.1 * cm))
    else:
        story.append(Spacer(1, 4 * cm))
        story.append(Paragraph("MILLIONAIRE AFFILIATE TRADERS", title_style))
        story.append(Paragraph("FP TRADER — THE BLACK EDITION", subtitle_style))
        story.append(Paragraph("O guia gratuito para começar no mercado de afiliados de corretoras", subtitle_style))
        story.append(Paragraph("FP TRADER — Felipe Vieira", h2_style))

    story.append(PageBreak())

    # ==================== PÁGINA 2: BOAS-VINDAS & SUMÁRIO ====================
    story.append(Paragraph("BOAS-VINDAS", title_style))
    story.append(Paragraph("MILLIONAIRE AFFILIATE TRADERS — FP TRADER, THE BLACK EDITION", subtitle_style))
    story.append(HRFlowable(width="100%", thickness=1.5, color=accent_green, spaceBefore=4, spaceAfter=12))

    story.append(Paragraph("<b>Seja muito bem-vindo ao Millionaire Affiliate Traders!</b>", body_style))
    story.append(Paragraph(
        "Este material foi criteriosamente desenvolvido para você que deseja conhecer o mercado de afiliados "
        "de corretoras e aprender como iniciar sua jornada na divulgação de plataformas globais de trading.",
        body_style
    ))
    story.append(Paragraph(
        "Aqui você encontrará informações introdutórias fundamentais sobre <b>opções binárias, criptomoedas e Forex</b>, "
        "além de links diretos para os principais programas de afiliados mundiais e orientações práticas para "
        "começar a construir sua própria rede de indicações e subafiliados.",
        body_style
    ))
    story.append(Paragraph(
        "Meu objetivo é compartilhar conhecimento, facilitar seu acesso aos programas oficiais e ajudar você a "
        "compreender os primeiros passos desse ecossistema.",
        body_style
    ))

    # Box Pergunta R$ 20.000 — pergunta, sem garantia de rendimento
    pergunta_data = [[
        Paragraph("<b>É possível ganhar mais de R$ 20.000 por semana acompanhando traders, sem saber operar ou analisar gráficos?</b><br/><br/>Esta é uma <b>pergunta</b>, não uma promessa, não uma estimativa e não um resultado verificado. Não há garantia de rendimento. Resultados de investimento e comissões de afiliados são coisas diferentes e não devem ser misturadas: o que alguém pode ganhar como afiliado depende de indicações e das regras de cada programa; o que alguém pode ganhar (ou perder) operando depende do mercado, do risco e das decisões de cada um. Este material não apresenta depoimentos nem evidências de que R$ 20.000 por semana seja um resultado alcançável ou representativo.", callout_green_text)
    ]]
    pergunta_table = Table(pergunta_data, colWidths=[18 * cm])
    pergunta_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), dica_bg),
        ('BOX', (0,0), (-1,-1), 1, dica_border),
        ('LEFTPADDING', (0,0), (-1,-1), 12),
        ('RIGHTPADDING', (0,0), (-1,-1), 12),
        ('TOPPADDING', (0,0), (-1,-1), 7),
        ('BOTTOMPADDING', (0,0), (-1,-1), 7),
    ]))
    story.append(pergunta_table)
    story.append(Spacer(1, 10))

    # Box Dica de Ouro
    dica_data = [[
        Paragraph("💡 <b>Princípio Fundamental:</b> Você não precisa começar sabendo tudo. O segredo é estudar, conhecer a fundo as regras de cada plataforma e desenvolver suas estratégias com consistência, ética e responsabilidade.", callout_green_text)
    ]]
    dica_table = Table(dica_data, colWidths=[18 * cm])
    dica_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), dica_bg),
        ('BOX', (0,0), (-1,-1), 1, dica_border),
        ('LEFTPADDING', (0,0), (-1,-1), 12),
        ('RIGHTPADDING', (0,0), (-1,-1), 12),
        ('TOPPADDING', (0,0), (-1,-1), 7),
        ('BOTTOMPADDING', (0,0), (-1,-1), 7),
    ]))
    story.append(dica_table)
    story.append(Spacer(1, 10))

    # Sumário Box
    story.append(Paragraph("SUMÁRIO DO MATERIAL", h2_style))
    sumario_data = [
        [Paragraph("<b>Capítulo 01</b>", table_gold_style), Paragraph("Entenda o Mercado de Afiliados e Subafiliados", table_cell_style)],
        [Paragraph("<b>Capítulo 02</b>", table_gold_style), Paragraph("Opções Binárias & Plataformas (Avalon, IQ Option, Exnova, Vyon)", table_cell_style)],
        [Paragraph("<b>Capítulo 03</b>", table_gold_style), Paragraph("Criptomoedas (Binance, Bybit)", table_cell_style)],
        [Paragraph("<b>Capítulo 04</b>", table_gold_style), Paragraph("Forex — Mercado Cambial (Fotmarkets, Exness)", table_cell_style)],
        [Paragraph("<b>Capítulo 05</b>", table_gold_style), Paragraph("Como Construir sua Rede de Afiliados (Instagram, TikTok, YT, Telegram)", table_cell_style)],
        [Paragraph("<b>Capítulo 06</b>", table_gold_style), Paragraph("Plano de Ação Prático para Iniciantes (Roteiro de 7 Dias)", table_cell_style)],
        [Paragraph("<b>Minha História</b>", table_gold_style), Paragraph("Limitações Não Definem Até Onde Você Pode Chegar", table_cell_style)],
        [Paragraph("<b>Potencial e Riscos</b>", table_gold_style), Paragraph("Entenda o Potencial e os Riscos das Opções Binárias", table_cell_style)],
        [Paragraph("<b>Onde Você Quer Chegar?</b>", table_gold_style), Paragraph("Objetivos, Visão de Futuro e Primeiros Passos", table_cell_style)],
        [Paragraph("<b>Os 3 Modelos</b>", table_gold_style), Paragraph("Trading, Operação por Traders e Marketing de Afiliados", table_cell_style)],
        [Paragraph("<b>Royal Binary</b>", table_gold_style), Paragraph("Plataformas de Investimentos e Operação por Traders", table_cell_style)],
        [Paragraph("<b>Sala de Sinais</b>", table_gold_style), Paragraph("FP TRADER | SINAIS AO VIVO — sinais ao vivo de opções binárias no Telegram", table_cell_style)],
        [Paragraph("<b>Canais</b>", table_green_style), Paragraph("Contatos Oficiais, Comunidade & Aviso de Transparência", table_cell_style)],
    ]
    sumario_table = Table(sumario_data, colWidths=[3.5 * cm, 14.5 * cm])
    sumario_table.setStyle(TableStyle([
        ('ROWBACKGROUNDS', (0,0), (-1,-1), [bg_surface, bg_elevated]),
        ('BOX', (0,0), (-1,-1), 1, border_slate),
        ('INNERGRID', (0,0), (-1,-1), 0.5, border_slate),
        ('TOPPADDING', (0,0), (-1,-1), 4.5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4.5),
        ('LEFTPADDING', (0,0), (-1,-1), 10),
    ]))
    story.append(sumario_table)

    story.append(PageBreak())

    # ==================== MINHA HISTÓRIA ====================
    story.append(Paragraph("MINHA HISTÓRIA: LIMITAÇÕES NÃO DEFINEM ATÉ ONDE VOCÊ PODE CHEGAR", title_style))
    story.append(HRFlowable(width="100%", thickness=1.5, color=accent_green, spaceBefore=4, spaceAfter=12))

    if os.path.exists(author_photo_path):
        story.append(Image(author_photo_path, width=13.0 * cm, height=7.22 * cm))
        story.append(Paragraph("Foto real do autor: Felipe Vieira (FP TRADER) com a máscara Anonymous dourada.", ParagraphStyle('CaptionDark', parent=styles['Normal'], fontName='Helvetica-Oblique', fontSize=8.5, leading=12, textColor=text_muted, spaceBefore=3, spaceAfter=10)))
    cadeirante_photo_path = os.path.join(base_dir, "felipe-cadeirante-mascara.jpg")
    if os.path.exists(cadeirante_photo_path):
        story.append(Image(cadeirante_photo_path, width=11.0 * cm, height=14.6 * cm))
        story.append(Paragraph("Foto real do autor: Felipe Vieira (FP TRADER), cadeirante, com a máscara Anonymous dourada.", ParagraphStyle('CaptionDark2', parent=styles['Normal'], fontName='Helvetica-Oblique', fontSize=8.5, leading=12, textColor=text_muted, spaceBefore=3, spaceAfter=10)))
    story.append(Paragraph(
        "Meu nome é <b>Felipe Vieira</b>, conhecido como <b>FP TRADER</b>.",
        body_style
    ))
    story.append(Paragraph(
        "Eu sou uma pessoa com paralisia cerebral e cadeirante. Tenho dificuldades para atividades físicas e na fala. "
        "Mas nenhuma dessas dificuldades definiu quem eu sou — nem até onde eu posso chegar.",
        body_style
    ))
    story.append(Paragraph(
        "Hoje eu uso o <b>rastreamento ocular Tobii</b> para controlar o computador com os olhos. É assim que eu navego, "
        "estudo, produzo conteúdo e trabalho com tecnologia — inclusive no mercado financeiro e no trading. A tecnologia "
        "me deu uma maneira de buscar independência, desenvolver projetos e construir meus objetivos.",
        body_style
    ))
    story.append(Paragraph(
        "Eu encontrei na tecnologia um caminho para fazer o que muitos achavam impossível: aprender, criar, empreender e "
        "crescer. Não foi rápido, não foi fácil — e continua não sendo. Mas cada passo que eu dou é uma prova de que "
        "limites podem ser contornados quando existe determinação.",
        body_style
    ))

    citacao_data = [[
        Paragraph("<b>\"Eu não escolhi todas as dificuldades que encontrei pelo caminho, mas escolhi continuar buscando maneiras de realizar meus sonhos.\"</b>", callout_green_text)
    ]]
    citacao_table = Table(citacao_data, colWidths=[18 * cm])
    citacao_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), dica_bg),
        ('BOX', (0,0), (-1,-1), 1, dica_border),
        ('LEFTPADDING', (0,0), (-1,-1), 12),
        ('RIGHTPADDING', (0,0), (-1,-1), 12),
        ('TOPPADDING', (0,0), (-1,-1), 7),
        ('BOTTOMPADDING', (0,0), (-1,-1), 7),
    ]))
    story.append(citacao_table)
    story.append(Spacer(1, 10))

    story.append(Paragraph(
        "Este ebook existe por causa dessa escolha. Ele não é sobre dinheiro fácil, nem sobre atalhos. É sobre "
        "conhecimento, estratégia e consistência — as mesmas ferramentas que eu uso todos os dias para construir o meu futuro.",
        body_style
    ))
    story.append(Paragraph(
        "Se eu, com todas as minhas limitações, estou aqui construindo projetos, estudando o mercado e criando "
        "oportunidades, você também pode começar. Não importa de onde você parte. Importa para onde você decide ir — "
        "e o que você está disposto a aprender no caminho.",
        body_style
    ))
    story.append(Paragraph(
        "Determinação, coragem, fé em Deus, superação, independência, ambição, perseverança e visão de futuro: é com isso "
        "que eu construo a minha história. E é isso que eu quero compartilhar com você.",
        body_style
    ))

    story.append(PageBreak())

    # ==================== PÁGINA 3: CAPÍTULO 1 ====================
    story.append(Paragraph("CAPÍTULO 1 — ENTENDA O MERCADO DE AFILIADOS", title_style))
    story.append(HRFlowable(width="100%", thickness=1.5, color=accent_green, spaceBefore=4, spaceAfter=12))

    story.append(Paragraph("O que é um afiliado?", h2_style))
    story.append(Paragraph(
        "Um afiliado é um parceiro que divulga produtos ou serviços de uma empresa utilizando links de indicação "
        "exclusivos ou mecanismos de rastreamento com identificadores únicos (tags e cookies).",
        body_style
    ))
    story.append(Paragraph(
        "Dependendo do programa, a empresa remunera o afiliado com base em diferentes modelos:",
        body_style
    ))
    story.append(Paragraph("• <b>CPA (Custo por Aquisição):</b> Remuneração fixa por cadastro com primeiro depósito aprovado.", bullet_style))
    story.append(Paragraph("• <b>Revenue Share (RevShare):</b> Participação percentual contínua na receita gerada pelo usuário indicado.", bullet_style))
    story.append(Paragraph("• <b>Modelos Híbridos:</b> Combinação de taxa fixa inicial com percentual de receita contínua.", bullet_style))

    story.append(Paragraph("O que é um subafiliado?", h2_style))
    story.append(Paragraph(
        "Alguns programas oferecem uma estrutura de parceiros em níveis. Nela, você pode indicar novos afiliados "
        "para participarem da divulgação da corretora. Quando esses parceiros geram comissões, você recebe uma "
        "porcentagem proporcional pelo suporte e recrutamento prestados (geralmente entre 5% e 10% da comissão gerada).",
        body_style
    ))

    story.append(Paragraph("Passo a Passo para Iniciar:", h2_style))
    passos_data = [
        [Paragraph("<b>1. Escolha:</b>", table_cyan_style), Paragraph("Defina o programa de afiliados alinhado com seu nicho e audiência.", table_cell_style)],
        [Paragraph("<b>2. Requisitos:</b>", table_cyan_style), Paragraph("Leia os termos de aprovação, tráfego aceito e políticas contra fraudes.", table_cell_style)],
        [Paragraph("<b>3. Cadastro:</b>", table_cyan_style), Paragraph("Preencha suas informações reais e confirme sua identidade.", table_cell_style)],
        [Paragraph("<b>4. Tracking:</b>", table_cyan_style), Paragraph("Organize seus links personalizados com parâmetros de rastreamento (SubIDs).", table_cell_style)],
        [Paragraph("<b>5. Conteúdo:</b>", table_cyan_style), Paragraph("Crie materiais educativos focados em gerar valor genuíno para o público.", table_cell_style)],
        [Paragraph("<b>6. Análise:</b>", table_cyan_style), Paragraph("Monitore métricas de cliques, conversões e comissões no painel oficial.", table_cell_style)],
    ]
    passos_table = Table(passos_data, colWidths=[3.2 * cm, 14.8 * cm])
    passos_table.setStyle(TableStyle([
        ('ROWBACKGROUNDS', (0,0), (-1,-1), [bg_surface, bg_elevated]),
        ('BOX', (0,0), (-1,-1), 1, border_slate),
        ('INNERGRID', (0,0), (-1,-1), 0.5, border_slate),
        ('TOPPADDING', (0,0), (-1,-1), 4.5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4.5),
        ('LEFTPADDING', (0,0), (-1,-1), 8),
    ]))
    story.append(passos_table)
    story.append(Spacer(1, 10))

    # Alerta Regulatório
    aviso_data = [[
        Paragraph("⚠️ <b>Atenção:</b> Não existe garantia de aprovação automática, geração de comissões ou lucros fáceis. O sucesso depende da qualidade da sua entrega, seriedade e consistência ao longo do tempo.", callout_text)
    ]]
    aviso_table = Table(aviso_data, colWidths=[18 * cm])
    aviso_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), alerta_bg),
        ('BOX', (0,0), (-1,-1), 1, alerta_border),
        ('LEFTPADDING', (0,0), (-1,-1), 10),
        ('RIGHTPADDING', (0,0), (-1,-1), 10),
        ('TOPPADDING', (0,0), (-1,-1), 6),
        ('BOTTOMPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(aviso_table)

    story.append(PageBreak())

    # ==================== PÁGINA 4: CAPÍTULO 2 ====================
    story.append(Paragraph("CAPÍTULO 2 — OPÇÕES BINÁRIAS", title_style))
    story.append(HRFlowable(width="100%", thickness=1.5, color=accent_green, spaceBefore=4, spaceAfter=12))

    story.append(Paragraph(
        "Opções binárias são derivativos nos quais o resultado da operação depende de uma condição prefixada: "
        "se a cotação de determinado ativo estará acima ou abaixo do preço de entrada em uma data/horário de expiração.",
        body_style
    ))
    story.append(Paragraph("O que é indispensável estudar antes de operar ou divulgar?", h2_style))
    story.append(Paragraph("• Leitura básica de gráficos, velas japonesas (Candlesticks) e ação do preço (Price Action)", bullet_style))
    story.append(Paragraph("• Zonas de Suporte e Resistência, linhas de tendência e canais de volatilidade", bullet_style))
    story.append(Paragraph("• Gerenciamento estrito de banca (nunca arrisque mais do que 1% a 2% por entrada)", bullet_style))
    story.append(Paragraph("• Diferenças práticas entre a conta demo (treinamento) e a conta real", bullet_style))
    story.append(Paragraph("• Condições de saque, regras de compliance e taxas cobradas", bullet_style))

    story.append(Paragraph("Programas de Afiliados e Plataformas:", h2_style))

    # Tabela de Plataformas Binárias
    broker_data = [
        [
            Paragraph("<b>Plataforma</b>", table_header_style),
            Paragraph("<b>Finalidade</b>", table_header_style),
            Paragraph("<b>Link de Acesso Oficial (Clique para abrir)</b>", table_header_style)
        ],
        [
            Paragraph("<b>AVALON</b>", table_gold_style),
            Paragraph("Afiliados (Parceiros)", table_cell_style),
            Paragraph('<link href="https://partner.avalonbroker.com/auth/signup?ref_id=749575&amp;afftrack=EbookMAT"><font color="#38bdf8"><u>partner.avalonbroker.com (Cadastro Afiliado)</u></font></link>', link_style)
        ],
        [
            Paragraph("<b>AVALON</b>", table_gold_style),
            Paragraph("Operações (Trader)", table_cell_style),
            Paragraph('<link href="https://trade.avalonbroker.com/register?aff=749575&amp;aff_model=revenue&amp;afftrack=ebookMAT"><font color="#38bdf8"><u>trade.avalonbroker.com (Conta Trader)</u></font></link>', link_style)
        ],
        [
            Paragraph("<b>AFFSTORE</b>", table_gold_style),
            Paragraph("Hub de Afiliados Global", table_cell_style),
            Paragraph('<link href="https://affstore.com/?ref_id=384570&amp;afftrack=ebookMAT"><font color="#38bdf8"><u>affstore.com (Painel Geral de Afiliados)</u></font></link>', link_style)
        ],
        [
            Paragraph("<b>IQ OPTION</b>", table_gold_style),
            Paragraph("Operações (Trader)", table_cell_style),
            Paragraph('<link href="https://affiliate.iqoption.net/redir/?aff=384570&amp;aff_model=revenue&amp;afftrack=ebookMAT"><font color="#38bdf8"><u>iqoption.com (Registro de Trader)</u></font></link>', link_style)
        ],
        [
            Paragraph("<b>EXNOVA</b>", table_gold_style),
            Paragraph("Operações (Trader)", table_cell_style),
            Paragraph('<link href="https://trade.exnova.com/pwa?aff=384570&amp;aff_model=revenue&amp;afftrack=ebookMAT"><font color="#38bdf8"><u>exnova.com (Cadastro Trader)</u></font></link>', link_style)
        ],
        [
            Paragraph("<b>SABIOTRADE</b>", table_gold_style),
            Paragraph("Mesa Proprietária", table_cell_style),
            Paragraph('<link href="https://sabiotrade.com/?aff=384570&amp;aff_model=revenue&amp;afftrack=ebookMAT"><font color="#38bdf8"><u>sabiotrade.com (Acesso à Plataforma)</u></font></link>', link_style)
        ],
        [
            Paragraph("<b>QUADCODE</b>", table_gold_style),
            Paragraph("Tráfego de Afiliados", table_cell_style),
            Paragraph('<link href="https://quadcode.com/lp/affiliate_traffic?utm_source=384570&amp;utm_medium=ebookMAT"><font color="#38bdf8"><u>quadcode.com (Affiliate Traffic)</u></font></link>', link_style)
        ],
    ]
    broker_table = Table(broker_data, colWidths=[3.2 * cm, 4.0 * cm, 10.8 * cm])
    broker_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), table_header_bg),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [bg_surface, bg_elevated]),
        ('GRID', (0,0), (-1,-1), 0.5, border_slate),
        ('BOX', (0,0), (-1,-1), 1, border_slate),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(broker_table)
    story.append(Spacer(1, 10))

    # VYON TRADE ESPECIAL
    story.append(Paragraph("Vyon Trade — Procedimento Passo a Passo:", h2_style))
    story.append(Paragraph("1. Crie sua conta inicial na corretora: <link href='https://vyontrade.com/register?refid=B4iIAiC34c'><font color='#38bdf8'><u>vyontrade.com/register</u></font></link>", bullet_style))
    story.append(Paragraph("2. Conclua a validação e ativação da conta solicitada pela plataforma.", bullet_style))
    story.append(Paragraph("3. Acesse a área de estatísticas de parceiros: <link href='https://partners.vyontrade.com/estatisticas'><font color='#38bdf8'><u>partners.vyontrade.com/estatisticas</u></font></link>", bullet_style))
    story.append(Paragraph("4. Utilize o mesmo e-mail e senha cadastrados na corretora para entrar no painel.", bullet_style))
    story.append(Paragraph("5. Localize seu link de indicação e acompanhe seus relatórios de desempenho.", bullet_style))

    story.append(PageBreak())

    # ==================== POTENCIAL E RISCOS DAS OPÇÕES BINÁRIAS ====================
    story.append(Paragraph("ENTENDA O POTENCIAL E OS RISCOS DAS OPÇÕES BINÁRIAS", title_style))
    story.append(HRFlowable(width="100%", thickness=1.5, color=accent_green, spaceBefore=4, spaceAfter=12))

    story.append(Paragraph(
        "Antes de operar, você precisa entender com números como funciona o risco de uma operação de opção binária. "
        "Os exemplos abaixo são <b>ILUSTRATIVOS e HIPOTÉTICOS</b> — não são resultados reais, não são promessas e não "
        "representam o que você vai ganhar ou perder.",
        body_style
    ))
    story.append(Paragraph(
        "Em uma operação de opção binária, você define um valor em risco. Se a operação vencer, você recebe o valor "
        "investido de volta mais um lucro calculado sobre uma taxa de retorno. Se a operação perder, você perde "
        "integralmente o valor investido.",
        body_style
    ))

    risco_data = [
        [
            Paragraph("<b>Valor da operação</b>", table_header_style),
            Paragraph("<b>Retorno hipotético de 70%</b>", table_header_style),
            Paragraph("<b>Retorno hipotético de 80%</b>", table_header_style),
            Paragraph("<b>Retorno hipotético de 90%</b>", table_header_style),
        ],
        [Paragraph("<b>R$ 10</b>", table_gold_style), Paragraph("Vence: +R$ 7,00 · Perde: −R$ 10,00", table_cell_style), Paragraph("Vence: +R$ 8,00 · Perde: −R$ 10,00", table_cell_style), Paragraph("Vence: +R$ 9,00 · Perde: −R$ 10,00", table_cell_style)],
        [Paragraph("<b>R$ 50</b>", table_gold_style), Paragraph("Vence: +R$ 35,00 · Perde: −R$ 50,00", table_cell_style), Paragraph("Vence: +R$ 40,00 · Perde: −R$ 50,00", table_cell_style), Paragraph("Vence: +R$ 45,00 · Perde: −R$ 50,00", table_cell_style)],
        [Paragraph("<b>R$ 100</b>", table_gold_style), Paragraph("Vence: +R$ 70,00 · Perde: −R$ 100,00", table_cell_style), Paragraph("Vence: +R$ 80,00 · Perde: −R$ 100,00", table_cell_style), Paragraph("Vence: +R$ 90,00 · Perde: −R$ 100,00", table_cell_style)],
        [Paragraph("<b>R$ 500</b>", table_gold_style), Paragraph("Vence: +R$ 350,00 · Perde: −R$ 500,00", table_cell_style), Paragraph("Vence: +R$ 400,00 · Perde: −R$ 500,00", table_cell_style), Paragraph("Vence: +R$ 450,00 · Perde: −R$ 500,00", table_cell_style)],
        [Paragraph("<b>R$ 1.000</b>", table_gold_style), Paragraph("Vence: +R$ 700,00 · Perde: −R$ 1.000,00", table_cell_style), Paragraph("Vence: +R$ 800,00 · Perde: −R$ 1.000,00", table_cell_style), Paragraph("Vence: +R$ 900,00 · Perde: −R$ 1.000,00", table_cell_style)],
    ]
    risco_table = Table(risco_data, colWidths=[3.0 * cm, 5.0 * cm, 5.0 * cm, 5.0 * cm])
    risco_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), table_header_bg),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [bg_surface, bg_elevated]),
        ('GRID', (0,0), (-1,-1), 0.5, border_slate),
        ('BOX', (0,0), (-1,-1), 1, border_slate),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(risco_table)
    story.append(Spacer(1, 10))

    story.append(Paragraph("Exemplo detalhado", h2_style))
    story.append(Paragraph(
        "Operação de <b>R$ 100 com retorno hipotético de 80%</b>: se vencer, você recebe os R$ 100 de volta + "
        "<b>lucro líquido de R$ 80</b>. Se perder, você tem um <b>prejuízo de R$ 100</b> — o valor inteiro da operação.",
        body_style
    ))

    story.append(Paragraph("Cenários positivos e negativos", h2_style))
    story.append(Paragraph("• <b>Cenário positivo:</b> 3 operações de R$ 100 vencidas a 80% geram R$ 240 de lucro líquido hipotético — mas isso não significa que as próximas também vão vencer.", bullet_style))
    story.append(Paragraph("• <b>Cenário negativo:</b> 5 operações de R$ 100 perdidas em sequência geram <b>R$ 500 de prejuízo</b>. Sequências de perdas acontecem e podem ser maiores do que você espera.", bullet_style))
    story.append(Paragraph("• <b>Cenário misto:</b> vencer 6 de 10 operações de R$ 100 a 80% gera R$ 480 de lucro e R$ 400 de perda — resultado líquido hipotético de apenas R$ 80. Ou seja: <b>ganhar mais da metade das operações não é garantia de lucro</b>, porque o pagamento é assimétrico — a perda é sempre maior que o ganho de uma operação do mesmo valor.", bullet_style))

    risco_aviso_data = [[
        Paragraph("⚠️ <b>O que você precisa saber:</b> os percentuais desta tabela são apenas ilustrativos. A taxa de retorno real depende da plataforma, do ativo, do prazo e das condições de mercado no momento da operação. O valor em risco pode ser perdido integralmente. Ganhar várias operações não é garantido. Não existe estratégia infalível nem renda semanal garantida. Este material não apresenta resultados reais do autor nem de clientes, comprovantes ou valores de ganhos. Os números acima são apenas exemplos matemáticos para você entender o mecanismo de risco.", callout_text)
    ]]
    risco_aviso_table = Table(risco_aviso_data, colWidths=[18 * cm])
    risco_aviso_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), alerta_bg),
        ('BOX', (0,0), (-1,-1), 1, alerta_border),
        ('LEFTPADDING', (0,0), (-1,-1), 10),
        ('RIGHTPADDING', (0,0), (-1,-1), 10),
        ('TOPPADDING', (0,0), (-1,-1), 6),
        ('BOTTOMPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(risco_aviso_table)

    story.append(PageBreak())

    # ==================== PÁGINA 5: CAPÍTULO 3 & 4 ====================
    story.append(Paragraph("CAPÍTULO 3 — CRIPTOMOEDAS", title_style))
    story.append(HRFlowable(width="100%", thickness=1.5, color=accent_green, spaceBefore=4, spaceAfter=12))

    story.append(Paragraph(
        "Criptomoedas são ativos digitais descentralizados conhecidos pela alta liquidez e volatilidade expressiva. "
        "Antes de operar ou indicar corretoras de criptomoedas, tenha total clareza sobre:",
        body_style
    ))
    story.append(Paragraph("• Como funcionam os depósitos em reais (PIX) e retiradas para carteiras pessoais (cold/hot wallets)", bullet_style))
    story.append(Paragraph("• A importância inegociável da autenticação de dois fatores (2FA via app autenticador)", bullet_style))
    story.append(Paragraph("• Diferenciação precisa de redes de envio (ex: Bitcoin vs ERC20 vs BEP20 vs Tron TRC20)", bullet_style))
    story.append(Paragraph("• Estrutura de taxas Maker/Taker e custos de saque em blockchain", bullet_style))

    crypto_data = [
        [
            Paragraph("<b>Corretora</b>", table_header_style),
            Paragraph("<b>Destaques</b>", table_header_style),
            Paragraph("<b>Link Oficial com Benefícios</b>", table_header_style)
        ],
        [
            Paragraph("<b>BINANCE</b>", table_gold_style),
            Paragraph("Maior exchange do mundo em volume e segurança máxima", table_cell_style),
            Paragraph('<link href="https://www.binance.com/register?ref=234579621"><font color="#38bdf8"><u>binance.com (Ref: 234579621)</u></font></link>', link_style)
        ],
        [
            Paragraph("<b>BYBIT</b>", table_gold_style),
            Paragraph("Líder em contratos futuros e campanhas atrativas", table_cell_style),
            Paragraph('<link href="https://www.bybit.com/invite?ref=Q8Z4YP8&amp;medium=referral&amp;utm_campaign=evergreen"><font color="#38bdf8"><u>bybit.com (Convite: Q8Z4YP8)</u></font></link>', link_style)
        ],
    ]
    crypto_table = Table(crypto_data, colWidths=[3.2 * cm, 5.0 * cm, 9.8 * cm])
    crypto_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), table_header_bg),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [bg_surface, bg_elevated]),
        ('GRID', (0,0), (-1,-1), 0.5, border_slate),
        ('BOX', (0,0), (-1,-1), 1, border_slate),
        ('TOPPADDING', (0,0), (-1,-1), 4.5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4.5),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(crypto_table)
    story.append(Spacer(1, 12))

    # CAPÍTULO 4 - FOREX
    story.append(Paragraph("CAPÍTULO 4 — FOREX (MERCADO CAMBIAL)", title_style))
    story.append(HRFlowable(width="100%", thickness=1.5, color=accent_green, spaceBefore=4, spaceAfter=12))

    story.append(Paragraph(
        "O mercado Forex (Foreign Exchange) é o maior e mais líquido mercado financeiro global. "
        "Nele, são negociados pares de moedas como EUR/USD, GBP/USD e USD/JPY. Conceitos obrigatórios:",
        body_style
    ))
    story.append(Paragraph("• <b>Pips e Spread:</b> A menor fração de variação do par e o custo operacional de entrada", bullet_style))
    story.append(Paragraph("• <b>Lotes:</b> Tamanho do contrato negociado (Standard 1.0, Mini 0.1, Micro 0.01)", bullet_style))
    story.append(Paragraph("• <b>Alavancagem:</b> Potencializa o poder de compra, mas multiplica igualmente o risco de perdas", bullet_style))
    story.append(Paragraph("• <b>Stop-Loss & Take-Profit:</b> Ordens automáticas de proteção e encerramento", bullet_style))

    forex_data = [
        [
            Paragraph("<b>Corretora</b>", table_header_style),
            Paragraph("<b>Características</b>", table_header_style),
            Paragraph("<b>Link de Registro Oficial</b>", table_header_style)
        ],
        [
            Paragraph("<b>FOTMARKETS</b>", table_gold_style),
            Paragraph("Suporte dedicado e ambiente ágil para novos traders", table_cell_style),
            Paragraph('<link href="https://secure.fot.co/links/go/1630"><font color="#38bdf8"><u>secure.fot.co/links/go/1630</u></font></link>', link_style)
        ],
        [
            Paragraph("<b>EXNESS</b>", table_gold_style),
            Paragraph("Uma das mais prestigiadas do mundo, saques automáticos", table_cell_style),
            Paragraph('<link href="https://one.exnessonelink.com/a/k1ha2y86gr"><font color="#38bdf8"><u>one.exnessonelink.com/a/k1ha2y86gr</u></font></link>', link_style)
        ],
    ]
    forex_table = Table(forex_data, colWidths=[3.2 * cm, 5.0 * cm, 9.8 * cm])
    forex_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), table_header_bg),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [bg_surface, bg_elevated]),
        ('GRID', (0,0), (-1,-1), 0.5, border_slate),
        ('BOX', (0,0), (-1,-1), 1, border_slate),
        ('TOPPADDING', (0,0), (-1,-1), 4.5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4.5),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(forex_table)

    story.append(PageBreak())

    # ==================== PÁGINA 6: CAPÍTULO 5 ====================
    story.append(Paragraph("CAPÍTULO 5 — COMO CONSTRUIR SUA REDE DE AFILIADOS", title_style))
    story.append(HRFlowable(width="100%", thickness=1.5, color=accent_green, spaceBefore=4, spaceAfter=12))

    story.append(Paragraph(
        "Cadastrar-se nos programas é apenas a primeira etapa. Para construir resultados consistentes como afiliado "
        "e estruturar uma rede sólida, você precisa dominar os principais canais de tráfego orgânico e pago:",
        body_style
    ))

    canais_data = [
        [
            Paragraph("<b>Canal</b>", table_header_style),
            Paragraph("<b>Melhor Abordagem Prática</b>", table_header_style)
        ],
        [
            Paragraph("<b>📷 Instagram</b>", table_gold_style),
            Paragraph("Carrosséis explicativos sobre termos de mercado, Reels rápidos com dicas operacionais e link estratégico na Bio oferecendo este ebook gratuito.", table_cell_style)
        ],
        [
            Paragraph("<b>🎵 TikTok</b>", table_cyan_style),
            Paragraph("Vídeos dinâmicos desmistificando o mercado para leigos. Foque em tutoriais de como criar conta e primeiros passos. Nunca faça promessas de ganhos irreais.", table_cell_style)
        ],
        [
            Paragraph("<b>▶️ YouTube</b>", table_gold_style),
            Paragraph("O canal mais forte para conversão duradoura. Crie tutoriais passo a passo da interface das plataformas, análises de taxas e comparativos transparentes.", table_cell_style)
        ],
        [
            Paragraph("<b>✈️ Telegram</b>", table_cyan_style),
            Paragraph("Canal de relacionamento direto para nutrir a comunidade, enviar materiais complementares, relatórios e tirar dúvidas frequentes dos novos membros.", table_cell_style)
        ],
        [
            Paragraph("<b>📁 Google Drive</b>", table_gold_style),
            Paragraph("Mantenha o PDF deste ebook hospedado em pasta pública para distribuição fácil para leads que não utilizam o Telegram.", table_cell_style)
        ],
    ]
    canais_table = Table(canais_data, colWidths=[3.5 * cm, 14.5 * cm])
    canais_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), table_header_bg),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [bg_surface, bg_elevated]),
        ('GRID', (0,0), (-1,-1), 0.5, border_slate),
        ('BOX', (0,0), (-1,-1), 1, border_slate),
        ('TOPPADDING', (0,0), (-1,-1), 4.5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4.5),
        ('LEFTPADDING', (0,0), (-1,-1), 8),
    ]))
    story.append(canais_table)
    story.append(Spacer(1, 10))

    story.append(Paragraph("Boas Práticas e Compliance na Divulgação:", h2_style))
    story.append(Paragraph("✔ <b>Transparência:</b> Declare abertamente que você utiliza links de parceiro e que poderá receber comissões.", bullet_style))
    story.append(Paragraph("✔ <b>Zero Spam:</b> Nunca envie mensagens não solicitadas ou links soltos em grupos públicos.", bullet_style))
    story.append(Paragraph("✔ <b>Sem Promessas Falsas:</b> Fuja de expressões como 'ganhos garantidos' ou 'dinheiro fácil'. Elas destroem sua reputação e causam banimento nos programas.", bullet_style))
    story.append(Paragraph("✔ <b>Acompanhamento:</b> Use os painéis analíticos para ver quais canais trazem cliques mais qualificados.", bullet_style))

    story.append(PageBreak())

    # ==================== CAPÍTULO 6, ROYAL BINARY, CONTATOS & AVISO ====================
    story.append(Paragraph("CAPÍTULO 6 — PLANO DE AÇÃO PARA INICIANTES", title_style))
    story.append(HRFlowable(width="100%", thickness=1.5, color=accent_green, spaceBefore=4, spaceAfter=12))

    cronograma_data = [
        [Paragraph("<b>Dia</b>", table_header_style), Paragraph("<b>Meta Prática da Primeira Semana</b>", table_header_style)],
        [Paragraph("<b>Dia 01</b>", table_green_style), Paragraph("Estude a fundo as regras dos programas de afiliados e modelos de comissão (CPA vs RevShare).", table_cell_style)],
        [Paragraph("<b>Dia 02</b>", table_green_style), Paragraph("Escolha 2 ou 3 corretoras do guia e leia integralmente os termos de uso de parceiro.", table_cell_style)],
        [Paragraph("<b>Dia 03</b>", table_green_style), Paragraph("Realize seus cadastros com seus dados reais e envie a documentação de KYC para aprovação.", table_cell_style)],
        [Paragraph("<b>Dia 04</b>", table_green_style), Paragraph("Organize seus links de indicação, crie seus parâmetros de tracking e guarde em uma planilha.", table_cell_style)],
        [Paragraph("<b>Dia 05</b>", table_green_style), Paragraph("Produza seu primeiro conteúdo educativo (carrossel no Instagram ou vídeo explicativo no TikTok).", table_cell_style)],
        [Paragraph("<b>Dia 06</b>", table_green_style), Paragraph("Publique a apresentação do seu canal e disponibilize este ebook gratuito como isca digital.", table_cell_style)],
        [Paragraph("<b>Dia 07</b>", table_green_style), Paragraph("Analise as dúvidas recebidas dos seus seguidores e planeje os conteúdos da semana seguinte.", table_cell_style)],
    ]
    cronograma_table = Table(cronograma_data, colWidths=[2.5 * cm, 15.5 * cm])
    cronograma_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), table_header_bg),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [bg_surface, bg_elevated]),
        ('GRID', (0,0), (-1,-1), 0.5, border_slate),
        ('BOX', (0,0), (-1,-1), 1, border_slate),
        ('TOPPADDING', (0,0), (-1,-1), 3.8),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3.8),
        ('LEFTPADDING', (0,0), (-1,-1), 8),
    ]))
    story.append(cronograma_table)
    story.append(Spacer(1, 10))

    story.append(PageBreak())

    # ==================== ONDE VOCÊ QUER CHEGAR? ====================
    story.append(Paragraph("ONDE VOCÊ QUER CHEGAR?", title_style))
    story.append(HRFlowable(width="100%", thickness=1.5, color=accent_green, spaceBefore=4, spaceAfter=12))

    story.append(Paragraph(
        "Antes de começar, pare e pense: onde você quer chegar? Ter clareza sobre o seu objetivo muda completamente a "
        "forma como você estuda, escolhe plataformas e constrói sua rotina.",
        body_style
    ))
    story.append(Paragraph(
        "Alguns objetivos que este material pode ajudar você a buscar, com estudo e consistência ao longo do tempo:",
        body_style
    ))
    story.append(Paragraph("• <b>Construir uma fonte de renda com afiliados</b>, indicando plataformas e ajudando outras pessoas a conhecerem o mercado.", bullet_style))
    story.append(Paragraph("• <b>Desenvolver uma audiência própria</b>, criando conteúdo educativo nas redes sociais.", bullet_style))
    story.append(Paragraph("• <b>Formar uma rede de parceiros</b>, com afiliados e subafiliados trabalhando junto com você.", bullet_style))
    story.append(Paragraph("• <b>Aprender o mercado financeiro</b>, entendendo como funcionam trading, Forex e criptomoedas.", bullet_style))
    story.append(Paragraph("• <b>Criar negócios digitais</b>, usando o conhecimento de marketing e do mercado para gerar novas oportunidades.", bullet_style))
    story.append(Paragraph("• <b>Buscar independência financeira ao longo do tempo</b>, com paciência, estudo e trabalho consistente.", bullet_style))
    story.append(Spacer(1, 6))

    frases_data = [[
        Paragraph(
            "<b>Seu futuro financeiro não precisa ser uma repetição do seu passado.</b><br/><br/>"
            "<b>Grandes mudanças começam quando você decide aprender algo novo.</b><br/><br/>"
            "<b>Conhecimento, estratégia e consistência podem abrir caminhos que você ainda não imaginou.</b><br/><br/>"
            "<b>Você não precisa conhecer todas as respostas para começar a estudar.</b><br/><br/>"
            "<b>Construa habilidades, desenvolva sua audiência e descubra as oportunidades do mercado digital.</b><br/><br/>"
            "<b>Não procure dinheiro fácil. Construa conhecimento para buscar oportunidades melhores.</b>",
            callout_green_text
        )
    ]]
    frases_table = Table(frases_data, colWidths=[18 * cm])
    frases_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), dica_bg),
        ('BOX', (0,0), (-1,-1), 1, dica_border),
        ('LEFTPADDING', (0,0), (-1,-1), 12),
        ('RIGHTPADDING', (0,0), (-1,-1), 12),
        ('TOPPADDING', (0,0), (-1,-1), 7),
        ('BOTTOMPADDING', (0,0), (-1,-1), 7),
    ]))
    story.append(frases_table)
    story.append(Spacer(1, 10))
    story.append(Paragraph(
        "Nenhum desses objetivos acontece da noite para o dia — e nenhum deles é garantido. Mas cada um deles começa "
        "com a mesma decisão: começar a aprender hoje.",
        body_style
    ))

    story.append(PageBreak())

    # ==================== OS 3 MODELOS ====================
    story.append(Paragraph("OS 3 MODELOS: ENTENDA A DIFERENÇA", title_style))
    story.append(HRFlowable(width="100%", thickness=1.5, color=accent_green, spaceBefore=4, spaceAfter=12))

    story.append(Paragraph(
        "Neste material você vai encontrar três modelos diferentes. Eles não são a mesma coisa — e confundir um com o "
        "outro é um dos erros mais comuns de quem está começando.",
        body_style
    ))

    story.append(Paragraph("(A) Trading — você opera por conta própria", h2_style))
    story.append(Paragraph(
        "No trading, <b>os resultados vêm das suas próprias operações</b>. Você estuda o mercado, decide quando entrar "
        "e sair, e assume o risco de cada operação. Você pode ganhar ou perder — e o valor em risco pode ser perdido "
        "integralmente. Os capítulos 02, 03 e 04 tratam das plataformas onde você pode operar.",
        body_style
    ))

    story.append(Paragraph("(B) Plataformas de investimentos com operação por traders — traders profissionais operam", h2_style))
    story.append(Paragraph(
        "Neste modelo, <b>traders profissionais operam conforme as regras da plataforma</b>. Você não opera diretamente: "
        "a operação é realizada por terceiros, dentro das condições estabelecidas pela plataforma. Um exemplo apresentado "
        "neste material é a <b>Royal Binary</b>, que tem capítulo próprio. Os detalhes — regras, condições, retiradas, "
        "taxas e eventuais proteções — devem ser confirmados nos canais oficiais da plataforma. Não confunda este modelo "
        "com trading próprio nem com renda garantida.",
        body_style
    ))

    story.append(Paragraph("(C) Marketing de afiliados — você divulga e recebe comissões", h2_style))
    story.append(Paragraph(
        "No marketing de afiliados, você <b>divulga plataformas e recebe comissões</b> quando pessoas indicadas por você "
        "realizam ações elegíveis, conforme as condições de cada programa (CPA, Revenue Share ou modelos híbridos). "
        "A comissão depende das regras do programa e da atividade dos indicados. Indicar não garante comissões.",
        body_style
    ))

    story.append(Paragraph("Não confunda os conceitos", h2_style))
    story.append(Paragraph("• <b>Faturamento</b> não é lucro.", bullet_style))
    story.append(Paragraph("• <b>Lucro de uma operação</b> não é o mesmo que <b>retorno de um investimento</b>.", bullet_style))
    story.append(Paragraph("• <b>Retorno de uma operação</b> não é o mesmo que <b>comissão de afiliado</b>.", bullet_style))
    story.append(Paragraph("• <b>Comissão de afiliado</b> não é ganho de trading.", bullet_style))
    story.append(Spacer(1, 6))
    story.append(Paragraph(
        "Cada modelo tem riscos, regras e formas de remuneração diferentes. Entenda cada um separadamente antes de "
        "decidir onde você vai atuar.",
        body_style
    ))

    story.append(PageBreak())

    # ==================== CAPÍTULO ROYAL BINARY ====================
    story.append(Paragraph("CAPÍTULO ROYAL BINARY — PLATAFORMAS DE INVESTIMENTOS E OPERAÇÃO POR TRADERS", title_style))
    story.append(HRFlowable(width="100%", thickness=1.5, color=accent_green, spaceBefore=4, spaceAfter=12))

    story.append(Paragraph(
        "<b>Categoria própria:</b> esta seção trata de uma plataforma de investimentos e operação por traders. "
        "A <b>Royal Binary não é uma corretora</b> e não deve ser apresentada como tal. Ela é apresentada aqui em "
        "categoria separada das corretoras dos capítulos anteriores.",
        body_style
    ))
    story.append(Paragraph(
        "Conheça a Royal Binary, uma plataforma de investimentos que apresenta um modelo de operação realizado por "
        "traders profissionais, além de oferecer oportunidades de parceria por meio de seu programa de afiliados.",
        body_style
    ))

    story.append(Paragraph("(A) Modelo de investimento", h2_style))
    story.append(Paragraph(
        "A Royal Binary apresenta um modelo de operação realizado por traders profissionais. Os detalhes operacionais — "
        "regras, condições, retiradas, taxas e eventuais proteções — <b>devem ser confirmados nos canais oficiais da "
        "plataforma</b> antes de qualquer decisão. Os detalhes das seções (C), (D) e (E) abaixo vêm da apresentação "
        "oficial da plataforma. Este material não afirma proteção de capital e não promete lucro garantido.",
        body_style
    ))
    story.append(Paragraph(
        "Antes de criar conta ou compartilhar dados, confirme domínio, termos, política de privacidade, suporte, "
        "custos, instrumentos disponíveis, restrições locais e entidade legal diretamente em fontes oficiais.",
        body_style
    ))
    story.append(Paragraph(
        "<b>O que é Copy Trading?</b> É uma modalidade em que operações de outro participante são replicadas, "
        "automaticamente ou após configuração, na conta de quem acompanha. A cópia pode diferir por preço, horário, "
        "tamanho, liquidez, latência, saldo ou configurações. Copiar não transfere a responsabilidade nem torna a "
        "estratégia segura. Um histórico pode ser curto, seletivo, demonstrativo ou não representar a experiência "
        "futura. Verifique como os dados são calculados, perdas máximas, alavancagem, taxas e conflitos de interesse. "
        "Resultados passados não garantem resultados futuros.",
        body_style
    ))

    story.append(Paragraph("(B) Programa de afiliados", h2_style))
    story.append(Paragraph(
        "A Royal Binary também oferece oportunidades de parceria por meio de seu programa de afiliados. Programas de "
        "indicação podem usar diferentes regras de elegibilidade e remuneração. Uma comissão pode depender de contrato, "
        "atividade elegível e outros critérios; não presuma percentual, recorrência, valor, prazo ou aprovação. "
        "Indicar pessoas não garante comissões nem deve envolver pressão, omissão de risco ou alegações de lucro.",
        body_style
    ))
    story.append(Paragraph(
        "<b>Fonte dos detalhes abaixo:</b> apresentação oficial da Royal Binary, enviada pelo responsável do projeto "
        "em dezembro de 2026. Condições podem mudar — confirme sempre nos canais oficiais antes de qualquer decisão.",
        body_style
    ))
    story.append(Paragraph(
        "<b>Fundador:</b> Sidnei Oliveira, trader desde 2019 e ex-sargento da Aeronáutica. Segundo a apresentação "
        "oficial, ele deixou a carreira militar em 2021 para se dedicar integralmente ao mercado financeiro, como "
        "trader e gestor de capital.",
        body_style
    ))

    story.append(Paragraph("(C) Planos de investimento — segundo a apresentação oficial", h2_style))
    story.append(Paragraph(
        "A divisão de lucros é de 50% para o investidor e 50% para a empresa, e os saques de rentabilidade acontecem "
        "nos dias 1 e 15 de cada mês.",
        body_style
    ))
    planos_data = [
        [
            Paragraph("<b>Plano</b>", table_header_style),
            Paragraph("<b>Rentabilidade informada*</b>", table_header_style),
            Paragraph("<b>Prazo</b>", table_header_style),
            Paragraph("<b>Investimento</b>", table_header_style),
        ],
        [
            Paragraph("<b>Light</b>", table_gold_style),
            Paragraph("55% ao mês", table_cell_style),
            Paragraph("2 meses", table_cell_style),
            Paragraph("US$ 12 a US$ 200", table_cell_style),
        ],
        [
            Paragraph("<b>Intermediário</b>", table_gold_style),
            Paragraph("60% ao mês", table_cell_style),
            Paragraph("4 meses", table_cell_style),
            Paragraph("US$ 100 a US$ 500", table_cell_style),
        ],
        [
            Paragraph("<b>Avançado</b>", table_gold_style),
            Paragraph("67% ao mês", table_cell_style),
            Paragraph("12 meses", table_cell_style),
            Paragraph("US$ 400 a US$ 3.000", table_cell_style),
        ],
    ]
    planos_table = Table(planos_data, colWidths=[3.6 * cm, 4.6 * cm, 2.6 * cm, 7.2 * cm])
    planos_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), table_header_bg),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [bg_surface, bg_elevated]),
        ('GRID', (0,0), (-1,-1), 0.5, border_slate),
        ('BOX', (0,0), (-1,-1), 1, border_slate),
        ('TOPPADDING', (0,0), (-1,-1), 4.5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4.5),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(planos_table)
    story.append(Paragraph(
        "*Aviso da própria apresentação: os planos seguem uma política de rentabilidade variável, baseada no "
        "desempenho real do mercado. Os retornos podem variar conforme as condições econômicas e operacionais e "
        "<b>não são garantidos</b>. Rentabilidade informada não é promessa de ganho, e o capital investido pode ser "
        "perdido.",
        body_style
    ))

    story.append(Paragraph("(D) Programa de Gerentes — como ser afiliado e crescer a rede", h2_style))
    story.append(Paragraph(
        "O Programa de Gerentes Parceiros recompensa quem indica novos investidores. Para participar, o interessado "
        "acessa a aba \"Seja Nosso Sócio\", preenche o formulário de inscrição e passa por uma análise de perfil — "
        "segundo o material, apenas pessoas comprometidas e alinhadas com os valores da empresa são aprovadas.",
        body_style
    ))
    story.append(Paragraph(
        "<b>Gerente Júnior — 7%</b> sobre todos os contratos ativos originados por ele. Requisito: aprovação no "
        "programa e primeiro contrato ativo.",
        bullet_style
    ))
    story.append(Paragraph(
        "<b>Gerente Black — 9%</b> sobre todos os contratos ativos aportados diretamente por ele. Requisito: atingir "
        "US$ 20.000 em contratos ativos.",
        bullet_style
    ))
    story.append(Paragraph(
        "<b>Comissão indireta:</b> 3% sobre os contratos ativos dos gerentes diretos, com 2%, 2% e 1,5% nos níveis "
        "seguintes, conforme a tabela do material oficial.",
        bullet_style
    ))
    story.append(Paragraph(
        "<b>Pagamentos:</b> comissões pagas às sextas-feiras, com processamento em até 3 dias úteis. Taxa de saque: "
        "3% (Pix ou criptomoeda).",
        bullet_style
    ))
    story.append(Paragraph(
        "O material da plataforma traz simulações de comissionamento que pressupõem que cada indicado traga novos "
        "contratos em todos os níveis. São simulações, não resultados garantidos: a comissão real depende de "
        "contratos ativos reais, das regras do programa e da análise de perfil.",
        body_style
    ))

    story.append(Paragraph("(E) Cursos e ferramentas", h2_style))
    story.append(Paragraph(
        "<b>Curso Básico — gratuito:</b> fundamentos essenciais e primeiros passos práticos.",
        bullet_style
    ))
    story.append(Paragraph(
        "<b>Curso Avançado — R$ 500:</b> técnicas avançadas e estratégias aplicáveis.",
        bullet_style
    ))
    story.append(Paragraph(
        "<b>Mentoria Premium — R$ 5.000:</b> acompanhamento direto e personalizado, com 50% de comissão nas "
        "mentorias vendidas por você.",
        bullet_style
    ))
    story.append(Paragraph(
        "<b>Royal A.I. — R$ 120/mês:</b> ferramenta de inteligência artificial que, segundo o material, opera "
        "automaticamente em opções binárias na conta do usuário. O material afirma assertividade média de 93,5% — "
        "afirmação da empresa, não verificada por este projeto. Assertividade afirmada não garante resultados futuros.",
        bullet_style
    ))

    story.append(Paragraph("Links oficiais da Royal Binary:", h2_style))
    royal_data = [
        [
            Paragraph("<b>Recurso</b>", table_header_style),
            Paragraph("<b>Link Oficial (Clique para abrir)</b>", table_header_style)
        ],
        [
            Paragraph("<b>Cadastro</b>", table_gold_style),
            Paragraph('<link href="https://app.royalbinary.io/en/auth/sign-up?ref=chefe"><font color="#38bdf8"><u>app.royalbinary.io (Cadastro com link de indicação)</u></font></link>', link_style)
        ],
        [
            Paragraph("<b>Site com informações</b>", table_gold_style),
            Paragraph('<link href="https://royalbinary-lp.vercel.app/?r=aHR0cHM6Ly9hcHAucm95YWxiaW5hcnkuaW8vcHQtQlIvYXV0aC9zaWduLXVwP3JlZj1jaGVmZQ"><font color="#38bdf8"><u>royalbinary-lp.vercel.app (Página informativa)</u></font></link>', link_style)
        ],
        [
            Paragraph("<b>Apresentação (Drive)</b>", table_gold_style),
            Paragraph('<link href="https://drive.google.com/drive/folders/1U7nH709b5EvmAyaVhzHUGsGtEXm2gKo3?usp=sharing"><font color="#38bdf8"><u>drive.google.com (Apresentação da plataforma)</u></font></link>', link_style)
        ],
    ]
    royal_table = Table(royal_data, colWidths=[4.5 * cm, 13.5 * cm])
    royal_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), table_header_bg),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [bg_surface, bg_elevated]),
        ('GRID', (0,0), (-1,-1), 0.5, border_slate),
        ('BOX', (0,0), (-1,-1), 1, border_slate),
        ('TOPPADDING', (0,0), (-1,-1), 4.5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4.5),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(royal_table)
    story.append(Spacer(1, 10))

    story.append(Paragraph("Vídeos indicados:", h2_style))
    story.append(Paragraph("• Como começar na Royal Binary: <link href='https://youtu.be/w8OpK9lh2wE'><font color='#38bdf8'><u>youtu.be/w8OpK9lh2wE</u></font></link>", bullet_style))
    story.append(Paragraph("• \"Ganhar dinheiro no automático?\" — vídeo indicado: <link href='https://youtu.be/fYydBf3lunk'><font color='#38bdf8'><u>youtu.be/fYydBf3lunk</u></font></link>", bullet_style))
    story.append(Paragraph("• Sistema de renda residual: <link href='https://youtu.be/tz6vzZj7pQA'><font color='#38bdf8'><u>youtu.be/tz6vzZj7pQA</u></font></link>", bullet_style))
    story.append(Paragraph("• Vídeo-aula — Como ser gerente na Royal Binary e crescer sua rede (live do FP Trader): <link href='https://youtu.be/fDq93MeBCPU'><font color='#38bdf8'><u>youtu.be/fDq93MeBCPU</u></font></link>", bullet_style))
    story.append(Paragraph("• Playlist Royal Binary: <link href='https://www.youtube.com/playlist?list=PLPbHMc5960kCK0Jz17VnBq3ieKhwOxYJD'><font color='#38bdf8'><u>youtube.com/playlist — Royal Binary</u></font></link>", bullet_style))

    story.append(Paragraph("Tutorial de cadastro — Royal Binary", h2_style))
    story.append(Paragraph("<b>Etapa 1 — Confirme o endereço.</b> Abra o link de cadastro indicado acima e verifique cuidadosamente o domínio. Se houver redirecionamentos inesperados ou dúvidas, pare e procure o canal oficial.", bullet_style))
    story.append(Paragraph("<b>Etapa 2 — Leia as condições.</b> Revise termos, política de privacidade, elegibilidade por país, riscos, custos e processo de verificação antes de enviar informações.", bullet_style))
    story.append(Paragraph("<b>Etapa 3 — Proteja sua conta.</b> Use senha exclusiva e autenticação adicional se oferecida. Não forneça senha, código de verificação ou frase de recuperação a terceiros.", bullet_style))
    story.append(Paragraph("<b>Etapa 4 — Confirme informações.</b> Forneça apenas dados verdadeiros pelos formulários oficiais. Não envie documentos por mensagens não verificadas.", bullet_style))
    story.append(Paragraph("<b>Etapa 5 — Pare antes de depositar.</b> Cadastro não exige que você negocie. Só considere qualquer movimentação depois de entender produto, termos, riscos e meios de retirada.", bullet_style))

    # Print real 1 — tela de cadastro da Royal Binary (captura real da página pública)
    royal_print_path = os.path.join(base_dir, "prints", "print-royalbinary-cadastro.png")
    if os.path.exists(royal_print_path):
        story.append(Image(royal_print_path, width=16.5 * cm, height=11.6 * cm))
        story.append(Paragraph("Captura real da tela pública de criação de conta da Royal Binary, em 08/12/2026 — acesse pelo link oficial do projeto.", ParagraphStyle('CaptionRoyal', parent=styles['Normal'], fontName='Helvetica-Oblique', fontSize=8.5, leading=12, textColor=text_muted, spaceBefore=3, spaceAfter=10)))

    # Print real 2 — painel da Royal Binary após o login (print real do autor, dados pessoais ocultos)
    royal_panel_path = os.path.join(base_dir, "prints", "print-royalbinary-painel.png")
    if os.path.exists(royal_panel_path):
        story.append(Image(royal_panel_path, width=16.5 * cm, height=8.8 * cm))
        story.append(Paragraph("Print real do painel da Royal Binary após o login, enviado pelo autor em 08/12/2026 — saldo, dados de rentabilidade e nomes de outros usuários ocultos por privacidade.", ParagraphStyle('CaptionRoyal2', parent=styles['Normal'], fontName='Helvetica-Oblique', fontSize=8.5, leading=12, textColor=text_muted, spaceBefore=3, spaceAfter=10)))

    # Box Capturas pendentes (espaço para print real 3)
    prints_data = [[
        Paragraph("<b>Captura pendente — espaço reservado para print real da plataforma, a ser enviado pelo autor:</b> os prints 1 (tela de cadastro da Royal Binary) e 2 (painel após o login, com dados pessoais ocultos) já estão incluídos acima. Inserir aqui apenas screenshots reais da plataforma, após remover dados pessoais. O projeto não usa prints falsos de saldos, depósitos, saques ou resultados — nenhum print deste tipo será incluído.<br/><br/><b>[ESPAÇO PARA PRINT REAL 3 — área de indicação/afiliados, se aplicável (print real, a ser enviado pelo autor)]</b>", callout_green_text)
    ]]
    prints_table = Table(prints_data, colWidths=[18 * cm])
    prints_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), dica_bg),
        ('BOX', (0,0), (-1,-1), 1, dica_border),
        ('LEFTPADDING', (0,0), (-1,-1), 12),
        ('RIGHTPADDING', (0,0), (-1,-1), 12),
        ('TOPPADDING', (0,0), (-1,-1), 7),
        ('BOTTOMPADDING', (0,0), (-1,-1), 7),
    ]))
    story.append(prints_table)

    story.append(PageBreak())

    # SALA DE SINAIS
    story.append(Paragraph("SALA DE SINAIS — FP TRADER | SINAIS AO VIVO", h2_style))
    story.append(Paragraph(
        "A sala de sinais do projeto é o canal no Telegram <link href='https://t.me/FPTraderSinais'><font color='#38bdf8'><u>FP TRADER | SINAIS AO VIVO (t.me/FPTraderSinais)</u></font></link>. "
        "Lá são publicados os sinais ao vivo do projeto, com ativo, direção (COMPRA ou VENDA), horário de entrada, expiração e resultado (WIN ou LOSS), além do resumo de cada sessão. "
        "Os sinais usam a leitura SMC + ICT do projeto e são para opções binárias. <b>Sinais não são garantia de lucro.</b> Opções binárias são de altíssimo risco: você pode perder todo o valor investido em uma operação. "
        "Treine na conta demo antes de operar com dinheiro real e nunca opere com dinheiro que você não pode perder.",
        body_style
    ))
    story.append(Spacer(1, 6))

    # CONTATOS OFICIAIS
    story.append(Paragraph("CONTATOS OFICIAIS & COMUNIDADE", h2_style))
    contatos_data = [
        [
            Paragraph("✈️ <b>Telegram:</b>", table_cyan_style),
            Paragraph('<link href="https://t.me/chefe_fp_vieira"><font color="#38bdf8"><u>@chefe_fp_vieira (Mensagem direta no Telegram)</u></font></link>', link_style)
        ],
        [
            Paragraph("✈️ <b>Telegram:</b>", table_cyan_style),
            Paragraph('<link href="https://t.me/SalaFreeIATrading"><font color="#38bdf8"><u>Sala Free IA Trading (Canal no Telegram)</u></font></link>', link_style)
        ],
        [
            Paragraph("📊 <b>Telegram:</b>", table_cyan_style),
            Paragraph('<link href="https://t.me/FPTraderSinais"><font color="#38bdf8"><u>FP TRADER | SINAIS AO VIVO (Sala de sinais no Telegram)</u></font></link>', link_style)
        ],
        [
            Paragraph("💬 <b>WhatsApp:</b>", table_green_style),
            Paragraph('<link href="https://chat.whatsapp.com/Dx87aAYzHw05Xhs38VSM0r"><font color="#38bdf8"><u>Grupo no WhatsApp (Entrar no grupo)</u></font></link>', link_style)
        ],
        [
            Paragraph("▶️ <b>YouTube:</b>", table_gold_style),
            Paragraph('<link href="https://www.youtube.com/@chefe_fp_vieira"><font color="#38bdf8"><u>@chefe_fp_vieira (Canal no YouTube)</u></font></link>', link_style)
        ],
        [
            Paragraph("📸 <b>Instagram:</b>", table_green_style),
            Paragraph('<link href="https://instagram.com/f.vieiraaaa"><font color="#38bdf8"><u>@f.vieiraaaa (Siga e envie direct no Instagram)</u></font></link>', link_style)
        ],
    ]
    contatos_table = Table(contatos_data, colWidths=[4.8 * cm, 13.2 * cm])
    contatos_table.setStyle(TableStyle([
        ('ROWBACKGROUNDS', (0,0), (-1,-1), [bg_surface, bg_elevated]),
        ('GRID', (0,0), (-1,-1), 0.5, border_slate),
        ('BOX', (0,0), (-1,-1), 1, border_slate),
        ('TOPPADDING', (0,0), (-1,-1), 4.5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4.5),
        ('LEFTPADDING', (0,0), (-1,-1), 8),
    ]))
    story.append(contatos_table)
    story.append(Spacer(1, 10))

    # Acompanhamento do projeto — sem coleta de e-mails
    story.append(Paragraph(
        "Para acompanhar atualizações do projeto, entre nos canais oficiais (<link href='https://t.me/chefe_fp_vieira'><font color='#38bdf8'><u>Telegram @chefe_fp_vieira</u></font></link>, "
        "<link href='https://t.me/SalaFreeIATrading'><font color='#38bdf8'><u>Telegram Sala Free IA Trading</u></font></link>, "
        "<link href='https://t.me/FPTraderSinais'><font color='#38bdf8'><u>Telegram FP TRADER | SINAIS AO VIVO</u></font></link>, "
        "<link href='https://www.youtube.com/@chefe_fp_vieira'><font color='#38bdf8'><u>YouTube @chefe_fp_vieira</u></font></link> e "
        "<link href='https://instagram.com/f.vieiraaaa'><font color='#38bdf8'><u>Instagram @f.vieiraaaa</u></font></link>). "
        "Este material não coleta nem armazena e-mails — não há cadastro neste ebook.",
        body_style
    ))

    # ==================== QUEM JÁ ESTÁ APRENDENDO ====================
    story.append(Paragraph("QUEM JÁ ESTÁ APRENDENDO", title_style))
    story.append(HRFlowable(width="100%", thickness=1.5, color=accent_green, spaceBefore=4, spaceAfter=12))

    depoimentos_data = [[
        Paragraph("<b>[ESPAÇO RESERVADO PARA DEPOIMENTOS REAIS]</b><br/><br/>Espaço reservado para depoimentos reais de quem já estuda o material ou usa as plataformas do projeto. Depoimentos só serão publicados com autorização de quem enviou. Para enviar o seu, fale pelos canais oficiais.", callout_green_text)
    ]]
    depoimentos_table = Table(depoimentos_data, colWidths=[18 * cm])
    depoimentos_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), dica_bg),
        ('BOX', (0,0), (-1,-1), 1, dica_border),
        ('LEFTPADDING', (0,0), (-1,-1), 12),
        ('RIGHTPADDING', (0,0), (-1,-1), 12),
        ('TOPPADDING', (0,0), (-1,-1), 7),
        ('BOTTOMPADDING', (0,0), (-1,-1), 7),
    ]))
    story.append(depoimentos_table)
    story.append(Spacer(1, 10))

    # ==================== PERGUNTAS FREQUENTES (FAQ) ====================
    story.append(Paragraph("PERGUNTAS FREQUENTES (FAQ)", title_style))
    story.append(HRFlowable(width="100%", thickness=1.5, color=accent_green, spaceBefore=4, spaceAfter=12))

    story.append(Paragraph("Preciso de experiência para começar?", h2_style))
    story.append(Paragraph(
        "Não. Você não precisa ter experiência para estudar o material — ele foi feito para iniciantes. Mas é preciso "
        "estudar as regras de cada plataforma e programa antes de qualquer decisão, e não há garantia de aprovação, "
        "comissões ou resultados.",
        body_style
    ))

    story.append(Paragraph("Este projeto é golpe?", h2_style))
    story.append(Paragraph(
        "Não há nenhuma promessa de lucro garantido neste projeto — e desconfie de qualquer pessoa que prometa isso. "
        "O Millionaire Affiliate Traders é um projeto educativo sobre marketing de afiliados e plataformas financeiras. "
        "Alguns links são de parceria e podem gerar comissões, conforme as regras de cada programa. Antes de depositar "
        "qualquer valor em qualquer plataforma, confirme as condições nos canais oficiais e nunca invista dinheiro que "
        "você não pode perder.",
        body_style
    ))

    story.append(Paragraph("Preciso de dinheiro para começar?", h2_style))
    story.append(Paragraph(
        "Não, para estudar o material. O ebook é gratuito. Para operar no mercado financeiro, é preciso capital "
        "próprio — e existe risco real de perder parte ou todo o valor. Como afiliado, é possível começar divulgando "
        "os programas sem operar, mas as comissões dependem das regras de cada programa e não há garantia de aprovação "
        "nem de remuneração.",
        body_style
    ))

    story.append(Paragraph("Onde acompanho os sinais ao vivo?", h2_style))
    story.append(Paragraph(
        "Na sala de sinais no Telegram — <link href='https://t.me/FPTraderSinais'><font color='#38bdf8'><u>FP TRADER | SINAIS AO VIVO (t.me/FPTraderSinais)</u></font></link>. "
        "Lá são publicados os sinais ao vivo do projeto, com entrada, expiração e resultado. Sinais não são garantia de lucro: "
        "opções binárias são de altíssimo risco, você pode perder todo o valor investido. Treine na conta demo antes de operar com dinheiro real.",
        body_style
    ))

    story.append(Paragraph("Quanto tempo leva para ver resultados?", h2_style))
    story.append(Paragraph(
        "Não existe prazo garantido. Resultados — quando existem — dependem do estudo, da consistência, da qualidade "
        "da divulgação e das regras de cada programa e plataforma. Quem promete resultado em um prazo certo está "
        "vendendo uma ilusão: o objetivo deste guia é ensinar o caminho, não prometer a chegada.",
        body_style
    ))
    story.append(Spacer(1, 10))

    # AVISO DE TRANSPARÊNCIA (texto exato) + AVISO LEGAL FINAL
    aviso_final = (
        "<b>AVISO DE TRANSPARÊNCIA:</b> O Millionaire Affiliate Traders é um projeto educativo sobre marketing de "
        "afiliados, subafiliados e plataformas financeiras. Alguns links disponibilizados neste material são links de "
        "parceria. O responsável pelo projeto poderá receber comissões quando usuários realizarem ações elegíveis por "
        "meio desses links, conforme as regras de cada programa. A existência de uma parceria comercial não representa "
        "recomendação de investimento.<br/><br/>"
        "<b>AVISO LEGAL:</b> Este material tem finalidade estritamente educativa e informativa. "
        "Não representa recomendação de investimento, aconselhamento financeiro ou garantia de rentabilidade. "
        "Os mercados de Opções Binárias, Forex e Criptomoedas envolvem risco real de perda do capital investido. "
        "Os links contêm códigos de afiliado pelos quais o autor poderá receber comissões. "
        "A manchete de R$ 20.000 por semana é uma pergunta, não promessa, estimativa ou resultado verificado. "
        "Resultados passados não garantem resultados futuros."
    )
    aviso_box_data = [[Paragraph(aviso_final, callout_text)]]
    aviso_box = Table(aviso_box_data, colWidths=[18 * cm])
    aviso_box.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), alerta_bg),
        ('BOX', (0,0), (-1,-1), 1, alerta_border),
        ('LEFTPADDING', (0,0), (-1,-1), 8),
        ('RIGHTPADDING', (0,0), (-1,-1), 8),
        ('TOPPADDING', (0,0), (-1,-1), 6),
        ('BOTTOMPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(aviso_box)

    # Build Document com tema escuro (onFirstPage e onLaterPages)
    doc.build(
        story,
        canvasmaker=NumberedCanvas,
        onFirstPage=draw_dark_background,
        onLaterPages=draw_dark_background
    )
    print("PDF successfully generated at:", pdf_filename)


if __name__ == "__main__":
    build_pdf()
