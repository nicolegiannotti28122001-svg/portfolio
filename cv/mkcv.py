import sys, os
out = sys.argv[1]
E = lambda es, en: {'es': es, 'en': en}
D = {
 'title': E('Content & Digital Marketing · Social Media · CRM', 'Content & Digital Marketing · Social Media · CRM'),
 'contact': E('Valencia, España · +34 637 595 849 · n.i.c.o.l.e.g@outlook.es · linkedin.com/in/nicole-giannotti · <a style="color:inherit;text-decoration:none" href="https://nicolegiannotti.pages.dev"><b>nicolegiannotti.pages.dev</b></a>',
              'Valencia, Spain · +34 637 595 849 · n.i.c.o.l.e.g@outlook.es · linkedin.com/in/nicole-giannotti · <a style="color:inherit;text-decoration:none" href="https://nicolegiannotti.pages.dev"><b>nicolegiannotti.pages.dev</b></a>'),
 'profile_h': E('Perfil', 'Profile'),
 'profile': E('Perfil junior en marketing de contenidos y marketing digital, con base en turismo y hospitality y formación en Data Science. Experiencia en contenido para Instagram y eventos de comunidad (Clover) y en ventas con CRM en hotelería (Meliá). Certificada en Google Ads y Google Analytics 4. Me interesa el marketing de contenidos para marcas de turismo, viajes y estilo de vida. <b>Busco un puesto junior de Content, Social Media / Community Manager o CRM · Valencia, híbrido o remoto.</b>',
              'Junior content and digital marketing profile with a background in tourism and hospitality and training in Data Science. Experience in Instagram content and community events (Clover) and in CRM-based sales in hospitality (Meliá). Google Ads and Google Analytics 4 certified. Focused on content marketing for travel, tourism and lifestyle brands. <b>Looking for a junior role in Content, Social Media / Community Management or CRM · Valencia, hybrid or remote.</b>'),
 'exp_h': E('Experiencia', 'Experience'),
 'jobs': [
  ('2026', E('Asistente de Marketing (prácticas)', 'Marketing Assistant (internship)'), E('Clover (suscripción de bicis eléctricas), Valencia', 'Clover (e-bike subscription), Valencia'), [
    E('Trabajé con la Community Manager en la planificación semanal y mensual: objetivos, lluvia de ideas y propuestas de contenido para Instagram.', 'Worked with the Community Manager on weekly and monthly planning: goals, brainstorming and content ideas for Instagram.'),
    E('Edité posts y algunos vídeos (reels y carruseles) que la Community Manager revisaba y publicaba; salgo como imagen de la marca en varios de ellos.', 'Edited posts and some videos (reels and carousels) for the Community Manager to review and publish; I appear as the face of the brand in several of them.'),
    E('Apoyé en un evento de comunidad (prueba de e-bikes, karaoke, juegos y comida), una feria de sostenibilidad y acciones de reparto de flyers.', 'Supported a community event (e-bike test rides, karaoke, games and food), a sustainability fair and flyering activities.')]),
  ('2024 – 2025', E('Ejecutiva de Ventas y Atención al Cliente', 'Sales & Customer Service Executive'), E('Meliá Valencia', 'Meliá Valencia'), [
    E('Gestioné cartera de clientes y oportunidades comerciales con CRM (MARS), PMS (Opera Cloud) y CMS (Magnolia).', 'Managed a client portfolio and sales opportunities using CRM (MARS), PMS (Opera Cloud) and CMS (Magnolia).'),
    E('Preparé cotizaciones e hice el seguimiento de cobros en todo el ciclo de venta.', 'Prepared quotes and tracked payments across the full sales cycle.'),
    E('Identifiqué necesidades de clientes y propuse soluciones a medida.', 'Identified client needs and proposed tailored solutions.')]),
  ('2023', E('Atención al Cliente', 'Customer Service'), E('Kaikaya Sushi y Del Poble Pizzeria, Valencia', 'Kaikaya Sushi and Del Poble Pizzeria, Valencia'), [
    E('Atención en sala y terraza en restaurantes de alta rotación; gestión de solicitudes y apoyo comercial.', 'Front-of-house service in busy restaurants; handled guest requests and supported sales.')]),
  ('2021 – 2022', E('Atención al Cliente y Food & Beverage', 'Customer Service and Food & Beverage'), E('Killington Lodge Resort, EE. UU. (Work & Travel)', 'Killington Lodge Resort, USA (Work & Travel)'), [
    E('Atención al cliente y F&B en un resort internacional de alta afluencia, en equipo multicultural.', 'Guest service and F&B in a busy international resort, in a multicultural team.')]),
 ],
 'proj_h': E('Proyectos', 'Projects'),
 'projs': [
  (E('NomadLedger · Proyecto personal, en curso · Fundadora y product owner · <a style="color:inherit;text-decoration:none" href="https://nomadledger.nicolegiannotti28122001.workers.dev/"><u>ver la web</u></a>', 'NomadLedger · Personal project, ongoing · Founder and product owner · <a style="color:inherit;text-decoration:none" href="https://nomadledger.nicolegiannotti28122001.workers.dev/"><u>see the website</u></a>'),
   E('Web de finanzas internacionales para trabajadores remotos, sin registro: calculadora multimoneda, panel de ingresos y gastos y orientación fiscal con fuentes oficiales, creada con la IA como copiloto técnico. Newsletter dominical sobre economía mundial; primera semana: 38 noticias de 7 regiones y 12 datos verificados. Coste: 0 €.', 'No-sign-up international finance website for remote workers: multi-currency calculator, income and expense dashboard and tax guidance with official sources, built with AI as a technical co-pilot. Sunday newsletter on the world economy; first week: 38 stories from 7 regions and 12 verified data points. Cost: €0.')),
  (E('Raíz · Trabajo de Fin de Máster (equipo de 4)', 'Raíz · Master\'s thesis (team of 4)'),
   E('Marca de bodas personalizadas premium en Valencia: identidad de marca, buyer persona, PESTEL/DAFO, web en WordPress (Elementor), SEO, Instagram, plan de Google Ads y Meta Ads con KPIs, email marketing y CRM.', 'Premium personalised wedding brand in Valencia: brand identity, buyer persona, PESTEL/SWOT, WordPress site (Elementor), SEO, Instagram, Google Ads and Meta Ads plan with KPIs, email marketing and CRM.')),
  (E('WeRoad vs Halcón Viajes · Proyecto de máster', 'WeRoad vs Halcón Viajes · Master\'s project'),
   E('Mapa de empatía, análisis de tendencia de búsqueda y benchmark de valor de cliente (ticket medio, retención, referidos, frecuencia).', 'Empathy map, search trend analysis and customer value benchmark (average ticket, retention, referrals, frequency).')),
  (E('Viajes Tribu · Trabajo de Fin de Grado', 'Viajes Tribu · Final degree project'),
   E('Agencia de viajes digital para nómadas digitales: encuesta a 200 usuarios, buyer personas, propuesta de valor y plan de marketing (SEO, contenido, redes, paid media).', 'Digital travel agency for digital nomads: survey of 200 users, buyer personas, value proposition and marketing plan (SEO, content, social, paid media).')),
 ],
 'edu_h': E('Formación', 'Education'),
 'edu': [
  (E('Máster en Marketing Digital y Data Science', 'Master\'s in Digital Marketing and Data Science'), 'Universidad Europea de Valencia · 2025 – 2026'),
  (E('Grado en Gestión Turística y del Ocio (impartido en inglés)', 'BA in Tourism and Leisure Management (taught in English)'), 'Universidad Europea de Valencia · 2023 – 2025'),
  (E('Administración en Turismo', 'Tourism Administration'), E('Universidad San Ignacio de Loyola (USIL), Perú · 2019 – 2023 (traslado a la UEV)', 'Universidad San Ignacio de Loyola (USIL), Peru · 2019 – 2023 (transferred to UEV)')),
 ],
 'cert_h': E('Certificaciones', 'Certifications'),
 'certs': E('Certificación en Búsqueda de Google Ads (Google Skillshop, 2026) · Certificación de Google Analytics 4 (Google Skillshop, 2026)',
            'Google Ads Search Certification (Google Skillshop, 2026) · Google Analytics 4 Certification (Google Skillshop, 2026)'),
 'skills_h': E('Habilidades y herramientas', 'Skills and tools'),
 'skills': [
  (E('Marketing digital', 'Digital marketing'), E('Marketing de contenidos, copywriting, gestión de redes sociales (Metricool), SEO (Search Console, Google Trends), SEM, Google Ads, Meta Ads, email marketing (Brevo, Acumbamail)', 'Content marketing, copywriting, social media management (Metricool), SEO (Search Console, Google Trends), SEM, Google Ads, Meta Ads, email marketing (Brevo, Acumbamail)')),
  (E('Datos, CRM y web', 'Data, CRM & web'), E('Google Analytics 4, Excel, Google Sheets, investigación de mercado, buyer persona, CRM (MARS), PMS (Opera Cloud), CMS (Magnolia), WordPress con Elementor', 'Google Analytics 4, Excel, Google Sheets, market research, buyer personas, CRM (MARS), PMS (Opera Cloud), CMS (Magnolia), WordPress with Elementor')),
  (E('Contenido e IA', 'Content & AI'), E('Canva (y Canva IA), CapCut, Artlist, reels, fotografía, IA generativa (Claude, Gemini), Trello', 'Canva (and Canva AI), CapCut, Artlist, reels, photography, generative AI (Claude, Gemini), Trello')),
  (E('Idiomas', 'Languages'), E('Español (nativo), inglés (C1), francés (B2)', 'Spanish (native), English (C1), French (B2)')),
 ],
 'vol_h': E('Voluntariado y más', 'Volunteering & more'),
 'vol': E('Staff de apertura en Roig Arena (Xe Chicken) · Voluntaria en Casa Ronald McDonald · Voluntaria administrativa en Vamos Voluntariado (Trello) · Subcampeona panamericana juvenil de Kung Fu con la selección peruana',
          'Opening staff at Roig Arena (Xe Chicken) · Volunteer at Ronald McDonald House · Admin volunteer at Vamos Voluntariado (Trello) · Pan-American youth Kung Fu runner-up with the Peruvian national team'),
}
def g(x, l): return x[l] if isinstance(x, dict) else x
CSS = """@page{size:A4;margin:8mm 13mm}
body{font:8.7pt/1.3 "Helvetica Neue",Arial,sans-serif;color:#151515;margin:0}
h1{font:400 26pt/1 Didot,"Bodoni 72",Georgia,serif;letter-spacing:.02em;margin:0;text-transform:uppercase}
.t{font-size:10.5pt;color:#4a2b1d;margin:4px 0 5px;font-weight:600}
.c{font-size:8.6pt;color:#444;border-bottom:1px solid #111;padding-bottom:7px}
h2{font:700 8.4pt Arial,sans-serif;text-transform:uppercase;letter-spacing:.06em;margin:7px 0 3px;color:#111}
p{margin:0 0 3px}
.j{display:grid;grid-template-columns:22mm 1fr;gap:3mm;margin-bottom:4px;break-inside:avoid}
.w{color:#555;font-size:8.6pt}
.j b{font-size:9.4pt}.at{color:#444}
ul{margin:1px 0 0;padding-left:13px}li{margin:0}
.s{display:grid;grid-template-columns:32mm 1fr;gap:3mm;margin-bottom:2px}
.p{margin-bottom:3px;break-inside:avoid}.p b{font-size:9.1pt}"""
for l in ('es', 'en'):
    h = [f'<!DOCTYPE html><html lang="{l}"><meta charset="utf-8"><title>Nicole Giannotti CV</title><style>{CSS}</style><body>',
         f'<h1>Nicole Giannotti</h1><div class="t">{g(D["title"],l)}</div><div class="c">{g(D["contact"],l)}</div>',
         f'<h2>{g(D["profile_h"],l)}</h2><p>{g(D["profile"],l)}</p>', f'<h2>{g(D["exp_h"],l)}</h2>']
    for w, r, at, b in D['jobs']:
        h.append(f'<div class="j"><div class="w">{w}</div><div><b>{g(r,l)}</b> · <span class="at">{g(at,l)}</span><ul>' + ''.join(f'<li>{g(x,l)}</li>' for x in b) + '</ul></div></div>')
    h.append(f'<h2>{g(D["proj_h"],l)}</h2>')
    for t, d in D['projs']:
        h.append(f'<div class="p"><b>{g(t,l)}</b><br>{g(d,l)}</div>')
    h.append(f'<h2>{g(D["edu_h"],l)}</h2>')
    for t, d in D['edu']:
        h.append(f'<div class="p"><b>{g(t,l)}</b> · <span class="at">{g(d,l)}</span></div>')
    h.append(f'<h2>{g(D["cert_h"],l)}</h2><p>{g(D["certs"],l)}</p>')
    h.append(f'<h2>{g(D["skills_h"],l)}</h2>')
    for t, d in D['skills']:
        h.append(f'<div class="s"><b>{g(t,l)}</b><div>{g(d,l)}</div></div>')
    h.append(f'<h2>{g(D["vol_h"],l)}</h2><p>{g(D["vol"],l)}</p></body></html>')
    open(os.path.join(out, f'cv_{l}.html'), 'w').write(''.join(h))
