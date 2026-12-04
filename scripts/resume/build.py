"""Single source for the résumé (EN + PT).

Writes EN.html / PT.html (print.mjs turns them into the PDFs) and the
`html` field of src/content/pages/resume.{en,pt}.json (the /resume page),
so the PDF and the site never drift apart again.

2026-12-04 rewrite: two pages, product work first, one line per older role,
no SEO/web-ops filler, no contract-type filter in the header. Figures are
only the ones Dhiego confirmed (see cv.md): ~70% config time and 5x unit
setup (Instivo tests), +6% checkout (MedMe), 5x leads / -40% bounce
(Selo H), ~100% organic traffic (Fiter), up to 70% front-end delivery.
"""
import html, json, os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
e = html.escape

LINKS = [('Portfolio', 'https://cristofolini.site/'), ('LinkedIn', 'https://linkedin.com/in/dhiego-cristofolini')]

DATA = {
 'EN': {
  'lang': 'en',
  'tag': 'Senior Product Designer · B2B SaaS & Healthtech · Complex flows, design systems, conversion',
  'contact': ['dhiegopiresc@gmail.com', '+55 41 99628 9002', 'Curitiba, Brazil', 'Remote'],
  'h': ['Links', 'Summary', 'Experience', 'Skills', 'Languages', 'Education'],
  'summary': [
   "Senior Product Designer with 7 years on B2B SaaS and healthtech products. I turn complex business rules and sensitive flows (scheduling, identity checks, held payments, multi-unit permissions) into flows people actually finish, working inside cross-functional teams of 5 to 10 with product and engineering.",
   "Results: ~70% less configuration time in usability tests (Instivo), +6% checkout conversion in the first month (MedMe), +65% conversion and 5x more leads in 30 days (Selo H). I build token-based design systems and write enough HTML, CSS and JavaScript to ship part of the front-end myself.",
  ],
  'jobs': [
   ('Aug 2025', 'Present', 'Senior Product Designer', 'Vellumwire', 'studio', 'Independent', 'Remote', [
    "Product design for SaaS and service-business clients, working with a front-end developer: design systems, product UI, checkout and lead flows.",
    "Built a four-layer token system (Core, Palette, Brand, Semantic): re-theming a client is a one-layer change with no component rewrites, cutting front-end delivery time by up to 70%. WCAG 2.2 AA across every component.",
    "Selo H: redesigned the landing page and form flow of a certification platform in one week and wrote the front-end. +65% conversion rate, 5x more leads in 30 days, bounce rate down 40%.",
    "Fiter: set up the measurement that didn't exist, then rebuilt the site. Organic traffic up nearly 100% in three months, with a 2% conversion baseline.",
   ]),
   ('Jan 2025', 'Aug 2025', 'Senior Product Designer', 'MedMe Saúde', 'contractor', 'Contractor', 'Remote', [
    "Led the design of home and in-clinic booking for appointments and exams inside a clinic ecommerce, and worked on the ecommerce restructure. Team of 4 engineers and 3 marketing.",
    "Interviews (10+) and usability tests with patients and healthcare professionals showed the blocker was the order of decisions. Reordered booking so the clinic comes last and only clinics covering every requested service appear.",
    "Designed home-visit safety: codes exchanged at each handoff (clinic, professional, patient), identity verification, and payment held until the patient confirms the visit ended.",
    "Checkout: progressive disclosure and 20+ fields cut to 12–14, based on Baymard benchmarks. +6% conversion measured in the first month.",
    "Responsive design system for booking and clinical dashboards, web and mobile.",
   ]),
   ('Jan 2024', 'Dec 2024', 'Product Designer', 'Independent', 'consulting', 'Freelance', 'Remote', [
    "Product, web and brand projects for startups and small businesses. Built Catalise Capital's site in code and ABGI's on WordPress.",
   ]),
   ('Jun 2023', 'Dec 2023', 'Product Designer', 'Instivo', 'contractor', 'Contractor', 'Remote', [
    "Multi-unit retail SaaS: replaced six disconnected tools with a card-linked entity architecture and a four-part rule engine that lets operators set thresholds, access and restocking without IT.",
    "Usability tests with real users: ~70% less configuration time and 5x faster setup of a new unit.",
    "Designed the full docking module (scheduling, vehicles, maintenance, parking, driver assignment, inventory) and operational and managerial dashboards, across squads with other designers.",
    "Introduced a four-layer token architecture that the rest of the design team adopted. When mobile was added mid-project, the responsive layer was already in place.",
    "Led discovery interviews with retail managers alongside the PM.",
   ]),
   ('Jun 2022', 'Jun 2023', 'Product Designer', 'Nineblocks', 'contractor', 'Contractor', 'Remote', [
    "Product screens and landing pages for fan-token and NFT platforms on web and mobile, plus illustration and iconography.",
   ]),
   ('Jan 2022', 'Jun 2022', 'UI/UX Designer', 'Vega I.T.', 'contractor', 'Contractor', 'Remote', [
    "Booking portals, internal tools and a guest-facing hotel app (booking, ratings, in-room requests) with a pool of ~20 developers. Covered front-end when demand required it.",
   ]),
   ('Jun 2019', 'Dec 2021', 'Product Designer', 'Ensight', 'contractor', 'Contractor', 'On-site', [
    "Led product design from research to MVP on a team of 5 for three products: Meaple (events, ticketing, payments), QuaQ (live audience data for TV networks) and Facto (marketplace for local service professionals).",
    "Mapped 13 competitors for Meaple and validated design decisions with A/B tests before handoff. Shipped Facto's full design in one week, right after research.",
   ]),
  ],
  'skills': [
   ('Product design', "Discovery, user interviews, usability testing, A/B testing · Flows and information architecture · Interaction and visual design · Prototyping"),
   ('Design systems', "Token architecture · Component libraries and documentation · WCAG 2.2 AA · Design QA"),
   ('Collaboration', "Working with PM and engineering · Handoff specs · Mentoring junior designers · Agile / Scrum"),
   ('Front-end', "HTML, CSS, JavaScript · WordPress, Webflow"),
   ('Tools', "Figma, FigJam, ProtoPie, Framer · Maze, Hotjar, Google Analytics · Jira, Notion · Claude Code and Cursor in the design-to-code workflow"),
  ],
  'languages': "Portuguese (native) · English (C1-C2)",
  'edu': ('2013', '2017', "Bachelor's Degree in Design", "Universidade Federal de Santa Catarina (UFSC), Florianópolis, Brazil"),
  'site': {'download': 'Download CV', 'hint': 'Opens your browser\'s print dialog. Choose "Save as PDF."', 'social': 'Portfolio and links', 'present': 'Present'},
 },
 'PT': {
  'lang': 'pt-BR',
  'tag': 'Product Designer Sênior · SaaS B2B e Healthtech · Fluxos complexos, design systems, conversão',
  'contact': ['dhiegopiresc@gmail.com', '+55 41 99628 9002', 'Curitiba, Brasil', 'Remoto'],
  'h': ['Links', 'Resumo', 'Experiência', 'Habilidades', 'Idiomas', 'Formação'],
  'summary': [
   "Product Designer Sênior com 7 anos em produtos SaaS B2B e healthtech. Transformo regra de negócio complexa e fluxo sensível (agendamento, verificação de identidade, pagamento retido, permissões entre unidades) em fluxo que as pessoas conseguem terminar, trabalhando dentro de times multidisciplinares de 5 a 10 pessoas com produto e engenharia.",
   "Resultados: ~70% menos tempo de configuração em teste de usabilidade (Instivo), +6% de conversão no checkout no primeiro mês (MedMe), +65% de conversão e 5x mais leads em 30 dias (Selo H). Construo design systems baseados em tokens e escrevo HTML, CSS e JavaScript o suficiente para entregar parte do front-end eu mesmo.",
  ],
  'jobs': [
   ('Ago 2025', 'Presente', 'Product Designer Sênior', 'Vellumwire', 'studio', 'Independente', 'Remoto', [
    "Product design para clientes SaaS e de serviços, junto com um desenvolvedor front-end: design systems, UI de produto, fluxos de checkout e de captação.",
    "Construí um sistema de tokens em quatro camadas (Core, Palette, Brand, Semantic): trocar o tema de um cliente é mudança em uma camada, sem reescrever componente, reduzindo em até 70% o tempo de entrega de front-end. WCAG 2.2 AA em todo componente.",
    "Selo H: redesenhei a landing page e o fluxo de formulário de uma plataforma de certificação em uma semana e escrevi o front-end. +65% de conversão, 5x mais leads em 30 dias, bounce rate 40% menor.",
    "Fiter: implantei a medição que não existia e depois refiz o site. Tráfego orgânico quase 100% maior em três meses, com baseline de 2% de conversão.",
   ]),
   ('Jan 2025', 'Ago 2025', 'Product Designer Sênior', 'MedMe Saúde', 'contractor', 'Contrato', 'Remoto', [
    "Liderei o design do agendamento de consultas e exames, em casa ou na clínica, dentro de um ecommerce de clínicas, e participei da reestruturação do ecommerce. Time de 4 engenheiros e 3 pessoas de marketing.",
    "Entrevistas (10+) e testes de usabilidade com pacientes e profissionais de saúde mostraram que o problema era a ordem das decisões. Reordenei o agendamento: a clínica vem por último e só aparecem clínicas que fazem todos os serviços pedidos.",
    "Desenhei a segurança da visita em casa: códigos trocados em cada passagem (clínica, profissional, paciente), verificação de identidade e pagamento retido até o paciente confirmar o fim da visita.",
    "Checkout: revelação progressiva e de 20+ para 12–14 campos, com base em benchmarks Baymard. +6% de conversão medido no primeiro mês.",
    "Design system responsivo para agendamento e dashboards clínicos, web e mobile.",
   ]),
   ('Jan 2024', 'Dez 2024', 'Product Designer', 'Independente', 'consulting', 'Freelance', 'Remoto', [
    "Projetos de produto, web e marca para startups e pequenas empresas. Construí o site da Catalise Capital em código e o da ABGI em WordPress.",
   ]),
   ('Jun 2023', 'Dez 2023', 'Product Designer', 'Instivo', 'contractor', 'Contrato', 'Remoto', [
    "SaaS de varejo multiunidade: substituí seis ferramentas desconectadas por uma arquitetura de entidades ligadas por cards e um motor de regras de quatro partes que deixa o operador configurar limites, acessos e reposição sem TI.",
    "Testes de usabilidade com usuários reais: ~70% menos tempo de configuração e 5x mais rápido para ativar uma unidade nova.",
    "Desenhei o módulo completo de docking (agenda, veículos, manutenção, pátio, atrelamento de condutor, estoque) e dashboards operacionais e gerenciais, entre squads com outros designers.",
    "Introduzi uma arquitetura de tokens em quatro camadas que o resto do time de design adotou. Quando o mobile entrou no meio do projeto, a camada responsiva já estava pronta.",
    "Liderei entrevistas de discovery com gestores de varejo junto com o PM.",
   ]),
   ('Jun 2022', 'Jun 2023', 'Product Designer', 'Nineblocks', 'contractor', 'Contrato', 'Remoto', [
    "Telas de produto e landing pages para plataformas de fan tokens e NFT, web e mobile, além de ilustração e iconografia.",
   ]),
   ('Jan 2022', 'Jun 2022', 'UI/UX Designer', 'Vega I.T.', 'contractor', 'Contrato', 'Remoto', [
    "Portais de reserva, ferramentas internas e um app de hotel para o hóspede (reserva, avaliação, pedidos no quarto) com um pool de ~20 desenvolvedores. Cobri front-end quando a demanda pediu.",
   ]),
   ('Jun 2019', 'Dez 2021', 'Product Designer', 'Ensight', 'contractor', 'Contrato', 'Presencial', [
    "Liderei product design da pesquisa ao MVP, em um time de 5, para três produtos: Meaple (eventos, ingressos, pagamento), QuaQ (dados de audiência ao vivo para redes de TV) e Facto (marketplace de profissionais de serviço locais).",
    "Mapeei 13 concorrentes para o Meaple e validei decisões de design com testes A/B antes do handoff. Entreguei o design completo do Facto em uma semana, logo após a pesquisa.",
   ]),
  ],
  'skills': [
   ('Product design', "Discovery, entrevistas, teste de usabilidade, teste A/B · Fluxos e arquitetura de informação · Design de interação e visual · Prototipação"),
   ('Design systems', "Arquitetura de tokens · Bibliotecas de componentes e documentação · WCAG 2.2 AA · Design QA"),
   ('Colaboração', "Trabalho com PM e engenharia · Specs de handoff · Mentoria de designers juniores · Agile / Scrum"),
   ('Front-end', "HTML, CSS, JavaScript · WordPress, Webflow"),
   ('Ferramentas', "Figma, FigJam, ProtoPie, Framer · Maze, Hotjar, Google Analytics · Jira, Notion · Claude Code e Cursor no fluxo design-código"),
  ],
  'languages': "Português (nativo) · Inglês (C1-C2)",
  'edu': ('2013', '2017', "Bacharelado em Design", "Universidade Federal de Santa Catarina (UFSC), Florianópolis, Brasil"),
  'site': {'download': 'Baixar currículo', 'hint': 'Abre a caixa de impressão do navegador. Escolha "Salvar como PDF."', 'social': 'Portfólio e links', 'present': 'Presente'},
 },
}

CSS = """
@page { size: A4; margin: 20pt 0 26pt; }
@page :first { margin-top: 0; }
* { box-sizing: border-box; margin: 0; padding: 0; }
body { font-family: Arial, 'Liberation Sans', Helvetica, sans-serif; color: #1c1c1c; font-size: var(--fs); line-height: 1.5; }
.head { background: #1c1c1c; padding: 22pt 25.5pt 16pt; }
.head h1 { color: #fff; font-size: 20pt; line-height: 1.2; }
.head .tag { color: #c9c9cc; font-size: 9.4pt; margin-top: 6pt; }
.head .contact { color: #a9a9ad; font-size: 8.4pt; margin-top: 8pt; }
.head .contact span + span::before { content: '  ·  '; white-space: pre; }
.head .contact a { color: #e0b65c; }
main { padding: 0 25.5pt; }
h2 { font-size: 11pt; padding-bottom: 3pt; border-bottom: 1px solid #e3e3e3; margin: 14pt 0 6pt; break-after: avoid; }
a { color: #8f5f00; text-decoration: none; }
.summary p { margin-bottom: 4.5pt; }
.jobs { border-left: 1px solid #d6d6d6; margin-left: 2.5pt; }
.job { position: relative; padding-left: 12pt; margin-bottom: 7pt; break-inside: avoid; }
.job::before { content: ''; position: absolute; left: -4.6pt; top: 2.5pt; width: 6pt; height: 6pt; border: 1.6pt solid #8f5f00; border-radius: 50%; background: #fff; }
.job h3 { font-size: 9.8pt; margin-bottom: 3pt; break-after: avoid; }
.job h3 .date { color: #8f5f00; }
.job h3 .sep { color: #1c1c1c; font-weight: normal; }
.job h3 .meta { color: #7a7a7a; font-weight: normal; }
ul { list-style: none; }
li { position: relative; padding-left: 10pt; color: #333; margin-bottom: 2.6pt; break-inside: avoid; }
li::before { content: ''; position: absolute; left: 1pt; top: 0.62em; width: 2.6pt; height: 2.6pt; background: #7a7a7a; }
.job li { margin-left: 1pt; }
.skills p { margin-bottom: 2.6pt; }
.skills b { font-weight: bold; }
.edu h3 { font-size: 9.6pt; font-weight: normal; }
.edu h3 .date { color: #8f5f00; font-weight: bold; }
.edu p { font-size: 8.2pt; color: #7a7a7a; }
"""


def pdf_html(key):
    d = DATA[key]
    h = d['h']
    jobs = ''.join(
        f'<section class="job"><h3><span class="date">{e(a)} – {e(b)}</span> <span class="sep">&nbsp;|&nbsp;</span> '
        f'{e(role)}, {e(co)} <span class="meta">({e(pill)} · {e(loc)})</span></h3><ul>'
        + ''.join(f'<li>{e(x)}</li>' for x in bullets) + '</ul></section>'
        for a, b, role, co, _k, pill, loc, bullets in d['jobs'])
    skills = ''.join(f'<p><b>{e(t)}:</b> {e(s)}</p>' for t, s in d['skills'])
    contact = [f'<span>{e(c)}</span>' for c in d['contact']]
    # Portfolio link carries UTM so GA4 shows how many visits come from the PDF.
    utm = f'?utm_source=cv&utm_medium=pdf&utm_campaign=resume-2026-12&utm_content={key.lower()}'
    contact += [f'<span><a href="{u + utm if "cristofolini.site" in u else u}">{e(u.replace("https://", "").rstrip("/"))}</a></span>'
                for _l, u in LINKS]
    a, b, deg, school = d['edu']
    return f"""<!doctype html><html lang="{d['lang']}"><head><meta charset="utf-8">
<title>Dhiego Pires Cristofolini - Senior Product Designer</title>
<style>:root{{--fs:9.2pt}}{CSS}</style></head><body>
<header class="head"><h1>Dhiego Pires Cristofolini</h1>
<p class="tag">{e(d['tag'])}</p>
<p class="contact">{''.join(contact)}</p></header>
<main>
<section class="summary"><h2>{e(h[1])}</h2>{''.join(f'<p>{e(p)}</p>' for p in d['summary'])}</section>
<section><h2>{e(h[2])}</h2><div class="jobs">{jobs}</div></section>
<section class="skills"><h2>{e(h[3])}</h2>{skills}</section>
<section class="lang"><h2>{e(h[4])}</h2><ul><li>{e(d['languages'])}</li></ul></section>
<section class="edu"><h2>{e(h[5])}</h2><h3><span class="date">{e(a)} – {e(b)}</span> &nbsp;|&nbsp; {e(deg)}</h3><p>{e(school)}</p></section>
</main></body></html>"""


SVG = ('<svg aria-hidden="true" viewbox="0 0 24 24"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"></path>'
       '<polyline points="7 10 12 15 17 10"></polyline><line x1="12" x2="12" y1="15" y2="3"></line></svg>')


def section(label, inner):
    return (f'<section aria-label="{e(label)}" class="resume-section">\n<div class="container">\n'
            f'<p class="resume-section__label">{e(label)}</p>\n{inner}\n</div>\n</section>\n')


def site_html(key):
    d = DATA[key]
    s = d['site']
    h = d['h']
    meta = '\n<span>·</span>\n'.join(f'<span>{e(c)}</span>' for c in d['contact'])
    out = (f'\n<header class="resume-header">\n<div class="container">\n'
           f'<h1 class="resume-header__name">DHIEGO PIRES CRISTOFOLINI</h1>\n'
           f'<p class="resume-header__tagline">{e(d["tag"])}</p>\n'
           f'<p class="resume-header__meta">\n{meta}\n</p>\n'
           f'<div class="resume-header__actions">\n<button class="btn-shiny resume-print-btn" type="button">\n'
           f'<span class="btn-shiny-label">\n              {e(s["download"])}\n              {SVG}\n</span>\n</button>\n'
           f'<span class="resume-header__hint">{e(s["hint"])}</span>\n</div>\n</div>\n</header>\n')
    links = ''.join(f'<li>{e(l)}: <a href="{u}"' + ('' if 'cristofolini.site' in u else ' rel="noopener noreferrer" target="_blank"')
                    + f'>{u}</a></li>\n' for l, u in LINKS)
    out += section(s['social'], f'<ul class="resume-links">\n{links}</ul>')
    out += section(h[1], '\n'.join(f'<p class="resume-summary">{e(p)}</p>' for p in d['summary']))
    entries = []
    for i, (a, b, role, co, kind, pill, loc, bullets) in enumerate(d['jobs']):
        cur = ' is-current' if i == 0 else ''
        lis = ''.join(f'<li>{e(x)}</li>\n' for x in bullets)
        entries.append(
            f'<div class="timeline-entry{cur}">\n<span class="tLB timeline-entry__date">{e(a)} - {e(b)}</span>\n<div>\n'
            f'<p class="timeline-entry__role">{e(role)}</p>\n'
            f'<p class="timeline-entry__company"><span class="exp-pill exp-pill--{kind}">{e(pill)}</span><span>{e(co)} · {e(loc)}</span></p>\n'
            f'<ul class="timeline-entry__desc">\n{lis}</ul>\n</div>\n</div>\n')
    out += section(h[2], f'<div class="timeline">\n{"".join(entries)}</div>')
    groups = ''.join(f'<div class="resume-skill-group">\n<p class="resume-skill-group__label">{e(t)}</p>\n'
                     f'<p class="resume-skill-group__list">{e(x)}</p>\n</div>\n' for t, x in d['skills'])
    out += section(h[3], f'<div class="resume-skills-grid">\n{groups}</div>')
    out += section(h[4], f'<p class="resume-skill-group__list">{e(d["languages"])}</p>')
    a, b, deg, school = d['edu']
    out += section(h[5], f'<p class="resume-edu__degree">{e(a)} - {e(b)} · {e(deg)}</p>\n<p class="resume-edu__school">{e(school)}</p>')
    return out


for k in DATA:
    with open(os.path.join(HERE, f'{k}.html'), 'w', encoding='utf-8') as f:
        f.write(pdf_html(k))
    jp = os.path.join(ROOT, 'src', 'content', 'pages', f'resume.{k.lower()}.json')
    with open(jp, encoding='utf-8') as f:
        page = json.load(f)
    page['html'] = site_html(k)
    with open(jp, 'w', encoding='utf-8') as f:
        json.dump(page, f, ensure_ascii=False, indent=1)
        f.write('\n')
print('ok')
