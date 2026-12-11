# Generates the 6 HTML pages. Run: python3 build.py   (optional - the HTML files are already included)
PAGES=[("index.html","Home"),("power-the-business.html","Power the Business"),("hydraulic-spares.html","Hydraulic Spares"),
("electrical-automation.html","Electrical and Automation Devices"),("safety-tools.html","Safety Tools"),("contact.html","Contact")]
MAP="https://www.google.com/maps/search/?api=1&query=Turning+Point+Complex+Waghawadi+Road+Bhavnagar+Gujarat"
PHONE="091-8014127214";TEL="tel:+918014127214"

def head(title,desc,active):
    links="".join(f'<a href="{h}" class="{"cta" if n=="Contact" else ""} {"active" if h==active else ""}"{" aria-current=\"page\"" if h==active else ""}>{n}</a>' for h,n in PAGES)
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | Dexter Industries</title>
<meta name="description" content="{desc}">
<link rel="icon" href="images/logo.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Montserrat:wght@600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/style.css">
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.2/css/all.min.css">
</head>
<body>
<header class="site-header"><div class="wrap">
<a class="brand" href="index.html"><img src="images/logo.png" alt="Dexter Industries logo"><span><span class="brand-name">DEXTER INDUSTRIES</span><br><span class="brand-sub">Shipping and Industrial Equipment</span></span></a>
<button class="menu-btn" aria-label="Menu" aria-expanded="false">Menu</button>
<nav class="nav" aria-label="Main">{links}</nav>
</div></header>
<main>
'''
def footer(two=False):
    office='''<div><h3>Visit our office</h3><p>Office No. 203, Turning Point,<br>Waghawadi Road, Bhavnagar - 364001</p><span class="label">Follow us</span><div class="social"><a href="https://www.instagram.com/YOUR_USERNAME" target="_blank" rel="noopener" aria-label="Instagram" title="Instagram"><i class="fa-brands fa-instagram" aria-hidden="true"></i></a><a href="https://www.facebook.com/YOUR_PAGE" target="_blank" rel="noopener" aria-label="Facebook" title="Facebook"><i class="fa-brands fa-facebook-f" aria-hidden="true"></i></a><a href="https://www.ebay.com/str/YOUR_STORE" target="_blank" rel="noopener" aria-label="eBay Store" title="eBay Store"><i class="fa-brands fa-ebay" aria-hidden="true"></i></a><a href="https://www.linkedin.com/company/YOUR_COMPANY" target="_blank" rel="noopener" aria-label="LinkedIn" title="LinkedIn"><i class="fa-brands fa-linkedin-in" aria-hidden="true"></i></a></div></div>'''
    msg='''<div class="box"><h3>Contact message</h3><p>Tell us the equipment you need and we will reply with availability and price.</p><span class="label" style="margin-top:0">Mobile</span><a class="phone" href="%s">%s</a><p style="margin-top:1.2rem"><a class="btn" href="contact.html">Send a message</a></p></div>'''%(TEL,PHONE)
    mp=f'''<div class="box"><h3>Find us on the map</h3><p>Turning Point Complex, Waghawadi Road, Bhavnagar, Gujarat.</p><a class="maplink" href="{MAP}" target="_blank" rel="noopener">Open in Google Maps</a></div>'''
    body=f'<div class="footer-grid two">{office.replace("<div>","<div class=\"box\">",1)}{mp}</div>' if two else f'<div class="footer-grid">{office}{msg}{mp}</div>'
    return f'''</main>
<footer class="footer-info"><div class="wrap">{body}<p class="copyright">&copy; 2026 Dexter Industries. All rights reserved.</p></div></footer>
<script src="js/main.js"></script>
</body></html>'''

def hero(eyebrow,h1,tag,text,img,alt,btn=""):
    return f'''<section class="hero"><div class="hero-text"><p class="eyebrow">{eyebrow}</p><h1>{h1}</h1><p class="tag">{tag}</p><p>{text}</p>{btn}</div><div class="hero-img"><img src="images/{img}" alt="{alt}"></div></section>
'''
def cream3(title,items,lead=""):
    cols="".join(f'<div><p class="eyebrow">{e}</p><h3>{h}</h3>{t}</div>' for e,h,t in items)
    return f'<section class="cream"><div class="wrap"><h2>{title}</h2>{lead}<div class="cols3">{cols}</div></div></section>\n'
def cards(eyebrow,title,items,cols=3,used=True):
    c="".join(f'<article class="card"><div class="card-img"><img src="images/{i}" alt="{n}" loading="lazy"></div><div class="card-body"><h3>{n}</h3><p>{d}</p>{f"<span class=used>Used in: {u}</span>" if u else ""}</div></article>' for n,d,u,i in items)
    return f'<section class="dark"><div class="wrap"><p class="eyebrow">{eyebrow}</p><h2>{title}</h2><div class="cards c{cols}">{c}</div></div></section>\n'

pages={}
# 1 HOME
p=head("Home","Dexter Industries supplies DG sets, pumps, gears and genuine spares for ships, plants and power sites from Bhavnagar, Gujarat.","index.html")
p+=hero("Shipping and industrial equipment","Dexter Industries","Power that keeps industry moving.","DG sets, pumps, gears and genuine spares for ships, plants and power sites, delivered with care.","hero-ship.jpg","Cargo ship at sunset",'<div class="btn-row"><a class="btn" href="power-the-business.html">Power the business</a></div>')
p+='''<section class="cream"><div class="wrap"><div class="cols3">
<div><p class="eyebrow">Our vision</p><h3>Vision</h3><p>To be the first name industries call for shipping and industrial equipment, a partner who never leaves a machine waiting.</p></div>
<div><p class="eyebrow">Our goal</p><h3>Goal</h3><p>Supply genuine DG sets, pumps, gears and spares quickly and fairly, backed by service you can count on.</p></div>
<div><p class="eyebrow">Where we work</p><h3>Working sectors</h3><ul><li>Shipping and marine vessels</li><li>Factories and industrial plants</li><li>Power backup and DG set users</li><li>Construction and material handling</li></ul></div>
</div></div></section>
<section class="split"><img src="images/engine-closeup.jpg" alt="Close-up of a yellow hydraulic pump"><div class="split-text"><h2>Every machine needs the right part.</h2><p>Genuine hydraulic spares, electrical and automation devices, and safety tools, sourced and shipped to keep you running.</p></div></section>
'''
pages["index.html"]=p+footer()
# 2 POWER
p=head("Power the Business","DG sets, pumps, motors, gears and compressors in stock in Bhavnagar, with turbochargers, governors, purifiers and alternators.","power-the-business.html")
p+=hero("Power the business","Ready machines.<br>Genuine spares.","The power your ships and plants depend on, in stock and on time.","Dexter Industries keeps DG sets, pumps, motors, gears and compressors in stock at our Bhavnagar office, along with the turbochargers, governors, purifiers and alternators that keep them running. We supply ships, factories and power sites across India.","dg-set.jpg","Yellow diesel generator set")
p+=cream3("What we hold in stock",[("Machines we hold","In stock, ready to dispatch","<p>DG sets, pumps, motors, gears and air compressors held at our office, so common orders leave quickly.</p>"),("Spares for ships and plants","Matched to your machine","<p>Turbochargers, governors, oil purifiers and alternators, chosen to suit the make and model you run.</p>"),("Sourced for you","What we do not hold","<p>Parts outside our stock come through our supplier network, so one call covers the whole job.</p>")])
brands=["Cummins","Kirloskar","Caterpillar","Perkins","Mitsubishi","Volvo Penta","Yanmar","Deutz","Greaves","Mahindra Powerol"]
p+='<section class="dark"><div class="wrap"><p class="eyebrow">Generator brands</p><h2>DG set makes we can supply</h2><div class="chips">'+"".join(f"<span>{b}</span>" for b in brands)+'</div><p class="note">Other makes on request. Tell us the model and we will confirm supply.</p></div></section>\n'
p+=cards("Spares and machines","Parts for ships and industrial equipment",[
("Turbocharger","Boosts engine air for main and auxiliary engines on ships and generator sets.","","turbocharger.jpg"),
("Air compressor","Supplies compressed air for engine starting, tools and pneumatic controls.","","air-compressor.jpg"),
("Pumps","Centrifugal, gear and screw pumps for cooling, fuel, bilge and process lines.","","pumps.jpg"),
("Motors","Electric motors that drive fans, pumps and conveyors on ships and in plants.","","motors.jpg"),
("Gears","Gearboxes and gear sets that transfer power and set speed in drives.","","gears.jpg"),
("Governor","Holds engine speed steady as the load changes on generators and marine engines.","","governor.jpg"),
("Oil purifiers","Centrifuges that clean lube oil and fuel, extending engine life on board.","","oil-purifier.jpg"),
("Alternators","Turns engine power into electricity for ship supply and standby power.","","alternator.jpg")],4)
pages["power-the-business.html"]=p+footer()
# 3 HYDRAULIC
p=head("Hydraulic Spares","Hydraulic pumps, motors, valves, power packs and cylinders for ships, factories and heavy machines.","hydraulic-spares.html")
p+=hero("Hydraulic spares","Pressure you can trust.","Pumps, motors, valves, power packs and cylinders for machines that must not stop.","Dexter Industries supplies hydraulic parts and complete power units for ships, factories, construction and material handling. Tell us the make, model and working pressure, and we will match the part.","hydraulic-hero.jpg","Hydraulic cylinder")
p+=cream3("Hydraulic equipment, explained",[("How it works","Power through oil","<p>A pump creates oil flow, valves direct it, and motors or cylinders turn that pressure into movement and force.</p>"),("Where it is used","Ships and heavy machines","<p>Ship steering gear and deck winches, presses, cranes, loaders, construction and material handling equipment.</p>"),("Why genuine parts","Right pressure, no leaks","<p>Correct pressure ratings and seals stop leaks and downtime. Every part is matched to your make, model and duty.</p>")])
p+=cards("Hydraulic parts","Parts we supply, with what they do",[
("Hydraulic pump","Turns engine or motor power into oil flow. Gear, vane and piston types cover most machines.","Presses, cranes, power packs","h-pump.jpg"),
("Hydraulic motor","Turns oil pressure back into rotary motion for winches, drives and conveyors.","Winches, mixers, conveyors","h-motor.jpg"),
("Directional control valve","Sends oil to the right port and sets the direction and speed of each actuator.","Cranes, loaders, machine tools","h-valve.jpg"),
("Hydraulic power pack","A complete unit with tank, motor, pump and manifold, ready to connect to your machine.","Presses, lifts, test rigs","h-powerpack.jpg"),
("Hydraulic cylinder","Converts pressure into straight-line force for lifting, pushing and clamping.","Excavators, tippers, steering gear","h-cylinder.jpg"),
("Filters and accessories","Filter elements, seals and hoses keep oil clean and leaks under control.","All hydraulic systems","h-filters.jpg")],3)
pages["hydraulic-spares.html"]=p+footer()
# 4 ELECTRICAL
p=head("Electrical and Automation Devices","Marine radar, chartplotters, autopilots, compasses, VHF radios and echo sounders for ships and workboats.","electrical-automation.html")
p+=hero("Electrical and automation","See where you are.<br>Steer with confidence.","Radar, chart plotters, autopilots and compasses for ships and boats.","Dexter Industries supplies marine electronics and navigation equipment for commercial vessels, workboats and industrial users. Tell us your vessel or system, and we will match the unit, the installation and the spares.","bridge.jpg","Ship bridge with navigation screens")
p+=cream3("Marine electronics and navigation",[("What it does","Know where you are","<p>Navigation electronics combine GPS, radar, depth and heading data, so the crew sees the whole picture on one screen.</p>"),("Who uses it","Ships and workboats","<p>Merchant and cargo ships, tugs, fishing and offshore vessels, and industrial sites that run marine or port equipment.</p>"),("What we supply","Installed and supported","<p>New equipment, replacement units and spares, with help choosing and fitting the right system for your vessel.</p>")])
p+=cards("Equipment we supply","Navigation and electronics for ships",[
("Marine radar","Scans the water around the vessel in fog, rain and night, showing other ships, land and obstacles.","Ships, tugs, workboats","radar.jpg"),
("Chartplotter and GPS","Shows your exact position on an electronic chart, with routes, waypoints and depth contours.","Commercial and workboat navigation","chartplotter.jpg"),
("Autopilot","Holds a set course automatically, reducing crew workload on long passages and in tight waters.","Cargo ships, fishing vessels","autopilot.jpg"),
("Compass and gyro","Magnetic and gyro compasses give a steady, reliable heading, with repeaters on the bridge.","Bridge and steering systems","compass.jpg"),
("VHF radio","Two-way voice communication for safety calls, port movements and distress, on marine channels.","All vessels and shore stations","vhf.jpg"),
("Echo sounder","Measures water depth continuously, with transducers for the hull and a clear depth display.","Navigation and fishing","echo-sounder.jpg")],3)
pages["electrical-automation.html"]=p+footer()
# 5 SAFETY
p=head("Safety Tools","Fire-fighting equipment and marine deck equipment for ships, ports and industrial sites, sourced genuine and shipped on time.","safety-tools.html")
p+=hero("Safety tools: fire-fighting and marine deck","Safety gear for ships that can't afford to fail.","Fire-fighting and deck equipment, sourced and shipped on time.","We supply fire-fighting parts, extinguishers, breathing apparatus and marine deck equipment for vessels, ports and industrial sites, so crews stay protected and inspections pass.","safety-hero.jpg","Mooring winch on a ship deck",f'<div class="btn-row"><a class="btn" href="contact.html">Request a quote</a><a class="btn outline" href="{TEL}">Call {PHONE}</a></div>')
p+='''<section class="cream"><div class="wrap"><p class="eyebrow">Our safety range</p><h2 style="margin-bottom:1rem">Everything for fire and deck safety, in one place.</h2><p class="lead" style="margin-top:0">From a single replacement nozzle to a full set of deck fittings, we source genuine, certified parts and ship them to your vessel or plant.</p>
<div class="cols3"><div><p class="eyebrow">Fire-fighting equipment</p><h3>Ready when it matters.</h3><p>Extinguishers, hoses, nozzles, valves, fire pumps and breathing apparatus, stocked for quick dispatch.</p></div>
<div><p class="eyebrow">Marine deck equipment</p><h3>Strong where it counts.</h3><p>Mooring, anchoring and lifting gear, from ropes and shackles to winch and windlass spares.</p></div>
<div><p class="eyebrow">Why buy with us</p><h3>Right part, right away.</h3><ul class="ticks"><li>Genuine and matched parts</li><li>Quick dispatch to ports and plants</li><li>Help with part numbers and sizes</li></ul></div></div></div></section>
'''
def panel(img,alt,title,sub,items):
    li="".join(f"<li><b>{a}</b><span>{b}</span></li>" for a,b in items)
    return f'<div class="panel"><div class="panel-img"><img src="images/{img}" alt="{alt}" loading="lazy"></div><div class="panel-body"><h3>{title}</h3><p>{sub}</p><ul>{li}</ul></div></div>'
p+='<section class="dark"><div class="wrap"><div class="section-head"><h2>Detailed list of parts</h2><p>Not sure of the exact part? Send us the make, model or a photo and we will match it.</p></div><div class="lists">'
p+=panel("firefighting.jpg","Fire extinguisher cabinet","Fire-fighting equipment","Portable, fixed and breathing equipment for every space on board.",[
("Fire extinguishers and hoses","CO2, dry powder, foam and water mist units; hoses and reels"),("Nozzles, couplings and spanners","Jet and spray nozzles, branch pipes, couplings and adaptors"),("Hydrant valves and fire pumps","Hydrant and landing valves, pump impellers, seals and motor parts"),("Breathing apparatus and escape sets","SCBA sets, cylinders, masks and EEBD units"),("Fire blankets and protective suits","Fire-resistant blankets, suits, gloves and boots"),("Detectors, alarms and shore connections","Smoke and heat detectors, call points, shore connection flanges")])
p+=panel("deck-winch.jpg","Mooring winch with rope","Marine deck equipment","Mooring, anchoring and lifting gear for working decks.",[
("Mooring ropes and wires","Polyester and polypropylene lines, tails and steel-wire ropes"),("Winches, windlass and anchor gear","Winch brake bands, drums, gypsies and anchor handling parts"),("Anchor chain, shackles and swivels","Studless and studded chain, kenters, shackles, swivels and D-rings"),("Bollards, fairleads and chain stoppers","Mooring bollards, rollers, fairlead assemblies and stoppers"),("Deck cranes, hoists and hatch fittings","Wire ropes, hooks, sheaves, cleats and hatch cover gaskets"),("Life jackets, lifebuoys and pilot ladders","Lifejackets, lifebuoys, lights, pilot ladders and hand flares")])
p+='</div></div></section>\n<section class="yellow-band"><div class="wrap"><div><h2>Need a safety part that isn\'t listed?</h2><p>Send us the item name, make, size or part number and we will confirm availability and price.</p></div><a class="btn" href="contact.html">Send an enquiry</a></div></section>\n'
pages["safety-tools.html"]=p+footer(two=True)
# 6 CONTACT
p=head("Contact","Contact Dexter Industries in Bhavnagar, Gujarat for genuine DG sets, pumps, gears and spares. Send a message, call or visit.","contact.html")
p+=hero("Contact Dexter Industries","Tell us what has stopped your machine.","","Send the part name, make or a photo. We will reply with availability and a price.","contact-hero.jpg","Rusted winch with rope")
opts=["Fire-fighting equipment","Marine deck equipment","DG set","Pumps, motors, gears or compressors","Turbocharger, governor, purifier or alternator","Hydraulic spares","Electrical and automation devices","Other"]
p+='''<section class="cream"><div class="wrap about"><div><p class="eyebrow">About our business</p><h2>The first name industries call for shipping and industrial equipment.</h2><p>Dexter Industries supplies genuine DG sets, pumps, gears and spares for ships and factories, along with fire-fighting and marine deck safety equipment.</p><p>We are based in Bhavnagar, Gujarat, and work with vessels, ports and plants that cannot afford to wait for the right part.</p></div>
<div class="points"><div><h3>Genuine parts, honest prices.</h3><p>Every item is matched to your make and model.</p></div><div><h3>The right part, at the right time.</h3><p>We supply quickly and fairly, so your schedule keeps moving.</p></div><div><h3>A partner who never leaves a question open.</h3><p>Ask us about a part, a size or a delivery, and we will answer.</p></div></div></div></section>
<section class="dark"><div class="wrap"><p class="eyebrow">Get in touch</p><h2>Contact message</h2><p class="note">Choose how you would like to reach us.</p>
<div class="tabs"><div class="tab-list" role="tablist"><button role="tab" aria-selected="true" data-tab="tab-message">Message</button><button role="tab" aria-selected="false" data-tab="tab-call">Call</button><button role="tab" aria-selected="false" data-tab="tab-visit">Visit</button></div>
<div class="tab-panel" id="tab-message"><h3>Send us a message</h3><p>Tell us the equipment you need and we will reply with availability and price.</p>
<form id="enquiry-form"><div class="form-row"><div><label for="name">Your name</label><input id="name" name="name" required></div><div><label for="mobile">Mobile number</label><input id="mobile" name="mobile" type="tel" required></div></div>
<label for="equipment">Equipment or part</label><select id="equipment" name="equipment">'''+"".join(f"<option>{o}</option>" for o in opts)+'''</select>
<label for="message">Message</label><textarea id="message" name="message" placeholder="Make, model, part number or a short description"></textarea>
<p style="margin-top:1.5rem"><button class="btn" type="submit">Send message</button></p></form></div>
<div class="tab-panel" id="tab-call" hidden><h3>Call us</h3><p>Speak to our team about availability, sizes and delivery.</p><a class="big-phone" href="'''+TEL+'''">'''+PHONE+'''</a><a class="btn" href="'''+TEL+'''">Call now</a></div>
<div class="tab-panel" id="tab-visit" hidden><h3>Visit our office</h3><p>Office No. 203, Turning Point, Waghawadi Road, Bhavnagar - 364001</p><a class="btn" href="'''+MAP+'''" target="_blank" rel="noopener">Open in Google Maps</a></div>
</div></div></section>
'''
pages["contact.html"]=p+footer(two=True)
for k,v in pages.items(): open(k,"w",encoding="utf-8").write(v)
print("built",len(pages),"pages")
