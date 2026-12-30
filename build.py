"""Writes index.html from the content below. Run: python3 build.py"""
from html import escape as e
RESUME='files/Sagar-Benjamin-Resume.pdf'
LI='https://www.linkedin.com/in/sagarcandesign'
IG='https://www.instagram.com/sagar.benjamin/'
AR='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="%s"/></svg>'
L,R,X=AR%'M15 5l-7 7 7 7',AR%'M9 5l7 7-7 7',AR%'M6 6l12 12M18 6L6 18'

def points(items): return '<ul class="points">'+''.join(f'<li><h3>{e(a)}</h3><p>{e(b)}</p></li>' for a,b in items)+'</ul>'
def nums(items): return '<div class="nums">'+''.join(f'<div><b>{a}</b><span>{e(b)}</span></div>' for a,b in items)+'</div>'
def brief(items): return '<dl class="brief">'+''.join(f'<div><dt>{a}</dt><dd>{e(b)}</dd></div>' for a,b in items)+'</dl>'
def band(title,body,wash=False,intro=''):
    return f'<section class="band{" wash" if wash else ""}"><div class="in"><h2>{e(title)}</h2>{"<p style=margin-top:16px>"+e(intro)+"</p>" if intro else ""}{body}</div></section>'
def gallery(gid,note,items):
    lis=''.join(f'<li><button type="button" data-full="img/{f}.webp" aria-label="Enlarge {e(t)} screen"><img src="img/{f}.webp" alt="{e(t)} screen" loading="lazy"></button><h3>{e(t)}</h3><p>{e(c)}</p></li>' for f,t,c in items)
    return f'''<section class="band wash"><div class="in"><div class="ghead"><div><h2>The screens</h2><p>{e(note)}</p></div>
<div class="btns"><button class="round" type="button" data-move="-1" data-for="{gid}" aria-label="Previous screen">{L}</button><button class="round" type="button" data-move="1" data-for="{gid}" aria-label="Next screen">{R}</button></div></div>
<ul class="gal" id="{gid}" tabindex="0" aria-label="Screens, scroll sideways">{lis}</ul></div></section>'''
def case(cid,title,lead,meta,body,nxt):
    return f'''<article class="case" id="{cid}" data-title="{e(title)}" hidden><div class="top"><div class="in"><a href="#work">Back to work</a><h1 tabindex="-1">{e(title)}</h1><p>{e(lead)}</p>{brief(meta)}</div></div>{body}
<nav class="next" aria-label="More work"><div class="in"><a href="#{nxt[0]}">Next: {e(nxt[1])}</a><a href="#work">All work</a></div></nav></article>'''

SPEC='''<div class="ln"><i class="p">Primary action</i><i class="s">Secondary</i><i class="d">Delete record</i></div>
<div class="cards"><div class="card">Monthly revenue<b>$48,240</b>vs. last month</div><div class="card">Active users<b>3,812</b>last 30 days</div></div>
<div class="tb"><div><span>Project</span><span>Status</span></div><div><span>Redesign onboarding flow</span><u style="background:#eef4ff;color:#1c5dcc">In progress</u></div><div><span>Migrate to new API endpoints</span><u style="background:#edfaf5;color:#0b6b50">Active</u></div><div><span>Update privacy policy copy</span><u style="background:#fff8e6;color:#7a4e00">Review</u></div></div>'''

AGENT='agent-sales';PIM='product-information';CL='clarity'
T1='Sales flow and unified agent dashboard';T2='Product information management tool';T3='Clarity design system'
agent=case(AGENT,T1,'A new application that lets telecom care agents look up a customer, sell internet and TV, and place the order in one place.',
 [('Role','Sole UX/UI designer'),('Year','2025, one year'),('Status','Live and ongoing'),('Worked with','Product, engineering, business analysts, QA')],
 band('What changed',nums([('32%','improvement in task completion rate'),('47%','less time to process an average order'),('95%','task success rate in testing'),('89%','positive feedback in the beta')])+'<p>The final quality review found no critical usability issues, and desktop and tablet offer the same features.</p>')
 +gallery('g1','Product details, prices and customer information are sample data.',[
 ('product-offer','Choose an offer','Each plan shows its price and savings in the same place, so agents can compare them at a glance.'),
 ('offer-promotions','Apply promotions','The finished step folds into a one-line summary, and the running total stays in view.'),
 ('add-ons','Add equipment','Quantities update the price on the card. A note tells the agent what the plan already includes.'),
 ('cart-details','Check the cart','The cart opens over the current step, so agents can explain every charge without losing their place.'),
 ('tech-appointment','Book the technician','Agents see a full week of arrival times and can offer another slot right away.'),
 ('order-review','Review the order','Points to mention sit beside the charges, so nothing is missed before the order is placed.'),
 ('order-history','Order history','In the dashboard, orders expand in place to show services, appointment and agent details.')])
 +band('The problem',points([
 ('Work was spread across systems','Agents had no single place to check an address, browse products, book an appointment, make a sale and see customer records.'),
 ('Screens had to hold a lot','Billing, services and order history all had to be there without overwhelming the agent.'),
 ('The design system was new to me','It was my first time using the client’s design system, and changes to it needed a formal proposal.'),
 ('Many teams, fixed back ends','Every step had to satisfy several stakeholders and work within existing technical limits.')]))
 +f'<section class="band wash"><div class="in"><h2>One path from address to order</h2><p style="margin-top:16px">I turned the sale into nine steps in a fixed order, so agents see only what they need at each point.</p><ol class="flow">'+''.join(f'<li>{x}</li>' for x in ['Address check','Product selection','Installation details','Technician booking','Cart','Customer details','Order review','Agreement','Confirmation'])+'</ol></div></section>'
 +band('Decisions that shaped it',points([
 ('Billing and account details come first','The dashboard opens on the customer overview and billing, then services and order history.'),
 ('Detail appears when it is needed','Price breakdowns, installation notes and past orders stay folded until the agent opens them.'),
 ('Work within the system, improve it with evidence','I worked within existing components and proposed additions where there were gaps. Several were adopted into later releases.'),
 ('Reuse components everywhere','A shared mapping of components to screens kept the sales flow and the dashboard consistent.')]))
 +band('How I worked',points([
 ('Learned from care agents','I interviewed agents about their daily work, then tested the designs with them.'),
 ('Reviewed every two weeks','Design reviews with stakeholders tested the direction early and kept late changes small.')]),True),(PIM,T2))
pim=case(PIM,T2,'A secure internal tool that replaced spreadsheets, emails and older systems for a government-owned cannabis retailer.',
 [('Role','UX designer'),('Year','2023, seven months'),('Status','Live'),('Tools','Figma, Adobe XD')],
 band('What changed',nums([('100%','of the scattered systems centralized'),('12+','modules in one tool'),('6','user roles supported'),('0','major compliance issues')]))
 +gallery('g2','Names, vendors and product details are sample data.',[
 ('product-catalogue-management','Product catalogue','Each catalogue shows its size, hierarchy and product health at a glance.'),
 ('attribute-management','Attributes','Product attributes can be searched, filtered and switched on or off in the table.'),
 ('digital-assets-management','Digital assets','Images, video and documents, with the vendors and products they belong to.'),
 ('price-markup-dashboard','Discounts and markups','Pricing rules by catalogue, with the number of products each one affects.'),
 ('product-tagging-dashboard','Automatic tagging','Staff build tagging rules by combining conditions.')])
 +band('The problem',points([
 ('Product data had no single home','Teams worked from spreadsheets, email threads and legacy systems.'),
 ('Everyone needed different access','Permissions differed by role, so the same tool had to look right for very different jobs.'),
 ('The industry is tightly regulated','The design had to meet strict cannabis retail rules and still be quick to use.'),
 ('The design tool changed mid-project','We moved from Adobe XD to Figma while keeping sprint deliverables on schedule.')]))
 +'<section class="band wash"><div class="in two"><div class="stackup"><h2>Designed around six roles</h2><p>I interviewed stakeholders and users, then turned what I learned into six personas so each feature matched a real workflow.</p><p>Usability sessions with internal staff refined the designs, and demos every two weeks kept late changes small.</p></div><ul class="roles">'+''.join(f'<li>{x}</li>' for x in ['Store manager','Content administrator','IT administrator','User profile manager','Vendor manager','API subscriber'])+'</ul></div></section>'
 +band('Decisions that shaped it',points([
 ('Show each role its own work','Dashboards change by role, so people start with the tasks they own.'),
 ('Group modules by the job they do','Operations, content, admin and integrations each have a clear place in the navigation.'),
 ('Bring compliance in early','After retrospective feedback we moved compliance reviews earlier in each sprint, which avoided late rework.'),
 ('Build a library during the move to Figma','Components with variants kept patterns consistent and made developer handoff simpler.')])),(CL,T3))
ramps=[('Gray','f8f8f7 f0efed e2e1de c8c7c2 a3a29d 7a7975 5a5956 3d3d3a 252523'),('Blue, primary','eef4ff d8e9ff a8ccff 4f8ef5 1c5dcc 0f3a87'),('Teal, success','edfaf5 b8f2df 7be6c6 1bb88a 0e7d5e 084d3a'),('Amber, warning','fff8e6 ffe9a0 ffd070 e8a000 9a6300 5c3a00'),('Red, danger','fff0ee ffd5d0 ffbdb8 ef4343 a81e1e 651010'),('Violet, accent','f4f1ff ded5ff c8baff 7c5df4 4a27c8 2b1580')]
clar=case(CL,T3,'A self-initiated design system for dashboards and productivity tools, with light and dark themes.',
 [('Role','Designer'),('Year','2024'),('Type','Self-initiated'),('Covers','Tokens, components, patterns, guidelines')],
 '<section class="band wash"><div class="in"><div class="ghead"><div><h2>Try the two themes</h2><p>The same components in both themes. Only the tokens change.</p></div><div class="seg" role="group" aria-label="Theme"><button type="button" id="lt" aria-pressed="true">Light</button><button type="button" id="dk" aria-pressed="false">Dark</button></div></div><div id="live"><div class="spec">'+SPEC+'</div></div></div></section>'
 +band('Color by role','<ul class="ramps">'+''.join(f'<li><span>{n}</span><div aria-hidden="true">'+''.join(f'<span style="background:#{c}"></span>' for c in v.split())+'</div></li>' for n,v in ramps)+'</ul>',intro='Every color has a job. Components use named tokens, never raw values, so a theme can change without touching a component.')
 +band('What the system covers',points([
 ('Foundation','Color, type, spacing on a 4px grid, corner radius and motion.'),
 ('Components','Buttons, badges, metric cards, forms and data tables, each with sizes and states.'),
 ('Patterns','Navigation, empty states and data display that repeat across a product.'),
 ('Icons','One outlined set, with rules for size, stroke and labels.'),
 ('Accessibility','WCAG AA contrast, 44px touch targets, visible focus and keyboard use.'),
 ('Voice and tone','Say what will happen, help without lecturing, and use one word for one action.')]),True),(AGENT,T1))

def job(h,cls,pic,title,meta,desc,res): return f'<a class="job" href="#{h}"><div class="pic {cls}">{pic}</div><div><h3 style="font-size:clamp(24px,2.6vw,32px);line-height:1.15">{title}</h3><span class="meta">{meta}</span><p>{desc}</p><strong class="res">{res}</strong><span class="go">Read the case study</span></div></a>'
home=f'''<div id="home">
<section class="hero"><div class="in"><div class="copy"><p class="who">Sagar Benjamin, product designer in Toronto</p><h1 tabindex="-1">I make complex business tools simple to use.</h1><p>5+ years designing sales flows, dashboards and internal tools for telecom and public-sector retail, plus 2 years improving Alexa at Amazon.</p><div class="btns"><a class="btn" href="#work">View my work</a><a class="btn alt" href="{RESUME}" download>Download resume</a></div></div>
<a class="scene" href="#{AGENT}" aria-label="Case study: {T1}"><img class="a" src="img/order-history.webp" alt="Order history screen from the agent dashboard"><img class="b" src="img/product-offer.webp" alt="Offer selection screen from the agent sales flow"></a></div></section>
<section class="band" id="work"><div class="in"><h2>Selected work</h2><div class="jobs">
{job(AGENT,'','<img src="img/product-offer.webp" alt="Offer selection in the agent sales flow">',T1,'National telecom provider, 2025','One application for care agents to look up customers, sell internet and TV, and place orders.','47% less time to process an average order')}
{job(PIM,'pim','<img src="img/product-catalogue-management.webp" alt="Product catalogue table">',T2,'Government-owned cannabis retailer, 2023','A secure internal tool that brought product data, vendors and pricing out of spreadsheets and email.','12+ modules for six user roles')}
{job(CL,'cl','<div class="spec dark" aria-hidden="true">'+SPEC+'</div>',T3,'Self-initiated, 2024','Tokens, components and guidelines for dashboards, in light and dark themes.','Built to WCAG AA contrast')}
</div><div class="also"><div><h3>SMB wireless flow</h3><span class="meta">Small-business checkout, 2022. 35% lower cart abandonment.</span></div><a href="#contact">Ask me for this case study</a></div></div></section>
<section class="band wash" id="about"><div class="in"><div class="two"><div class="stackup"><h2>I design for people who use software all day.</h2><p>I take work from research through to developer handoff. Most of it is dense, rule-heavy software where a clear screen saves someone time on every task.</p><p>I build with tokens and reusable components, design to AODA and WCAG 2.1, and stay close to engineers so what ships matches what we tested.</p></div>
<ul class="rows"><li><h3>Product designer, Iron Logic</h3><span class="meta">Toronto, May 2021 to present</span><p>End-to-end design for telecom and retail platforms, from user research and testing to handoff.</p></li><li><h3>Machine learning associate, Amazon</h3><span class="meta">Alexa, Chennai, March 2017 to February 2019</span><p>Studied how people speak to Alexa and worked with engineers and data scientists to improve its understanding.</p></li></ul></div>
<div class="facts"><div><h3>Recognition</h3><ul><li><b>Employee of the Month, twice</b>Iron Logic, July 2023 and October 2025</li><li><b>Five-year service award</b>Iron Logic, February 2026</li><li><b>Top Performer</b>Amazon, February 2018</li></ul></div>
<div><h3>Education and certificates</h3><ul><li><b>Interactive Media Design</b>Seneca College, Toronto, 2019 to 2021</li><li><b>Bachelor of Information Technology</b>SRM University, India, 2012 to 2016</li><li><b>Interaction Design Foundation</b>Journey mapping, accessibility, UX management</li><li><b>Animation Bootcamp</b>School of Motion</li></ul></div>
<div><h3>Tools</h3><ul><li>Figma, Figma MCP and Claude Code</li><li>Adobe XD and Creative Suite</li><li>HTML and CSS</li><li>Jira and Confluence</li><li>Framer and Wix</li></ul></div></div></div></section></div>'''
page=f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>Sagar Benjamin, product designer</title>
<meta name="claude:search" content="Portfolio website of a product designer in Toronto. Visitors read three case studies, enlarge interface screens, download a resume, try a design system in light and dark, and find contact details. White pages with bright blue, red and black bands. Also a personal site or design portfolio.">
<meta name="description" content="Product designer in Toronto. Sales flows, dashboards and internal tools for telecom and public-sector retail.">
<meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='7' fill='%231747e8'/%3E%3Ctext x='16' y='21.5' font-family='sans-serif' font-size='14' font-weight='700' fill='%23fff' text-anchor='middle'%3ESB%3C/text%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=DM+Sans:opsz,wght@9..40,400..700&display=swap">
<link rel="stylesheet" href="styles.css"></head><body>
<a class="skip" href="#main">Skip to content</a>
<header><nav class="in" aria-label="Main"><a class="name" href="#home">Sagar Benjamin</a><a href="#work">Work</a><a href="#about">About</a><a href="#contact">Contact</a><a href="{RESUME}" download>Resume</a></nav></header>
<main id="main" tabindex="-1">{home}{agent}{pim}{clar}</main>
<section class="band contact" id="contact" aria-label="Contact"><div class="in two"><div class="stackup"><h2>Looking for a designer who can untangle a complex product?</h2><div class="btns"><a class="btn" style="background:#fff;color:var(--blue);border-color:#fff" href="mailto:sagarbnjmn@gmail.com">Email me</a><a class="btn line" href="{RESUME}" download>Download resume</a></div></div>
<dl><div><dt>Email</dt><dd><a href="mailto:sagarbnjmn@gmail.com">sagarbnjmn@gmail.com</a></dd></div><div><dt>Phone</dt><dd><a href="tel:+16478066536">+1 (647) 806-6536</a></dd></div><div><dt>Location</dt><dd>Toronto, Ontario</dd></div></dl></div></section>
<footer><div class="in"><span>© 2026 Sagar Benjamin</span><a href="{LI}">LinkedIn</a><a href="{IG}">Instagram</a></div></footer>
<dialog id="zoom" aria-labelledby="zt"><div class="bar"><h3 id="zt"></h3><button class="round" type="button" id="zx" aria-label="Close">{X}</button></div><div class="view" tabindex="0"><img alt=""></div></dialog>
<script src="site.js"></script></body></html>'''
open('index.html','w').write(page)
