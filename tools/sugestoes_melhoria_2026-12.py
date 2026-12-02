import io
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image, PageBreak, KeepTogether)

NAVY = colors.HexColor("#1B2A41"); LAR = colors.HexColor("#C65911"); AZ = colors.HexColor("#1A9DB8")
CINZA = colors.HexColor("#EDEDED"); TXT = colors.HexColor("#222222"); SUB = colors.HexColor("#555555")
VERDE, VERM, AMAR = "#33994D", "#CC4033", "#E0A526"

def eur(v): return f"{v:,.2f} €".replace(",", " ").replace(".", ",")

# ---- dados do report (20/10 a 01/12/2026) ----
inv = {"BodyConcept": 230.20 + 809.52 + 31.79, "DepilConcept": 122.18 + 465.08 + 57.41}
leads = {"BodyConcept": (48, 16, 7, 25), "DepilConcept": (12, 4, 8, 0)}  # total, válidas, por verificar, spam
origem = {  # (total, válidas, por verificar, spam, investimento)
 "Google Ads · BodyConcept": (36, 8, 5, 23, 148.33 + 588.33 + 19.13),
 "Meta · BodyConcept": (6, 4, 2, 0, 81.87 + 221.19 + 12.66),
 "Orgânico · BodyConcept": (6, 4, 0, 2, 0),
 "Meta · DepilConcept": (7, 0, 7, 0, 122.18 + 465.08 + 36.54),
 "Orgânico · DepilConcept": (3, 3, 0, 0, 0),
 "Google Ads · DepilConcept": (1, 1, 0, 0, 8.58),
 "LinkedIn · DepilConcept": (1, 0, 1, 0, 12.29),
}
tot_inv = sum(inv.values()); tot_leads = 60; tot_val = 20; tot_spam = 25; tot_pv = 15
ingles = 47.584 + 23.0774 + 6.4 + 7.81 + 2.05 + 3.11; ingles_cl = 45 + 21 + 9 + 3 + 2 + 1
fr_inv = 151.0017 + 18.6294 + 2.33; fr_cl = 167 + 14 + 1

st = lambda n, **k: ParagraphStyle(n, **k)
H1 = st("h1", fontName="Helvetica-Bold", fontSize=20, textColor=NAVY, leading=24, spaceAfter=2 * mm)
SUBT = st("sub", fontName="Helvetica", fontSize=10, textColor=SUB, spaceAfter=6 * mm)
H2 = st("h2", fontName="Helvetica-Bold", fontSize=13.5, textColor=NAVY, spaceBefore=6 * mm, spaceAfter=2.5 * mm)
H3 = st("h3", fontName="Helvetica-Bold", fontSize=10.5, textColor=NAVY, spaceBefore=3 * mm, spaceAfter=1 * mm)
P = st("p", fontName="Helvetica", fontSize=9.8, textColor=TXT, leading=14, spaceAfter=2 * mm)
B = st("b", parent=P, leftIndent=5 * mm, bulletIndent=1.5 * mm, spaceAfter=1.2 * mm)
C = st("c", fontName="Helvetica", fontSize=8.8, textColor=TXT, leading=11.5)
CB = st("cb", parent=C, fontName="Helvetica-Bold")
CH = st("ch", parent=CB, textColor=colors.white)
NOTA = st("n", fontName="Helvetica-Oblique", fontSize=8.3, textColor=SUB, leading=11, spaceBefore=1.5 * mm)
KN = st("kn", fontName="Helvetica-Bold", fontSize=17, textColor=NAVY, alignment=1, leading=20)
KL = st("kl", fontName="Helvetica", fontSize=8.3, textColor=SUB, alignment=1, leading=10.5)

def bl(t): return Paragraph(t, B, bulletText="•")

def tabela(linhas, larguras, cab=NAVY, zebra=True):
    dados = [[Paragraph(str(c), CH) for c in linhas[0]]] + [[Paragraph(str(c), C) for c in l] for l in linhas[1:]]
    t = Table(dados, colWidths=larguras, repeatRows=1)
    s = [("BACKGROUND", (0, 0), (-1, 0), cab), ("VALIGN", (0, 0), (-1, -1), "TOP"),
         ("TOPPADDING", (0, 0), (-1, -1), 4), ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
         ("LINEBELOW", (0, 1), (-1, -1), 0.25, colors.HexColor("#D5D5D5"))]
    if zebra:
        s += [("BACKGROUND", (0, i), (-1, i), colors.HexColor("#F7F7F7")) for i in range(2, len(dados), 2)]
    t.setStyle(TableStyle(s)); return t

def grafico():
    nomes = list(origem)[::-1]
    fig, ax = plt.subplots(figsize=(8.2, 3.3), dpi=200)
    esq = [0] * len(nomes)
    for idx, (rot, cor) in enumerate((("Válidas", VERDE), ("Por verificar", AMAR), ("Spam / teste", VERM))):
        vals = [origem[n][idx + 1] for n in nomes]
        ax.barh(nomes, vals, left=esq, color=cor, label=rot, height=0.62)
        for y, (v, e) in enumerate(zip(vals, esq)):
            if v: ax.text(e + v / 2, y, str(v), ha="center", va="center", color="white", fontsize=8.5, fontweight="bold")
        esq = [a + b for a, b in zip(esq, vals)]
    ax.spines[["top", "right", "left"]].set_visible(False); ax.tick_params(axis="y", length=0, labelsize=9)
    ax.tick_params(axis="x", labelsize=8); ax.set_xlabel("Leads (20/10 a 01/12/2026)", fontsize=8.5)
    ax.legend(frameon=False, fontsize=8.5, loc="lower right"); ax.grid(axis="x", color="#E6E6E6", linewidth=0.7); ax.set_axisbelow(True)
    fig.tight_layout(); buf = io.BytesIO(); fig.savefig(buf, format="png"); plt.close(fig); buf.seek(0); return buf

def rodape(c, doc):
    c.saveState(); c.setFont("Helvetica", 8); c.setFillColor(SUB)
    c.drawString(18 * mm, 10 * mm, "Grupo Concept · Franchising BodyConcept e DepilConcept · Sugestões de melhoria")
    c.drawRightString(A4[0] - 18 * mm, 10 * mm, f"Digital Xperience · página {doc.page}"); c.restoreState()

def main(destino):
    doc = SimpleDocTemplate(destino, pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm, topMargin=16 * mm, bottomMargin=18 * mm,
                            title="Sugestões de melhoria · Leads de franchising Grupo Concept", author="Digital Xperience")
    L = A4[0] - 36 * mm
    el = [Paragraph("Sugestões de melhoria", H1),
          Paragraph("Captação de leads de franchising · BodyConcept e DepilConcept · dados de 20/10/2026 a 01/12/2026 · 2 de dezembro de 2026", SUBT)]

    kp = [(eur(tot_inv), "investimento total"), (str(tot_leads), "leads registadas"), (str(tot_val), "leads válidas"),
          (f"{tot_spam / tot_leads:.0%}".replace(".", ","), "das leads são spam"), (eur(tot_inv / tot_val), "custo por lead válida")]
    k = Table([[Paragraph(a, KN) for a, _ in kp], [Paragraph(b, KL) for _, b in kp]], colWidths=[L / 5] * 5)
    k.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#F3F5F8")), ("TOPPADDING", (0, 0), (-1, 0), 9),
                           ("BOTTOMPADDING", (0, 1), (-1, 1), 9), ("LINEAFTER", (0, 0), (-2, -1), 0.5, colors.white)]))
    el += [k, Spacer(1, 4 * mm)]

    el += [Paragraph("Resumo", H2),
           Paragraph(f"Em seis semanas, as duas marcas investiram {eur(tot_inv)} e registaram {tot_leads} leads, das quais só {tot_val} estão "
                     f"confirmadas como válidas. O problema principal não é o volume, é a qualidade: {tot_spam} leads são spam e {tot_pv} "
                     "continuam por verificar. As três mudanças com mais efeito são proteger os formulários contra spam, ligar os formulários "
                     "do Meta e do LinkedIn ao registo de leads, e concentrar o orçamento do Google Ads na keyword que gera conversões.", P)]

    el += [Paragraph("O que os dados mostram", H2),
           Image(grafico(), width=L, height=L * 3.3 / 8.2), Spacer(1, 2 * mm)]
    lin = [["Origem e marca", "Investimento", "Leads", "Válidas", "Por verificar", "Spam", "Custo por lead válida"]]
    for n, (t, v, pv, s, i) in origem.items():
        lin.append([n, eur(i) if i else "-", t, v, pv, s, eur(i / v) if i > 100 and v else "-"])
    el += [tabela(lin, [L * x for x in (0.30, 0.14, 0.09, 0.10, 0.13, 0.08, 0.16)]),
           Paragraph("Custo por lead válida = investimento ÷ leads confirmadas como válidas. O investimento do Google Ads DepilConcept é só do dia 01/12.", NOTA)]

    el += [Paragraph("1. Quase todo o spam veio do Google Ads, e parou quando a Performance Max foi pausada", H3),
           bl(f"O Google Ads da BodyConcept trouxe 36 leads, mas 23 são spam (64%). O custo por lead válida fica em {eur(origem['Google Ads · BodyConcept'][4] / 8)}."),
           bl("As 25 leads de spam entraram todas entre 30/10 e 13/11, quase sempre de madrugada, com emails que não batem com o nome e telefones inválidos."),
           bl("A campanha Performance Max (1_DX_BC_Max_Perf) esteve ativa até 13/11. Desde essa data não entrou mais nenhuma lead de spam: as 9 leads "
              "seguintes do Google Ads dividem-se em 5 válidas e 4 por verificar."),
           bl("A 01/12 arrancou uma Performance Max nova para a DepilConcept (115 cliques por 8,58 € no primeiro dia). Convém protegê-la antes de escalar."),

           Paragraph("2. As leads dos formulários do Meta e do LinkedIn não chegam ao registo", H3),
           bl(f"A DepilConcept investiu {eur(origem['Meta · DepilConcept'][4])} no Meta e a plataforma indica 7 leads, mas nenhuma tem linha no registo de leads. "
              "Não há nome nem contacto, por isso a equipa não as consegue trabalhar."),
           bl("O mesmo aconteceu com a primeira lead do LinkedIn (01/12) e com uma lead do Meta da BodyConcept (30/11)."),
           bl("Enquanto isto não estiver resolvido, o investimento da DepilConcept no Meta não se traduz em contactos comerciais."),

           Paragraph("3. No Google Ads, \"franchising\" é a única keyword com conversões", H3),
           bl(f"\"franchising\" teve {fr_cl} cliques, {eur(fr_inv)} de investimento e 7 conversões. Nenhuma outra keyword converteu."),
           bl(f"As keywords em inglês (\"franchise opportunities 2026\", \"best franchise opportunities\", \"top 10 franchises\") gastaram {eur(ingles)} "
              f"em {ingles_cl} cliques sem nenhuma conversão. \"franquia\" gastou 24,58 € também sem conversões."),
           bl("Nas campanhas de pesquisa, 214,72 € (42% do investimento) e 6 das 13 conversões não estão associados a nenhuma keyword. "
              "São 548 cliques a 0,39 € cada, um custo típico de rede de display ou de parceiros de pesquisa; convém confirmar nas definições de rede."),
           bl("Todas as keywords estão em correspondência ampla, o que abre a porta a pesquisas pouco relevantes."),

           Paragraph("4. O orgânico tem a melhor qualidade, mas quase não tem tráfego", H3),
           bl("Vieram do orgânico 9 leads, 7 delas válidas, com apenas 51 sessões orgânicas nas seis semanas."),
           bl("No Google, os sites de franchising aparecem sobretudo em pesquisas de clientes finais (\"bodyconcept viseu\", \"depilconcept corroios\"), "
              "não em pesquisas de quem quer abrir um negócio. \"franchising estetica\" só teve 4 impressões."),

           Paragraph("5. Uma em cada quatro leads está por validar", H3),
           bl(f"{tot_pv} das {tot_leads} leads estão \"por verificar\". A coluna de estado do registo não é preenchida desde meados de novembro, "
              "o que impede calcular o custo real por lead válida."),
           bl("O formulário Meta da BodyConcept (4A_Body_Leads_Diretas) é a exceção positiva: 4 das 6 leads estão válidas.")]

    el += [PageBreak(), Paragraph("Sugestões de melhoria", H2),
           Paragraph("Ordenadas por prioridade. As de prioridade alta resolvem perdas que já estão a acontecer; as restantes melhoram o rendimento do investimento.", P)]
    sug = [["#", "Sugestão", "Porquê", "Quem"],
     ["1", "<b>Proteger os formulários dos sites contra spam.</b> Ativar reCAPTCHA v3 e um campo-armadilha (honeypot), e validar o telemóvel "
           "(9 dígitos, começar por 9 ou indicativo 351).", "25 leads de spam em 15 dias, quase todas com telefone inválido. Evita que voltem com a Performance Max da DepilConcept.", "Site / agência"],
     ["2", "<b>Ligar os formulários do Meta e do LinkedIn ao registo de leads.</b> Cada lead deve criar automaticamente uma linha com nome, email, "
           "telefone e origem (por exemplo com o Zapier, que já está em uso).", "9 leads de formulário sem contacto disponível, incluindo as 7 da DepilConcept no Meta.", "Agência"],
     ["3", "<b>Validar as leads em 48 horas.</b> Preencher sempre a coluna de estado do registo (ativo, a validar, inativo/spam) e acrescentar um "
           "motivo quando a lead não tem qualidade.", "15 leads por verificar; sem estado não se sabe o custo real por lead válida.", "Equipa Grupo Concept"],
     ["4", "<b>Limpar as keywords do Google Ads.</b> Pausar as keywords em inglês e \"franquia\"; passar \"franchising\" para correspondência de "
           "expressão; acrescentar \"franchising estética\", \"abrir clínica de estética\" e \"franchising depilação laser\"; rever os termos de pesquisa e criar negativas; confirmar se as campanhas de pesquisa estão a servir na rede de display e nos parceiros de pesquisa.",
           f"{eur(ingles + 24.58)} gastos em keywords sem conversões e 214,72 € sem keyword atribuída.", "Agência"],
     ["5", "<b>Medir conversões por lead válida.</b> Importar para o Google Ads e para o Meta as leads marcadas como válidas (conversões offline), "
           "para as campanhas otimizarem para qualidade e não para visitas à página de obrigado.", "A Performance Max registou 26 conversões no mesmo período em que entraram as 25 leads de spam.", "Agência"],
     ["6", "<b>Acompanhar de perto a Performance Max da DepilConcept.</b> Manter o orçamento em 7 €/dia até haver leads validadas, excluir "
           "posicionamentos de baixa qualidade e pausar se o padrão de spam se repetir.", "Custo por clique de 0,07 € no primeiro dia sugere tráfego de rede de display.", "Agência"],
     ["7", "<b>Reforçar o que está a funcionar.</b> Subir gradualmente o orçamento do formulário Meta da BodyConcept e testar o mesmo formato "
           "(formulário com perguntas de capital e prazo) na DepilConcept.", "4 leads válidas em 6, com o custo por lead válida mais baixo entre os canais pagos.", "Agência"],
     ["8", "<b>Trabalhar o SEO de franchising.</b> Criar páginas para \"franchising estética\", \"quanto custa abrir um franchising\" e "
           "\"rentabilidade\", e ligar os sites principais das marcas às páginas de franchising.", "O orgânico converte 7 leads válidas em 51 sessões, mas quase não recebe pesquisas de investidores.", "Agência / site"],
     ["9", "<b>Responder à lead em minutos.</b> Email e WhatsApp automáticos de confirmação com o dossier de franchising e um link para marcar reunião; "
           "passar o registo para um CRM com fases do funil.", "Leads de franchising arrefecem depressa; o CRM permite medir reuniões e contratos por origem.", "Agência / equipa"],
     ["10", "<b>Limpar a medição.</b> Excluir tráfego interno e de testes no GA4 e marcar todos os anúncios com UTM, incluindo o LinkedIn.",
            "Sessões do Tag Assistant e tráfego sem origem dificultam a atribuição das leads ao canal certo.", "Agência"]]
    t = tabela(sug, [L * x for x in (0.05, 0.47, 0.32, 0.16)])
    t.setStyle(TableStyle([("BACKGROUND", (0, 1), (0, 3), colors.HexColor("#F8CBAD")), ("BACKGROUND", (0, 4), (0, 7), colors.HexColor("#FCE9B8")),
                           ("BACKGROUND", (0, 8), (0, 10), colors.HexColor("#CDEEF4")), ("ALIGN", (0, 0), (0, -1), "CENTER")]))
    el += [t, Paragraph("Prioridade: 1 a 3 alta (laranja), 4 a 7 média (amarelo), 8 a 10 de fundo (azul).", NOTA)]

    el += [KeepTogether([Paragraph("Orçamento diário atual", H2),
           Paragraph("Os orçamentos ativos a 2 de dezembro somam 39 € por dia (cerca de 1 170 € por mês). A DepilConcept tem a maior fatia, "
                     "mas é a marca em que as leads do Meta e do LinkedIn ainda estão todas por validar.", P),
           tabela([["Origem", "BodyConcept", "DepilConcept", "Sugestão"],
                   ["Meta", "8,00 €", "7,00 €", "Manter na DepilConcept até a ligação ao registo estar feita; depois reavaliar."],
                   ["Google Ads", "7,00 €", "7,00 €", "BodyConcept: concentrar em \"franchising\". DepilConcept: não subir antes de validar leads."],
                   ["LinkedIn", "-", "10,00 €", "Avaliar ao fim de 2 semanas; é o canal com o clique mais caro (4,10 €)."],
                   ["Total", "15,00 €", "24,00 €", ""]], [L * x for x in (0.16, 0.15, 0.15, 0.54)])])]

    el += [KeepTogether([Paragraph("Próximos 30 dias", H2),
           bl("<b>Semana 1:</b> proteção anti-spam nos formulários, ligação dos formulários Meta e LinkedIn ao registo, limpeza das keywords."),
           bl("<b>Semana 2:</b> validação das 15 leads por verificar e rotina de validação em 48 horas; resposta automática às leads."),
           bl("<b>Semanas 3 e 4:</b> conversões offline com leads válidas, primeiro balanço do LinkedIn e da Performance Max da DepilConcept, plano de conteúdos SEO."),
           Paragraph("Objetivo para o próximo report mensal: spam abaixo de 10% das leads, nenhuma lead por verificar há mais de 48 horas e custo por "
                     "lead válida medido em todos os canais.", P),
           Paragraph("Fontes: Meta Ads, Google Ads, LinkedIn Ads, GA4, Search Console e registo de leads. As leads por verificar podem vir a ser "
                     "válidas ou spam, por isso o custo por lead válida é um valor máximo.", NOTA)])]
    doc.build(el, onFirstPage=rodape, onLaterPages=rodape)

if __name__ == "__main__":
    import sys; main(sys.argv[1])
