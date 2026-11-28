"""Long-form guides. Body HTML uses {R} for the relative site root."""

S_INDIACODE = ("India Code: Bharatiya Nagarik Suraksha Sanhita, 2023", "https://www.indiacode.gov.in/")
S_MHA = ("Ministry of Home Affairs", "https://www.mha.gov.in/")
S_NCRP = ("National Cyber Crime Reporting Portal", "https://cybercrime.gov.in/")
S_DP = ("Digital Police portal (CCTNS)", "https://digitalpolice.gov.in/")
S_NALSA = ("National Legal Services Authority", "https://nalsa.gov.in/")
S_SS = ("Sanchar Saathi (DoT)", "https://www.sancharsaathi.gov.in/")
S_NHRC = ("National Human Rights Commission", "https://nhrc.nic.in/")
S_NCW = ("National Commission for Women", "https://ncw.nic.in/")
S_ECOURTS = ("eCourts Services", "https://ecourts.gov.in/ecourts_home/")
S_NCH = ("National Consumer Helpline", "https://consumerhelpline.gov.in/")
S_CPGRAMS = ("CPGRAMS public grievance portal", "https://pgportal.gov.in/")
S_RBI = ("Reserve Bank of India", "https://www.rbi.org.in/")
S_NCRB = ("National Crime Records Bureau", "https://ncrb.gov.in/")

GUIDES = [
# ---------------------------------------------------------------- 1
{
"slug": "what-is-an-fir",
"title": "What is an FIR? Meaning, purpose and what it is not",
"short": "What an FIR is",
"desc": "An FIR is the police record that starts a criminal investigation in India. Learn what it means under Section 173 BNSS, who can file one and what it is not.",
"cat": "Basics", "need": "draft", "mins": 6,
"takeaways": [
 "An FIR (First Information Report) is the written record police make when they first learn of a cognizable offence.",
 "Since 1 July 2024 it is governed by Section 173 of the Bharatiya Nagarik Suraksha Sanhita (BNSS). Before that it was Section 154 CrPC.",
 "Anyone who knows about the offence can give the information. It is free, and you get a free copy.",
 "An FIR is the start of a case, not proof that anyone is guilty.",
],
"body": """
<p class="lede">An FIR, or First Information Report (प्रथम सूचना रिपोर्ट), is the document that sets the criminal justice system moving. Once police write it down, they have a legal duty to investigate.</p>

<h2 id="meaning">What the law says</h2>
<p>Under <span class="sec">Section 173(1) BNSS</span>, every piece of information about a <strong>cognizable offence</strong> given to the officer in charge of a police station must be recorded. Information can be given orally, in writing or by electronic communication. Oral information is written down by the officer, read over to you and signed by you. The substance is entered in a book kept in the form the state government prescribes. That entry is what everyone calls the FIR.</p>
<p>The BNSS replaced the Code of Criminal Procedure, 1973 from <strong>1 July 2024</strong>. Offences themselves are now defined in the Bharatiya Nyaya Sanhita (BNS), which replaced the Indian Penal Code. If the incident happened before that date, the old IPC sections still apply to it.</p>

<h2 id="cognizable">Cognizable and non-cognizable offences</h2>
<p>Whether you get an FIR depends on the kind of offence.</p>
<table class="t">
<thead><tr><th scope="col">Type</th><th scope="col">What police can do</th><th scope="col">Common examples</th></tr></thead>
<tbody>
<tr><td>Cognizable</td><td>Register an FIR and investigate without a magistrate's order; arrest without warrant in many cases.</td><td>Theft, robbery, cheating with loss of property, grievous hurt, rape, cruelty by husband, kidnapping, murder</td></tr>
<tr><td>Non-cognizable</td><td>Record the information (an NCR) and refer you to a magistrate; investigate only with a magistrate's order.</td><td>Simple hurt, criminal intimidation, defamation, insult, minor mischief</td></tr>
</tbody></table>
<p>You do not need to know which category applies. Describe what happened accurately and the officer decides. Our <a href="{R}tools/section-finder/">section finder</a> shows the classification for common offences.</p>

<h2 id="who">Who can file an FIR</h2>
<ul>
<li>The victim.</li>
<li>A relative, friend or anyone acting for the victim.</li>
<li>A witness, or anyone who knows an offence has been committed or is about to be.</li>
<li>A police officer who learns of the offence.</li>
</ul>
<p>You do not need a lawyer, a stamp paper or any fee. <mark>Under Section 173(2) BNSS a copy of the FIR must be given to you free of cost.</mark></p>

<h2 id="why">Why an FIR matters to you</h2>
<ul>
<li><strong>It creates a legal duty.</strong> Once registered, police must investigate and report to a court.</li>
<li><strong>It fixes your account early.</strong> Courts look closely at what was said first and how soon it was said.</li>
<li><strong>It unlocks other help.</strong> Insurance claims for stolen vehicles, blocking a stolen phone's IMEI, reissuing a passport or other documents, and victim compensation usually need an FIR or police report.</li>
<li><strong>It protects others.</strong> Registered crimes feed national crime records, which shape patrolling and policy. India registered 62.41 lakh cognizable crimes in 2023, according to the NCRB.</li>
</ul>

<h2 id="not">What an FIR is not</h2>
<ul>
<li><strong>Not a judgment.</strong> Naming someone in an FIR does not make them guilty. Guilt is decided at trial.</li>
<li><strong>Not a court case yet.</strong> A court gets involved when police file a chargesheet or closure report, or when you approach a magistrate.</li>
<li><strong>Not the place for guesses.</strong> Stick to what you saw or know. Giving false information to a public servant is an offence under <span class="sec">Section 217 BNS</span>.</li>
<li><strong>Not a lost-item report.</strong> For things you lost (not stolen), most states use a separate lost article report.</li>
</ul>

<h2 id="next">What to do next</h2>
<ol class="steps">
<li>Check that what happened is a crime and which route fits, using the <a href="{R}tools/which-route/">route finder</a>.</li>
<li>Write your account with the <a href="{R}tools/fir-draft-builder/">FIR draft builder</a>.</li>
<li>Follow the <a href="{R}guides/how-to-file-an-fir/">step-by-step filing guide</a>.</li>
</ol>
""",
"sources": [S_INDIACODE, S_MHA, S_NCRB],
"related": ["how-to-file-an-fir", "zero-fir", "ncr-non-cognizable-offence"],
},
# ---------------------------------------------------------------- 2
{
"slug": "how-to-file-an-fir",
"title": "How to file an FIR at a police station: step by step",
"short": "How to file an FIR",
"desc": "A practical, step-by-step guide to filing an FIR in India under Section 173 BNSS: what to prepare, what to say, what to check before signing and how to get your free copy.",
"cat": "Filing", "need": "draft", "mins": 8,
"takeaways": [
 "Write your account before you go: who, what, when, where, how, witnesses and property.",
 "You can file at any police station (Zero FIR), not only the one where the crime happened.",
 "Read the FIR before you sign it. Never sign a blank or incomplete page.",
 "Take your free copy with the FIR number, date and police station, and note the investigating officer's name.",
],
"body": """
<p class="lede">Filing an FIR is a right, not a favour. Going in prepared shortens the visit and makes the record accurate. This is the sequence that works.</p>

<div class="callout callout--urgent"><p><strong>If someone is in danger now, call 112 first.</strong> For money lost online, call 1930 before anything else; minutes matter. See the <a href="{R}guides/cyber-fraud-what-to-do/">cyber fraud guide</a>.</p></div>

<h2 id="steps">The steps</h2>
<ol class="steps">
<li><strong>Write it down first.</strong> Before you go, write a plain account in your own words. Cover: your name and contact; what happened, in order; date and time (or the window, such as 'between 11 pm on 3 March and 7 am on 4 March'); exact place; who did it, or a description; witnesses; anything taken, with value and identifying numbers (IMEI, chassis and engine number, serial numbers); injuries; evidence you hold; and why you are reporting late, if you are. The <a href="{R}tools/fir-draft-builder/">FIR draft builder</a> structures this for you and prints a ready letter.</li>
<li><strong>Choose a police station.</strong> The station with jurisdiction over the place of the offence is fastest for investigation. If that is not practical, any station must register a <a href="{R}guides/zero-fir/">Zero FIR</a> and transfer it.</li>
<li><strong>Give the information to the officer in charge.</strong> Ask for the Station House Officer (SHO) or the duty officer. Hand over your written account, or speak and let the officer write it. Oral information must be reduced to writing and read over to you (<span class="sec">Section 173(1)(i) BNSS</span>).</li>
<li><strong>Read before you sign.</strong> Check names, dates, times, the place, the sequence of events and the property list. If something is wrong or missing, ask for it to be corrected before signing. You can ask for it to be read in a language you understand. Do not sign blank or partly filled pages.</li>
<li><strong>Collect your free copy.</strong> <mark>Section 173(2) BNSS entitles you to a copy free of cost.</mark> Check it shows the FIR number, date, time, police station and sections.</li>
<li><strong>Note the investigating officer.</strong> Write down the IO's name, rank and phone number, and the station's landline.</li>
<li><strong>Keep a file.</strong> Keep the FIR copy, your written account, receipts and evidence in one folder. Add every later document. The <a href="{R}tools/incident-timeline/">incident timeline</a> tool helps.</li>
<li><strong>Follow up.</strong> Police must tell you how the investigation is progressing within 90 days (<span class="sec">Section 193(3)(ii) BNSS</span>). See <a href="{R}guides/after-the-fir/">what happens after an FIR</a>.</li>
</ol>

<h2 id="carry">What to carry</h2>
<ul class="check">
<li>Photo ID (Aadhaar, voter ID, driving licence or passport)</li>
<li>Two copies of your written account</li>
<li>Bills, warranty cards or registration papers for stolen items</li>
<li>Photos, screenshots, CCTV clips or links (on a phone or pen drive)</li>
<li>Medical papers if anyone was hurt</li>
<li>Names and phone numbers of witnesses</li>
</ul>

<h2 id="women">Special protections</h2>
<p>For offences such as rape, sexual harassment, stalking, voyeurism and acid attack, the information is recorded by a woman police officer or any woman officer. If the person is temporarily or permanently mentally or physically disabled, the information is recorded at their residence or a place of their choice, with an interpreter or special educator where needed, and the recording is videographed. Read the <a href="{R}guides/complaints-by-women/">guide for women</a>.</p>

<h2 id="refuse">If the officer will not register it</h2>
<p>Stay calm and polite. Ask whether they are refusing, and why. Keep a received copy of your written complaint if possible (ask for a stamp or signature on your copy). Then use your remedies: write to the Superintendent of Police under <span class="sec">Section 173(4) BNSS</span>, and if needed apply to a magistrate under <span class="sec">Section 175(3)</span>. The <a href="{R}guides/police-refuse-to-register-fir/">refusal guide</a> and the <a href="{R}tools/refusal-letter/">refusal letter generator</a> walk you through both.</p>

<h2 id="avoid">Mistakes to avoid</h2>
<ul>
<li><strong>Exaggerating.</strong> Contradictions between your FIR and later statements are used against you in court.</li>
<li><strong>Naming people you only suspect as if you saw them.</strong> Say 'I suspect' and why.</li>
<li><strong>Waiting.</strong> If you could not report quickly, say why in the FIR. A delay explained is far better than a delay unexplained.</li>
<li><strong>Paying anyone.</strong> There is no fee. Anyone offering to 'get the FIR done' for money is committing an offence.</li>
</ul>
""",
"sources": [S_INDIACODE, S_DP, S_MHA],
"related": ["zero-fir", "police-refuse-to-register-fir", "evidence-checklist"],
},
# ---------------------------------------------------------------- 3
{
"slug": "e-fir-online",
"title": "e-FIR: how to file an FIR online in India",
"short": "File an e-FIR online",
"desc": "How e-FIRs work under Section 173(1)(ii) BNSS, which cases states accept online, the three-day signature rule, and how to avoid fake police portals.",
"cat": "Filing", "need": "efir", "mins": 7,
"takeaways": [
 "BNSS lets information about a cognizable offence be given electronically; it is taken on record once you sign within three days.",
 "Most states accept online FIRs for vehicle theft, mobile theft and property theft with unknown accused.",
 "Cyber financial fraud goes to 1930 and cybercrime.gov.in, not a state theft form.",
 "An online complaint is not an FIR until you receive an FIR number.",
],
"body": """
<p class="lede">You can now start an FIR from your phone. The law caught up in 2024, and most state police forces run citizen portals. Here is how it works, and where it trips people up.</p>

<h2 id="law">The legal basis</h2>
<p><span class="sec">Section 173(1)(ii) BNSS</span> says information about a cognizable offence may be given by electronic communication. It is <mark>taken on record once the person giving it signs within three days</mark>. In practice your state's process decides how you sign: some ask you to visit the station, others use OTP or digital verification. Watch the confirmation message and do not let the three days lapse. The <a href="{R}tools/deadline-calculator/">deadline calculator</a> shows your date.</p>

<h2 id="what">What you can usually file online</h2>
<table class="t">
<thead><tr><th scope="col">Situation</th><th scope="col">Typical online route</th></tr></thead>
<tbody>
<tr><td>Vehicle stolen (two-wheeler, car)</td><td>State e-FIR, often limited to unknown accused and no violence</td></tr>
<tr><td>Mobile phone stolen</td><td>State e-FIR or lost report, then IMEI block on Sanchar Saathi</td></tr>
<tr><td>Property theft, accused unknown</td><td>State e-FIR in many states</td></tr>
<tr><td>Lost (not stolen) documents or items</td><td>Lost article report, not an FIR</td></tr>
<tr><td>Money lost to online fraud</td><td>1930 and cybercrime.gov.in; larger losses may be converted to an e-Zero FIR</td></tr>
<tr><td>Assault, sexual offences, threats with known accused</td><td>Usually the station; online complaint as a first step in some states</td></tr>
</tbody></table>
<p>Every state is different. Our <a href="{R}states/">state portal directory</a> lists each official police site and what it offers.</p>

<h2 id="how">How to file an e-FIR</h2>
<ol class="steps">
<li>Open your state police website by typing the address yourself or from our directory. Check it ends in <strong>.gov.in</strong> or <strong>.nic.in</strong>.</li>
<li>Register with your mobile number and OTP. Keep your ID handy.</li>
<li>Choose the right form: e-FIR, theft, lost article or general complaint.</li>
<li>Fill in the incident details. Paste from your <a href="{R}tools/fir-draft-builder/">prepared draft</a> to avoid typing under stress.</li>
<li>Upload supporting documents: vehicle RC, invoice, IMEI box photo, CCTV stills.</li>
<li>Submit and save the acknowledgement or reference number. Screenshot it.</li>
<li>Complete the signature or verification step within three days.</li>
<li>Download or collect the FIR copy once it is registered. It carries an FIR number; a complaint number alone is not an FIR.</li>
</ol>

<h2 id="cyber">Cyber fraud is a separate track</h2>
<p>If money left your account, call <strong>1930</strong> immediately and report on <strong>cybercrime.gov.in</strong>. The 1930 system (CFCFRMS) alerts banks to freeze money in transit. Since 2021 it has helped save more than ₹8,189 crore across over 23.61 lakh complaints, according to figures the government gave Parliament. Several states now convert larger cyber financial fraud complaints into an e-Zero FIR automatically. Read the <a href="{R}guides/cyber-fraud-what-to-do/">cyber fraud guide</a>.</p>

<h2 id="fake">Avoid fake portals and paid 'FIR agents'</h2>
<ul>
<li>Police never charge to register an FIR, online or offline.</li>
<li>Fake websites and apps copy police logos and ask for a 'processing fee'. Close them.</li>
<li>Search ads can point to look-alike sites. Use the address from our directory or type it yourself.</li>
<li>FiR.in is an independent guide. We do not file FIRs and we never ask for payment to register one.</li>
</ul>
""",
"sources": [S_INDIACODE, S_DP, S_NCRP, S_SS],
"related": ["how-to-file-an-fir", "cyber-fraud-what-to-do", "lost-phone-or-documents"],
},
# ---------------------------------------------------------------- 4
{
"slug": "zero-fir",
"title": "Zero FIR: file at any police station in India",
"short": "Zero FIR explained",
"desc": "Zero FIR lets you register an FIR at any police station regardless of where the crime happened. How it works under Section 173(1) BNSS and what to say at the station.",
"cat": "Filing", "need": "refused", "mins": 5,
"takeaways": [
 "A Zero FIR is registered at any police station, irrespective of where the offence happened.",
 "BNSS made it statutory in Section 173(1); earlier it rested on court rulings and circulars.",
 "The station registers it, then transfers it to the police station with jurisdiction.",
 "It matters most for crimes while travelling, crimes against women, highway accidents and fraud.",
],
"body": """
<p class="lede">You should never be sent away because you are 'at the wrong station'. Zero FIR exists so jurisdiction does not delay justice.</p>

<h2 id="what">What a Zero FIR is</h2>
<p><span class="sec">Section 173(1) BNSS</span> requires information about a cognizable offence to be recorded <mark>irrespective of the area where the offence is committed</mark>. When a station records an offence outside its area, it is numbered as a 'Zero' FIR and transferred to the station with jurisdiction, which re-registers it with its own number and investigates.</p>
<p>The idea came from the Justice Verma Committee after the 2012 Delhi gang rape and was applied through court rulings and government advisories. The BNSS turned it into a clear statutory duty.</p>

<h2 id="when">When it helps most</h2>
<ul>
<li>You were robbed, assaulted or harassed while travelling.</li>
<li>A woman wants to report at the station nearest to her home or safe place.</li>
<li>A road accident happened on a highway between districts.</li>
<li>The jurisdictional station is far away, hostile or connected to the accused.</li>
<li>Fraud where you do not know where the accused is.</li>
</ul>

<h2 id="say">What to say at the station</h2>
<div class="script"><p>"I want to report a cognizable offence. It happened in [place]. Please register a Zero FIR under Section 173(1) of the BNSS and transfer it to the station with jurisdiction. I would like my free copy under Section 173(2)."</p></div>

<h2 id="after">After registration</h2>
<ol class="steps">
<li>Take your copy, marked as a Zero FIR.</li>
<li>Ask which station it will be transferred to, and when.</li>
<li>After a few days, contact that station for the new FIR number and IO details.</li>
<li>Track it on the state portal using the new number.</li>
</ol>

<h2 id="ezero">e-Zero FIR for cyber financial fraud</h2>
<p>The Indian Cyber Crime Coordination Centre began converting larger cyber financial fraud complaints from 1930 and the NCRP into e-Zero FIRs, starting with a pilot in Delhi in 2025. States including Gujarat have since launched their own e-Zero FIR systems. The aim is to move investigation and fund freezing faster. Thresholds and coverage differ by state, so report on 1930 first and ask whether your complaint was converted.</p>

<h2 id="refusal">If a station refuses a Zero FIR</h2>
<p>Refusing to record information about a cognizable offence breaks a statutory duty. Note the time, officer and reason. Write to the SP under <span class="sec">Section 173(4) BNSS</span>. For certain offences against women, a public servant who fails to record the information commits an offence under <span class="sec">Section 199 BNS</span>. See the <a href="{R}guides/police-refuse-to-register-fir/">refusal guide</a>.</p>
""",
"sources": [S_INDIACODE, S_MHA, S_NCRP],
"related": ["police-refuse-to-register-fir", "complaints-by-women", "e-fir-online"],
},
# ---------------------------------------------------------------- 5
{
"slug": "police-refuse-to-register-fir",
"title": "Police refused to register your FIR? Your remedies, in order",
"short": "If police refuse your FIR",
"desc": "What to do when police refuse to register an FIR: Lalita Kumari, the 14-day preliminary enquiry, writing to the SP under Section 173(4) BNSS and applying to a magistrate.",
"cat": "Problems", "need": "refused", "mins": 9,
"takeaways": [
 "If the information discloses a cognizable offence, registration is mandatory (Lalita Kumari, Supreme Court, 2013).",
 "Only offences punishable with 3 to under 7 years allow a preliminary enquiry, with a DSP's permission, finished within 14 days.",
 "Next step: send the substance of your complaint in writing to the SP or DCP (Section 173(4) BNSS).",
 "Then: apply to a Judicial Magistrate under Section 175(3) BNSS, supported by an affidavit, or file a private complaint.",
],
"body": """
<p class="lede">Police refusals are common. The law gives you a clear ladder of remedies. Climb it in order and keep paper at every step.</p>

<h2 id="law">The rule: registration is not optional</h2>
<p>In <em>Lalita Kumari v. Government of Uttar Pradesh</em> (2013), a Constitution Bench of the Supreme Court held that registering an FIR is mandatory when information discloses a cognizable offence. Police cannot first decide whether the information is true or reliable; that is what investigation is for.</p>
<p>The BNSS keeps that rule with one statutory exception. Under <span class="sec">Section 173(3) BNSS</span>, for cognizable offences punishable with <strong>three years or more but less than seven years</strong>, the officer in charge may, with permission from an officer not below Deputy Superintendent of Police, conduct a <strong>preliminary enquiry to see whether a prima facie case exists, completed within 14 days</strong>. Outside that bracket there is no general power to stall.</p>

<h2 id="ladder">The ladder of remedies</h2>
<ol class="steps">
<li><strong>At the station, ask for the refusal in writing.</strong> Politely ask the officer to note your complaint and the reason for not registering it. Get a stamped or signed received copy of your written complaint. Note the date, time and names.</li>
<li><strong>Write to the SP or DCP.</strong> Under <span class="sec">Section 173(4) BNSS</span>, if the officer in charge refuses, you may send the substance of the information, in writing and by post, to the Superintendent of Police (or DCP in a commissionerate). If satisfied that a cognizable offence is disclosed, the SP investigates personally or directs a subordinate. Send by registered post with acknowledgement, and email the SP office too. Use the <a href="{R}tools/refusal-letter/">refusal letter generator</a>.</li>
<li><strong>Apply to the Judicial Magistrate.</strong> If the SP does not act, apply under <span class="sec">Section 175(3) BNSS</span> asking the magistrate to order registration and investigation. The application must be supported by an affidavit, and the magistrate may make an inquiry and consider the police officer's submission. Attach proof that you approached the SP. A lawyer, or free legal aid through the DLSA, helps here.</li>
<li><strong>Or file a private complaint.</strong> You can also file a complaint directly before the magistrate under <span class="sec">Section 223 BNSS</span>. See <a href="{R}guides/complaint-to-magistrate/">complaining to a magistrate</a>.</li>
<li><strong>Complain about the officer.</strong> Separately, you can complain to the SP, the State Police Complaints Authority where one exists, the State Human Rights Commission or the NHRC (helpline 14433).</li>
</ol>

<h2 id="women">Refusals in offences against women</h2>
<p>A public servant who fails to record information given under Section 173(1) about specified offences, including rape, sexual offences and acid attack, commits an offence under <span class="sec">Section 199 BNS</span>. Say so, calmly, if you face refusal in such a case.</p>

<h2 id="reasons">Common excuses and what is true</h2>
<table class="t">
<thead><tr><th scope="col">What you may hear</th><th scope="col">The position</th></tr></thead>
<tbody>
<tr><td>"Not our area."</td><td>Zero FIR: any station must register and transfer (Section 173(1)).</td></tr>
<tr><td>"Bring proof first."</td><td>You give information; police investigate. Proof is not a precondition.</td></tr>
<tr><td>"Settle it between yourselves."</td><td>Only compoundable offences can be settled, and that is your choice, not a reason to refuse.</td></tr>
<tr><td>"File it online."</td><td>Online is an option, not a substitute for the station's duty.</td></tr>
<tr><td>"It's a civil matter."</td><td>Sometimes true (pure contract disputes). If there was cheating or breach of trust with dishonest intent, it can also be criminal. Ask for the reason in writing.</td></tr>
<tr><td>"We will do an enquiry."</td><td>Allowed only for 3 to under 7 year offences, with DSP permission, within 14 days.</td></tr>
</tbody></table>

<h2 id="tips">Make your file strong</h2>
<ul>
<li>Keep every received copy, postal receipt and email.</li>
<li>Keep a dated note of each visit and call. The <a href="{R}tools/incident-timeline/">timeline tool</a> builds a clean record.</li>
<li>Stay factual and polite in every letter. Judges read them.</li>
</ul>
""",
"sources": [S_INDIACODE, S_NHRC, S_NALSA],
"related": ["complaint-to-magistrate", "zero-fir", "how-to-file-an-fir"],
},
# ---------------------------------------------------------------- 6
{
"slug": "fir-copy-and-status",
"title": "How to get your FIR copy and check FIR status online",
"short": "FIR copy and status",
"desc": "Your right to a free FIR copy, how to download an FIR online, when FIRs are not uploaded, and how to track investigation status in India.",
"cat": "After filing", "need": "status", "mins": 6,
"takeaways": [
 "You get a free copy at registration (Section 173(2) BNSS).",
 "The Supreme Court directed FIRs be uploaded online within 24 hours, except sensitive cases (Youth Bar Association, 2016).",
 "Track progress on your state portal or Digital Police with the FIR number, police station and year.",
 "Police must inform you of investigation progress within 90 days (Section 193(3)(ii) BNSS).",
],
"body": """
<p class="lede">An FIR number is your key to everything that follows. Here is how to get the copy, find it online and keep track.</p>

<h2 id="copy">Your free copy</h2>
<p><mark>Section 173(2) BNSS: a copy of the information as recorded is given forthwith, free of cost, to the informant or the victim.</mark> Check that the copy shows the FIR number, date and time of registration, police station, district, the sections applied and your account.</p>

<h2 id="online">Downloading an FIR online</h2>
<p>In <em>Youth Bar Association of India v. Union of India</em> (2016), the Supreme Court directed that FIRs be uploaded on police websites within 24 hours of registration, so accused persons and others can see them. Sensitive cases, such as sexual offences, offences against children and insurgency, can be kept off the website; the decision is taken by a senior officer.</p>
<ol class="steps">
<li>Open your state police citizen portal from our <a href="{R}states/">state directory</a>, or the national <a href="https://digitalpolice.gov.in/" rel="noopener" target="_blank">Digital Police portal</a>.</li>
<li>Find 'View FIR', 'FIR search' or 'Download FIR'.</li>
<li>Enter the district, police station, year and FIR number. Some states let you search by date range.</li>
<li>Download the PDF and save it with the FIR number in the file name.</li>
</ol>
<p>If your FIR is not online, it may be marked sensitive. Ask the station or SP office; as informant you are still entitled to a copy.</p>

<h2 id="status">Tracking status</h2>
<ul>
<li><strong>Online:</strong> many state portals show investigation status and the IO's name.</li>
<li><strong>Through the IO:</strong> call or visit with your FIR number. Ask what has been done, what is pending and if they need anything from you.</li>
<li><strong>Your 90-day right:</strong> under <span class="sec">Section 193(3)(ii) BNSS</span> police must inform the informant or victim of progress within 90 days, including by electronic communication. Use the <a href="{R}tools/deadline-calculator/">deadline calculator</a>.</li>
<li><strong>In court:</strong> once a chargesheet or closure report is filed, the case gets a court number. Track it on <a href="https://ecourts.gov.in/ecourts_home/" rel="noopener" target="_blank">eCourts</a> by CNR number or by FIR number in many districts.</li>
</ul>

<h2 id="closure">If police file a closure report</h2>
<p>When police conclude there is not enough evidence, they file a closure report. The court must give you notice. You can file a <strong>protest petition</strong> asking the magistrate to reject it, order further investigation or take cognizance. Do this promptly with a lawyer or free legal aid.</p>
""",
"sources": [S_INDIACODE, S_DP, S_ECOURTS],
"related": ["after-the-fir", "how-to-file-an-fir", "complaint-to-magistrate"],
},
# ---------------------------------------------------------------- 7
{
"slug": "cyber-fraud-what-to-do",
"title": "Cyber fraud? What to do in the first hour",
"short": "Cyber fraud: first hour",
"desc": "Lost money to UPI, card or online fraud in India? Call 1930, report on cybercrime.gov.in, alert your bank and preserve evidence. A step-by-step first-response plan.",
"cat": "Cyber", "need": "cyber", "mins": 7,
"takeaways": [
 "Call 1930 immediately. The first hour is the best chance to freeze money in transit.",
 "Report on cybercrime.gov.in with every transaction ID (UTR), amount, time and account or UPI ID.",
 "Tell your bank to block cards and accounts. Quick reporting limits your liability under RBI rules.",
 "Nobody can 'recover' your money for a fee. Recovery offers are a second scam.",
],
"body": """
<p class="lede">Cyber fraud moves money in minutes through chains of mule accounts. The faster you report, the more likely banks can freeze it. Do these steps in this order.</p>

<div class="callout callout--urgent"><p><strong>Call 1930 now.</strong> Keep your bank statement or SMS alerts open while you call. Then come back to this page.</p><p><a class="btn btn--stamp" href="tel:1930">Call 1930</a></p></div>

<h2 id="scale">Why speed matters</h2>
<p>The National Cyber Crime Reporting Portal received 24.02 lakh complaints in 2025, with ₹22,495 crore reported lost, according to figures the government gave Parliament. The 1930 system (CFCFRMS) works by alerting the first banks in the chain to put a hold on money before it is withdrawn or moved again. Once it is spread across many accounts or withdrawn as cash, freezing is far harder.</p>

<h2 id="steps">The first-response plan</h2>
<ol class="steps">
<li><strong>Call 1930.</strong> Give your name, phone, bank, and for each transaction: amount, date and time, UTR or reference number, and the receiving UPI ID or account. You get an acknowledgement number.</li>
<li><strong>Call your bank's official number.</strong> Ask them to block the card, UPI or net banking and to flag the transactions as fraud. Ask for a reference number. Under RBI rules, if a third party caused the fraud and you report it within three working days, your liability is generally zero; it is limited for reports in four to seven working days.</li>
<li><strong>Complete the NCRP report.</strong> On <a href="https://cybercrime.gov.in/" rel="noopener" target="_blank">cybercrime.gov.in</a>, choose financial fraud, enter the 1930 acknowledgement if you have one and add every transaction. Upload screenshots.</li>
<li><strong>Preserve evidence.</strong> Do not delete chats, call logs or apps. Screenshot the scammer's profile, numbers, links, payment requests and your bank SMS. Note URLs. Export chats if the app allows.</li>
<li><strong>Secure your accounts.</strong> Change passwords and UPI PINs from a clean device. Remove any screen-sharing or 'support' app you installed. Turn on two-factor authentication.</li>
<li><strong>Report the number.</strong> Flag fraud calls, SMS and WhatsApp numbers on Sanchar Saathi's Chakshu facility. Report the profile on the platform used.</li>
<li><strong>Follow up for an FIR.</strong> Larger losses are increasingly converted to e-Zero FIRs. Otherwise visit the cyber police station or your local station with your NCRP acknowledgement and ask for an FIR (cheating, Section 318 BNS; identity theft and cheating by personation using a computer, Sections 66C and 66D of the IT Act).</li>
</ol>
<p>The <a href="{R}tools/cyber-fraud-checklist/">cyber fraud checklist</a> keeps your transaction list in one place and exports it in the format the portal asks for.</p>

<h2 id="recovery">The recovery-scam trap</h2>
<ul>
<li>Fake 'recovery agents', 'cyber lawyers' and 'RBI officers' contact victims and ask for a fee to get money back. It is a second fraud.</li>
<li>Refunds come through your bank or a court order after police freeze the money, never through a private agent.</li>
<li>FiR.in never charges victims and does not work with recovery agents.</li>
</ul>

<h2 id="types">Common frauds in India</h2>
<ul>
<li><strong>Investment and trading scams:</strong> fake apps and WhatsApp groups promising high returns. Officials told Parliament these caused most of the money lost in 2025.</li>
<li><strong>Digital arrest:</strong> fake police or agency officers on video call. Read the <a href="{R}guides/digital-arrest-scam/">digital arrest guide</a>.</li>
<li><strong>Task and part-time job scams:</strong> small payouts for 'likes', then demands for deposits.</li>
<li><strong>UPI collect requests and QR scams:</strong> you approve a payment while thinking you will receive money.</li>
<li><strong>Fake customer care:</strong> search results or ads with fake helpline numbers that ask you to install a screen-sharing app.</li>
</ul>
""",
"sources": [S_NCRP, S_SS, S_RBI, S_MHA],
"related": ["digital-arrest-scam", "e-fir-online", "evidence-checklist"],
},
# ---------------------------------------------------------------- 8
{
"slug": "digital-arrest-scam",
"title": "'Digital arrest' scam: how it works and what to do",
"short": "Digital arrest scam",
"desc": "No police, CBI, ED or customs officer can arrest you over a video call. How the digital arrest scam works, the warning signs and how to report it in India.",
"cat": "Cyber", "need": "cyber", "mins": 5,
"takeaways": [
 "There is no such thing as a 'digital arrest' in Indian law.",
 "Real agencies do not demand money to 'verify' your account or 'clear your name'.",
 "Hang up, call 1930 and tell a family member. Shame is what scammers rely on.",
 "Report the numbers on Chakshu (Sanchar Saathi) and the incident on cybercrime.gov.in.",
],
"body": """
<p class="lede">A caller says your parcel had drugs, your Aadhaar was used for money laundering or a case is filed against you. Then a 'police officer' appears on video, in uniform, in what looks like a station. You are told not to leave the call or tell anyone. This is a scam.</p>

<h2 id="truth">The legal reality</h2>
<ul>
<li>No law in India allows a person to be arrested, held or interrogated over a video call.</li>
<li>Police, CBI, ED, NCB, customs and courts do not ask you to transfer money to a 'safe' or 'verification' account.</li>
<li>Arrests happen in person, with an arrest memo, grounds of arrest and the right to inform a relative and meet a lawyer (Sections 36, 47, 48 and 38 BNSS).</li>
<li>Impersonating a public servant is itself an offence (Section 204 BNS), as is cheating by personation (Section 319 BNS; Section 66D of the IT Act).</li>
</ul>

<h2 id="signs">Warning signs</h2>
<ul class="check">
<li>An unexpected call or IVR about a parcel, SIM, Aadhaar, bank account or 'case'.</li>
<li>Transfer of the call to an 'officer', often on WhatsApp or Skype.</li>
<li>Uniforms, logos, fake warrants or letters on screen.</li>
<li>Pressure to stay on camera and not tell family.</li>
<li>A demand to move savings, break deposits or take a loan to 'prove innocence'.</li>
</ul>

<h2 id="do">What to do</h2>
<ol class="steps">
<li>End the call. You are not under arrest.</li>
<li>Tell someone you trust right away.</li>
<li>If you paid anything, call <strong>1930</strong> at once and follow the <a href="{R}guides/cyber-fraud-what-to-do/">first-hour plan</a>.</li>
<li>Report the numbers and profiles on Sanchar Saathi's Chakshu and on the messaging app.</li>
<li>Report on cybercrime.gov.in, even if you did not pay. It helps trace the gang.</li>
</ol>

<h2 id="family">Protect older relatives</h2>
<p>Government data shows over 1 lakh senior citizens reported financial cyber fraud in 2025. Share this page with parents and grandparents, and agree on a family rule: no money moves on a stranger's instructions without a call to a family member first.</p>
""",
"sources": [S_NCRP, S_SS, S_MHA],
"related": ["cyber-fraud-what-to-do", "your-rights-if-arrested", "evidence-checklist"],
},
# ---------------------------------------------------------------- 9
{
"slug": "lost-phone-or-documents",
"title": "Lost or stolen phone and documents: FIR or lost report?",
"short": "Lost phone or documents",
"desc": "When you need an FIR and when a lost article report is enough for a phone, Aadhaar, PAN, passport or licence, and how to block a stolen phone on Sanchar Saathi.",
"cat": "Everyday", "need": "documents", "mins": 6,
"takeaways": [
 "Stolen means theft, a cognizable offence: you need an FIR (often possible as an e-FIR).",
 "Lost means a lost article report, which many states issue online in minutes.",
 "Block a lost or stolen phone's IMEI on Sanchar Saathi with the police report, a duplicate SIM and ID.",
 "Passport and some licence reissues ask for a police report. Keep the PDF safe.",
],
"body": """
<p class="lede">The first question is simple: was it taken, or did you lose it? The answer decides the paperwork.</p>

<h2 id="which">FIR or lost report</h2>
<table class="t">
<thead><tr><th scope="col">What happened</th><th scope="col">What you need</th></tr></thead>
<tbody>
<tr><td>Phone snatched or pickpocketed</td><td>FIR for theft or snatching (Sections 303 and 304 BNS)</td></tr>
<tr><td>Bag stolen with documents</td><td>FIR for theft, listing each document</td></tr>
<tr><td>Left the phone in a cab, can't trace it</td><td>Lost article report</td></tr>
<tr><td>Documents lost while moving house</td><td>Lost article report</td></tr>
</tbody></table>
<p>Many states offer online lost reports (Delhi, Karnataka, Tamil Nadu, Punjab and others). Check your state in the <a href="{R}states/">directory</a>.</p>

<h2 id="phone">Phone: block it in three steps</h2>
<ol class="steps">
<li><strong>Report to police.</strong> FIR for theft or a lost report. Note the IMEI number from the box or invoice.</li>
<li><strong>Get a duplicate SIM</strong> from your operator for the lost number; you need it for OTP.</li>
<li><strong>Block the IMEI on Sanchar Saathi.</strong> On <a href="https://www.sancharsaathi.gov.in/" rel="noopener" target="_blank">sancharsaathi.gov.in</a>, use 'Block your lost or stolen mobile'. Upload the police report, give the duplicate SIM number for OTP and an ID proof. The invoice is optional. Save the request ID; you use it to unblock if the phone is found.</li>
</ol>
<p>Also change passwords for email, banking and social apps, and ask your bank to watch for unusual transactions. If money moves, call 1930.</p>

<h2 id="docs">Documents</h2>
<ul>
<li><strong>Aadhaar:</strong> order a reprint or download e-Aadhaar from UIDAI. Lock biometrics from the mAadhaar app or website.</li>
<li><strong>PAN:</strong> apply for a reprint through the official PAN service providers.</li>
<li><strong>Passport:</strong> apply for reissue on Passport Seva; a police report for loss or theft is required.</li>
<li><strong>Driving licence and RC:</strong> apply for duplicates through the Parivahan portal or RTO; most states ask for the police report.</li>
<li><strong>Bank cards and cheque books:</strong> block immediately through the bank's official app or number.</li>
</ul>

<h2 id="insurance">Insurance claims</h2>
<p>For a stolen vehicle or insured phone, insurers need the FIR, and for vehicles usually a police 'untraced' report after investigation. Inform the insurer within the policy's notice period, usually within days.</p>
""",
"sources": [S_SS, S_DP],
"related": ["e-fir-online", "how-to-file-an-fir", "evidence-checklist"],
},
# ---------------------------------------------------------------- 10
{
"slug": "ncr-non-cognizable-offence",
"title": "NCR: what happens when police record a non-cognizable report",
"short": "NCR (non-cognizable)",
"desc": "What a Non-Cognizable Report (NCR) is under Section 174 BNSS, which offences it covers, why police cannot investigate without a magistrate and what you can do next.",
"cat": "Basics", "need": "draft", "mins": 5,
"takeaways": [
 "For non-cognizable offences, police enter the information in a register and refer you to a magistrate (Section 174 BNSS).",
 "Police cannot investigate a non-cognizable case without a magistrate's order.",
 "Ask for a copy of the NCR. It documents that you reported.",
 "If the facts actually show a cognizable offence, insist on an FIR.",
],
"body": """
<p class="lede">Sometimes you leave a police station with an NCR, not an FIR. It is not a brush-off by itself, but you should understand what it means.</p>

<h2 id="law">What the law says</h2>
<p>Under <span class="sec">Section 174 BNSS</span>, when information about a non-cognizable offence is given, the officer enters the substance in a register and refers the informant to the magistrate. The BNSS adds that police forward a daily diary report of such cases to the magistrate fortnightly. No officer may investigate a non-cognizable case without a magistrate's order.</p>

<h2 id="examples">Offences that are usually non-cognizable</h2>
<ul>
<li>Voluntarily causing (simple) hurt, Section 115(2) BNS</li>
<li>Criminal intimidation, Section 351(2) BNS</li>
<li>Intentional insult to provoke breach of peace, Section 352 BNS</li>
<li>Defamation, Section 356 BNS</li>
<li>Minor mischief, assault without injury</li>
</ul>
<p>Look up others in the <a href="{R}tools/section-finder/">section finder</a>.</p>

<h2 id="next">What you can do</h2>
<ol class="steps">
<li><strong>Get a copy of the NCR</strong> with its number and date.</li>
<li><strong>Check the facts.</strong> If a weapon was used, injuries are serious, property was taken or threats were to cause death or grievous hurt, the offence may be cognizable. Ask for an FIR and the reason in writing if refused.</li>
<li><strong>Approach the magistrate</strong> with the NCR, asking for an order to investigate, or file a <a href="{R}guides/complaint-to-magistrate/">private complaint</a>.</li>
<li><strong>Use other remedies in parallel</strong> where they fit: protection orders under the Domestic Violence Act, or a civil suit for defamation.</li>
</ol>
""",
"sources": [S_INDIACODE],
"related": ["what-is-an-fir", "complaint-to-magistrate", "police-refuse-to-register-fir"],
},
# ---------------------------------------------------------------- 11
{
"slug": "fir-filed-against-you",
"title": "An FIR has been filed against you: what to do now",
"short": "FIR against you",
"desc": "If an FIR is filed against you in India: get a copy, respond to notices, anticipatory bail under Section 482 BNSS, quashing under Section 528 and your rights if arrested.",
"cat": "Problems", "need": "against", "mins": 8,
"takeaways": [
 "Get a copy of the FIR first; most are online within 24 hours.",
 "Do not ignore police notices. For offences up to 7 years, a notice of appearance often replaces arrest.",
 "You can seek anticipatory bail (Section 482 BNSS) from a Sessions Court or High Court.",
 "A false or abusive FIR can be quashed by the High Court (Section 528 BNSS).",
],
"body": """
<p class="lede">Being named in an FIR is frightening, but it is an allegation, not a verdict. What you do in the first days matters.</p>

<h2 id="first">First steps</h2>
<ol class="steps">
<li><strong>Get the FIR.</strong> Download it from the state portal (see <a href="{R}guides/fir-copy-and-status/">FIR copy and status</a>) or ask a lawyer to obtain it. Read the sections applied.</li>
<li><strong>Speak to a lawyer early.</strong> If you cannot afford one, free legal aid is available through the District Legal Services Authority. Call NALSA on 15100.</li>
<li><strong>Do not contact the complainant</strong> to argue, plead or pressure. Threats are separate offences and hurt your bail chances.</li>
<li><strong>Preserve your evidence:</strong> messages, emails, location history, bills, witnesses.</li>
<li><strong>Respond to every notice.</strong> Attend when called, with your lawyer's advice. Ignoring a notice of appearance can lead to arrest.</li>
</ol>

<h2 id="arrest">Will you be arrested?</h2>
<p>For offences punishable with imprisonment up to seven years, the Supreme Court in <em>Arnesh Kumar v. State of Bihar</em> (2014) held that arrest is not automatic; police must be satisfied arrest is necessary and record reasons. <span class="sec">Section 35 BNSS</span> keeps this structure, and <span class="sec">Section 35(3)</span> provides for a notice of appearance instead of arrest. For offences punishable with less than three years, arrest of a person who is infirm or over 60 needs permission from an officer not below DSP (Section 35(7)).</p>

<h2 id="bail">Bail options</h2>
<table class="t">
<thead><tr><th scope="col">Option</th><th scope="col">When</th><th scope="col">BNSS (old CrPC)</th></tr></thead>
<tbody>
<tr><td>Bail as of right</td><td>Bailable offences</td><td>478 (436)</td></tr>
<tr><td>Regular bail</td><td>Non-bailable offences, after arrest</td><td>480 (437), 483 (439)</td></tr>
<tr><td>Anticipatory bail</td><td>Before arrest, when you fear arrest in a non-bailable offence</td><td>482 (438)</td></tr>
</tbody></table>

<h2 id="quash">Quashing a false FIR</h2>
<p>The High Court can quash an FIR under its inherent powers in <span class="sec">Section 528 BNSS</span> (earlier Section 482 CrPC) where, taken at face value, it discloses no offence, is plainly absurd, or is filed with malice to settle scores. For compoundable offences, parties who have genuinely settled can also seek quashing. In serious offences courts are cautious.</p>

<h2 id="rights">Your rights if arrested</h2>
<p>You must be told the grounds of arrest, allowed to inform a relative or friend, examined medically, allowed to meet a lawyer during interrogation and produced before a magistrate within 24 hours. Read <a href="{R}guides/your-rights-if-arrested/">your rights if arrested</a>.</p>

<h2 id="dont">Things that make it worse</h2>
<ul>
<li>Paying middlemen who claim they can 'close' the FIR.</li>
<li>Deleting messages or social media posts.</li>
<li>Posting about the case or the complainant online.</li>
<li>Filing a counter-complaint you cannot support.</li>
</ul>
""",
"sources": [S_INDIACODE, S_NALSA, S_ECOURTS],
"related": ["your-rights-if-arrested", "fir-copy-and-status", "after-the-fir"],
},
# ---------------------------------------------------------------- 12
{
"slug": "complaints-by-women",
"title": "FIRs for women: protections, helplines and how to report safely",
"short": "Guide for women",
"desc": "How women can report crimes in India: woman officer recording, Zero FIR, statements at home, identity protection, 181 and NCW helplines, domestic violence and workplace harassment routes.",
"cat": "Safety", "need": "women", "mins": 8,
"takeaways": [
 "For sexual offences and related crimes, a woman officer records the information.",
 "You can report at any police station through a Zero FIR.",
 "Disclosing a rape survivor's identity is a crime (Section 72 BNS).",
 "Call 112 in danger, 181 for the women helpline, or NCW's WhatsApp helpline 7827170170.",
],
"body": """
<p class="lede">The law gives specific protections to women reporting crimes. Knowing them makes the process safer and harder to refuse.</p>

<div class="callout callout--urgent"><p><strong>In danger now: call 112.</strong> Women helpline: <a href="tel:181">181</a>. Child in danger: <a href="tel:1098">1098</a>.</p></div>

<h2 id="recording">How your information is recorded</h2>
<ul>
<li>For offences under Sections 64 to 71, 74 to 79 and 124 BNS (rape, sexual assault, sexual harassment, voyeurism, stalking, insult to modesty, acid attack and related offences), the information is recorded by a woman police officer or any woman officer.</li>
<li>If the woman is temporarily or permanently mentally or physically disabled, it is recorded at her residence or a place of her choice, with an interpreter or special educator if needed, and videographed.</li>
<li>You can report at any station (Zero FIR) and online as a first step in many states.</li>
<li>A police officer who fails to record such information commits an offence under <span class="sec">Section 199 BNS</span>.</li>
</ul>

<h2 id="medical">Medical examination and statements</h2>
<ul>
<li>A survivor of rape is examined by a registered medical practitioner with her consent, and the report is sent to the investigating officer within seven days (Section 184 BNSS).</li>
<li>Hospitals must give free first aid or medical treatment to survivors of acid attack and rape.</li>
<li>Your statement can be recorded by a magistrate (Section 183 BNSS), preferably by a woman magistrate in such cases.</li>
</ul>

<h2 id="privacy">Your identity is protected</h2>
<p>Printing or publishing the name or any matter that could identify a survivor of certain sexual offences is punishable under <span class="sec">Section 72 BNS</span>. You can ask police and courts to keep your identity confidential.</p>

<h2 id="dv">Violence at home</h2>
<ul>
<li><strong>Criminal route:</strong> cruelty by husband or relatives (Section 85 BNS, earlier 498A IPC) is cognizable; dowry demands fall under the Dowry Prohibition Act.</li>
<li><strong>Civil protection:</strong> the Protection of Women from Domestic Violence Act, 2005 lets you seek protection, residence, monetary relief and custody orders from a magistrate through a Protection Officer or directly. You can use both routes.</li>
</ul>

<h2 id="work">Harassment at work</h2>
<p>Under the POSH Act, 2013, complain to your employer's Internal Committee, or to the district Local Committee if the employer has fewer than 10 employees or the complaint is against the employer. Serious acts are also crimes; you can file an FIR as well.</p>

<h2 id="online">Online harassment</h2>
<p>Report on cybercrime.gov.in under 'women and children related crime' (you can report anonymously for some categories), report the content to the platform and save screenshots with URLs and dates.</p>

<h2 id="help">Where to get support</h2>
<ul>
<li>One Stop Centres in every district give shelter, medical, legal and counselling help.</li>
<li>National Commission for Women: <a href="https://ncw.nic.in/" rel="noopener" target="_blank">ncw.nic.in</a>, WhatsApp 7827170170.</li>
<li>Free legal aid: NALSA 15100.</li>
</ul>
""",
"sources": [S_INDIACODE, S_NCW, S_NCRP, S_NALSA],
"related": ["zero-fir", "police-refuse-to-register-fir", "evidence-checklist"],
},
# ---------------------------------------------------------------- 13
{
"slug": "after-the-fir",
"title": "After the FIR: investigation, chargesheet and trial explained",
"short": "What happens after an FIR",
"desc": "What police do after registering an FIR in India, your 90-day progress right, chargesheet or closure report, protest petitions and what happens at trial.",
"cat": "After filing", "need": "status", "mins": 8,
"takeaways": [
 "Investigation includes scene visit, statements, evidence and forensics; forensics is mandatory for offences punishable 7 years or more.",
 "You must be informed of progress within 90 days.",
 "Investigation ends with a chargesheet or a closure report filed in court.",
 "You can oppose a closure report with a protest petition.",
],
"body": """
<p class="lede">Registration is step one. Here is the path your case takes, and where you have a say.</p>

<h2 id="stages">The stages</h2>
<ol class="steps">
<li><strong>Investigation begins.</strong> The officer in charge sends a report to the magistrate and the IO proceeds to the spot (Section 176 BNSS). For offences punishable with seven years or more, a forensic expert must visit the scene to collect evidence, and the process is videographed (Section 176(3)).</li>
<li><strong>Statements.</strong> The IO examines you and witnesses (Section 180 BNSS). You can ask for your statement to be read back. Statements to a magistrate are recorded under Section 183.</li>
<li><strong>Search, seizure and evidence.</strong> Searches and seizures are recorded on video where required (Section 105). Keep receipts for anything you hand over.</li>
<li><strong>Arrest, if needed.</strong> Not every case involves arrest. See <a href="{R}guides/your-rights-if-arrested/">rights at arrest</a>.</li>
<li><strong>Your progress update.</strong> Within 90 days, police must inform you of progress (Section 193(3)(ii)).</li>
<li><strong>Police report.</strong> The IO files a chargesheet if evidence supports the charge, or a closure report if not (Section 193). Further investigation after a chargesheet is allowed, and normally completed within 90 days unless the court extends it (Section 193(9)).</li>
<li><strong>Cognizance and trial.</strong> The court takes cognizance, issues summons, frames charges, records evidence and gives judgment. You will likely be a witness.</li>
</ol>

<h2 id="closure">If a closure report is filed</h2>
<p>The court must hear you before accepting it. File a protest petition with reasons and any evidence the police ignored. The magistrate can reject the closure report, order further investigation or take cognizance directly.</p>

<h2 id="witness">As a witness</h2>
<ul>
<li>Attend court when summoned. Ask the prosecutor what to expect.</li>
<li>Read your FIR and earlier statements before deposing; consistency matters.</li>
<li>If threatened, ask for protection under your state's witness protection scheme (Section 398 BNSS) and report the threat.</li>
</ul>

<h2 id="comp">Compensation</h2>
<p>Victims can apply for compensation under the state victim compensation scheme (Section 396 BNSS) through the District Legal Services Authority, including where the accused is not traced or identified.</p>
""",
"sources": [S_INDIACODE, S_ECOURTS, S_NALSA],
"related": ["fir-copy-and-status", "complaint-to-magistrate", "fir-filed-against-you"],
},
# ---------------------------------------------------------------- 14
{
"slug": "ipc-to-bns-sections",
"title": "IPC to BNS: new section numbers for common offences",
"short": "IPC to BNS sections",
"desc": "Old IPC sections and their new BNS equivalents for common offences like theft, cheating, hurt, cruelty and murder, with cognizable and bailable status.",
"cat": "Basics", "need": "draft", "mins": 6,
"takeaways": [
 "The BNS replaced the IPC for offences committed on or after 1 July 2024.",
 "Familiar numbers changed: 420 is now 318(4), 498A is 85, 302 is 103(1), 379 is 303(2).",
 "You do not need to cite sections in an FIR; police apply them.",
 "Check sections on your FIR copy and ask what they mean.",
],
"body": """
<p class="lede">Most people still say '420' for cheating and '498A' for cruelty. On FIRs registered after 1 July 2024, you will see new numbers. This page maps the common ones.</p>

<h2 id="rule">Which law applies</h2>
<ul>
<li>Offence committed <strong>before 1 July 2024</strong>: old IPC sections, even if the FIR is filed later.</li>
<li>Offence committed <strong>on or after 1 July 2024</strong>: BNS sections, with BNSS procedure.</li>
<li>Investigations and trials pending on 1 July 2024 generally continue under the old procedure.</li>
</ul>

<h2 id="table">Common offences</h2>
<p>The full searchable table, with cognizable and bailable status, is in the <a href="{R}tools/section-finder/">section finder</a>. The most searched:</p>
<table class="t">
<thead><tr><th scope="col">Offence</th><th scope="col">IPC</th><th scope="col">BNS</th></tr></thead>
<tbody>
<tr><td>Murder</td><td>302</td><td>103(1)</td></tr>
<tr><td>Attempt to murder</td><td>307</td><td>109</td></tr>
<tr><td>Theft</td><td>379</td><td>303(2)</td></tr>
<tr><td>Cheating and dishonestly inducing delivery of property</td><td>420</td><td>318(4)</td></tr>
<tr><td>Criminal breach of trust</td><td>406</td><td>316(2)</td></tr>
<tr><td>Cruelty by husband or relatives</td><td>498A</td><td>85</td></tr>
<tr><td>Dowry death</td><td>304B</td><td>80</td></tr>
<tr><td>Rape</td><td>376</td><td>64</td></tr>
<tr><td>Outraging a woman's modesty</td><td>354</td><td>74</td></tr>
<tr><td>Criminal intimidation</td><td>506</td><td>351(2)</td></tr>
<tr><td>Voluntarily causing hurt</td><td>323</td><td>115(2)</td></tr>
<tr><td>Rash driving</td><td>279</td><td>281</td></tr>
<tr><td>Death by negligence</td><td>304A</td><td>106(1)</td></tr>
</tbody></table>

<h2 id="new">New offences in BNS</h2>
<ul>
<li><strong>Snatching</strong> (Section 304) is now a separate offence.</li>
<li><strong>Organised crime</strong> (Section 111) and <strong>petty organised crime</strong> (Section 112).</li>
<li><strong>Mob lynching</strong>, murder by a group of five or more on grounds such as race, caste or community (Section 103(2)).</li>
<li><strong>Community service</strong> as a punishment for some petty offences.</li>
</ul>
<p class="note">Classification can vary by sub-section and facts. Always check the current text on <a href="https://www.indiacode.gov.in/" rel="noopener" target="_blank">India Code</a> and ask a lawyer for your case.</p>
""",
"sources": [S_INDIACODE, S_MHA],
"related": ["what-is-an-fir", "ncr-non-cognizable-offence", "how-to-file-an-fir"],
},
# ---------------------------------------------------------------- 15
{
"slug": "complaint-to-magistrate",
"title": "Complaint to a magistrate: Section 175(3) and Section 223 BNSS",
"short": "Complaining to a magistrate",
"desc": "When police will not act, you can approach a magistrate: an application under Section 175(3) BNSS for police investigation, or a private complaint under Section 223.",
"cat": "Problems", "need": "refused", "mins": 7,
"takeaways": [
 "Section 175(3): ask the magistrate to direct police to investigate; needs an affidavit and proof you approached the SP.",
 "Section 223: a private complaint where the court examines you and witnesses on oath.",
 "BNSS gives the accused a hearing before the magistrate takes cognizance of a complaint.",
 "Free legal aid can draft and file these for eligible people.",
],
"body": """
<p class="lede">The magistrate is your route when police refuse, delay or the offence is non-cognizable. There are two doors, and they work differently.</p>

<h2 id="two">Two routes compared</h2>
<table class="t">
<thead><tr><th scope="col"></th><th scope="col">Application under 175(3)</th><th scope="col">Private complaint under 223</th></tr></thead>
<tbody>
<tr><td>What you ask</td><td>An order directing police to register and investigate</td><td>The court itself to take cognizance and proceed</td></tr>
<tr><td>Prerequisites</td><td>Affidavit; you approached the SP under 173(4)</td><td>Written complaint; you and witnesses examined on oath</td></tr>
<tr><td>Who investigates</td><td>Police</td><td>The court may inquire itself or direct an investigation (Section 225)</td></tr>
<tr><td>Best when</td><td>Evidence must be gathered by police: search, seizure, arrest, forensics</td><td>You already hold the evidence, or the case is non-cognizable</td></tr>
</tbody></table>

<h2 id="175">The Section 175(3) application</h2>
<p>The magistrate may order investigation after considering an application supported by an affidavit, making any inquiry needed and considering the police officer's submission. This codifies the Supreme Court's 2015 ruling in <em>Priyanka Srivastava</em> that such applications need an affidavit. Attach the FIR refusal evidence and your Section 173(4) letter to the SP with postal proof.</p>

<h2 id="223">The Section 223 complaint</h2>
<ol class="steps">
<li>File a written complaint describing the offence, with documents.</li>
<li>The magistrate examines you and any witnesses present on oath.</li>
<li>Under BNSS, before taking cognizance, the magistrate gives the accused an opportunity to be heard.</li>
<li>The court may postpone issue of process and inquire, or direct investigation (Section 225).</li>
<li>If there are sufficient grounds, summons or warrant issue (Section 227).</li>
</ol>

<h2 id="limit">Time limits</h2>
<p>For smaller offences courts cannot take cognizance after the limitation period in Section 514 BNSS: six months for fine-only offences, one year for those punishable up to one year, and three years for those up to three years. The <a href="{R}tools/deadline-calculator/">deadline calculator</a> works this out.</p>
""",
"sources": [S_INDIACODE, S_NALSA, S_ECOURTS],
"related": ["police-refuse-to-register-fir", "ncr-non-cognizable-offence", "after-the-fir"],
},
# ---------------------------------------------------------------- 16
{
"slug": "road-accident-fir",
"title": "Road accident: FIR, insurance claim and compensation",
"short": "Road accident FIR",
"desc": "What to do after a road accident in India: call 112 or 108, Good Samaritan protection, the FIR, sections that apply, insurance and MACT claims and hit-and-run compensation.",
"cat": "Everyday", "need": "accident", "mins": 7,
"takeaways": [
 "Get the injured to hospital first; Good Samaritans are protected by law.",
 "Accidents with injury or death need an FIR; insurers and tribunals ask for it.",
 "Common sections: rash driving (281 BNS) and death by negligence (106(1) BNS).",
 "Claims go to the Motor Accident Claims Tribunal; hit-and-run victims can claim from a government fund.",
],
"body": """
<p class="lede">After a crash, priorities are simple: life first, then paperwork. The paperwork still matters a lot.</p>

<div class="callout callout--urgent"><p><strong>Call 112 or 108.</strong> Do not move a seriously injured person unless there is immediate danger such as fire.</p></div>

<h2 id="samaritan">Good Samaritans are protected</h2>
<p>Section 134A of the Motor Vehicles Act protects anyone who helps an accident victim in good faith from civil or criminal liability. Hospitals cannot demand payment or your details before treating the injured.</p>

<h2 id="fir">The FIR</h2>
<ol class="steps">
<li>Inform police on 112 or at the nearest station; the station often comes to the spot.</li>
<li>Note vehicle numbers, driver names, insurance details, witnesses and photos of the scene and vehicles.</li>
<li>Get the FIR copy and later the police report on the accident.</li>
</ol>
<p>Sections commonly applied: rash or negligent driving (<span class="sec">281 BNS</span>), causing hurt or grievous hurt by endangering life (125 BNS), and death by negligence (<span class="sec">106(1) BNS</span>). Section 106(2), on hit-and-run, was not brought into force with the rest of the BNS after transporters' protests in early 2024; check its current status.</p>

<h2 id="claims">Insurance and compensation</h2>
<ul>
<li><strong>Own damage:</strong> inform your insurer immediately and share the FIR or police report.</li>
<li><strong>Third-party injury or death:</strong> file a claim before the Motor Accident Claims Tribunal (MACT) under Section 166 of the Motor Vehicles Act. The police accident report is forwarded to the tribunal and treated as a claim application in many cases.</li>
<li><strong>Hit-and-run:</strong> where the vehicle is not identified, victims can claim fixed compensation from the government's hit-and-run scheme through the District Magistrate's office.</li>
<li><strong>Cashless treatment:</strong> a central scheme for road accident victims covers treatment costs up to a set limit at designated hospitals for the first days. Ask the hospital.</li>
</ul>
""",
"sources": [S_INDIACODE, S_MHA],
"related": ["how-to-file-an-fir", "evidence-checklist", "after-the-fir"],
},
# ---------------------------------------------------------------- 17
{
"slug": "evidence-checklist",
"title": "Evidence checklist: what to collect before and after an FIR",
"short": "Evidence checklist",
"desc": "What evidence to collect for theft, cyber fraud, assault and harassment cases in India, how to preserve CCTV and digital evidence, and the Section 63 BSA certificate.",
"cat": "Filing", "need": "draft", "mins": 6,
"takeaways": [
 "CCTV footage is often overwritten within days. Ask owners to save it the same day.",
 "Keep originals untouched; share copies.",
 "Screenshots should show the URL, date and time; export chats where possible.",
 "Electronic records in court usually need a certificate under Section 63 BSA.",
],
"body": """
<p class="lede">Police investigate, but nobody knows your incident like you. What you save in the first days often decides the case.</p>

<h2 id="all">For every case</h2>
<ul class="check">
<li>A written account made as soon as possible, dated and signed</li>
<li>Names and numbers of witnesses</li>
<li>Photos of the scene, damage or injuries, with the date</li>
<li>A list of every document you hand to police, with copies</li>
</ul>

<h2 id="theft">Theft and burglary</h2>
<ul class="check">
<li>Invoices, warranty cards, IMEI, chassis, engine and serial numbers</li>
<li>Photos of the break-in point before anything is cleaned</li>
<li>A written request to nearby shops, ATMs and societies to preserve CCTV, with the time window</li>
<li>Your own CCTV export to a pen drive</li>
</ul>

<h2 id="cyber">Cyber fraud and online harassment</h2>
<ul class="check">
<li>Bank SMS, statement and UTR or reference numbers for each transaction</li>
<li>Screenshots of chats, profiles, ads and websites, showing the URL and time</li>
<li>Phone numbers, UPI IDs, email addresses and email headers</li>
<li>Exported chat files and call logs</li>
<li>1930 and NCRP acknowledgement numbers</li>
</ul>

<h2 id="hurt">Assault and injury</h2>
<ul class="check">
<li>Medico-legal certificate (MLC) from the hospital</li>
<li>Photos of injuries over several days</li>
<li>Torn clothes or objects, kept in a paper bag, untouched</li>
</ul>

<h2 id="harass">Harassment and threats over time</h2>
<ul class="check">
<li>A dated diary of each incident: what, where, who, witnesses</li>
<li>Saved voice notes and call recordings, with the date of each</li>
<li>Earlier complaints and their acknowledgements</li>
</ul>
<p>The <a href="{R}tools/incident-timeline/">incident timeline</a> tool builds this diary in your browser and exports it for the FIR.</p>

<h2 id="digital">Handling digital evidence</h2>
<ul>
<li>Do not edit, crop or forward-and-delete originals. Keep the device if possible.</li>
<li>Back up to a second place: a pen drive or a cloud folder only you control.</li>
<li>In court, electronic records are usually supported by a certificate under Section 63 of the Bharatiya Sakshya Adhiniyam, 2023 (earlier Section 65B of the Evidence Act). Your lawyer prepares it, but keeping devices and originals makes it possible.</li>
</ul>
""",
"sources": [S_INDIACODE, S_NCRP],
"related": ["how-to-file-an-fir", "cyber-fraud-what-to-do", "after-the-fir"],
},
# ---------------------------------------------------------------- 18
{
"slug": "your-rights-if-arrested",
"title": "Your rights if arrested in India: BNSS and D.K. Basu",
"short": "Rights if arrested",
"desc": "Rights of an arrested person in India under BNSS and the Constitution: grounds of arrest, informing a relative, meeting a lawyer, medical exam, 24-hour production and protections for women.",
"cat": "Safety", "need": "against", "mins": 6,
"takeaways": [
 "You must be told the grounds of arrest and, in bailable offences, that you can get bail.",
 "Police must inform a relative or friend you nominate.",
 "You can meet a lawyer during interrogation, though not throughout it.",
 "You must be produced before a magistrate within 24 hours, excluding travel time.",
],
"body": """
<p class="lede">These rights come from Article 22 of the Constitution, the Supreme Court's D.K. Basu guidelines (1997) and the BNSS. Know them for yourself and for anyone you love.</p>

<h2 id="list">Your rights</h2>
<table class="t">
<thead><tr><th scope="col">Right</th><th scope="col">BNSS</th></tr></thead>
<tbody>
<tr><td>Arresting officer must bear clear identification; an arrest memo is prepared, attested by a witness and countersigned by you</td><td>36</td></tr>
<tr><td>To be told the full grounds of arrest, and in bailable offences that you may be released on bail</td><td>47</td></tr>
<tr><td>Police must inform a relative, friend or person you nominate, and record it</td><td>48</td></tr>
<tr><td>To meet an advocate of your choice during interrogation, though not throughout</td><td>38</td></tr>
<tr><td>Medical examination after arrest</td><td>53</td></tr>
<tr><td>To be produced before a magistrate within 24 hours, excluding journey time</td><td>58</td></tr>
<tr><td>Names of arrested persons displayed at a designated police officer's office in each district</td><td>37</td></tr>
<tr><td>Free legal aid if you cannot afford a lawyer</td><td>Legal Services Authorities Act</td></tr>
</tbody></table>

<h2 id="women">Arrest of women</h2>
<ul>
<li>A woman is not arrested after sunset or before sunrise except in exceptional circumstances, with prior permission of a magistrate, and by a woman officer (Section 43(5) BNSS).</li>
<li>Only a woman can search a woman, with decency.</li>
</ul>

<h2 id="notice">When arrest is not needed</h2>
<p>For offences punishable up to seven years, police often issue a notice of appearance under Section 35(3) instead of arresting. If you comply, you generally should not be arrested unless police record reasons.</p>

<h2 id="silence">Statements</h2>
<p>A confession to police is not admissible as evidence against you. You may decline to answer questions that would incriminate you (Article 20(3)). Be respectful and ask for your lawyer.</p>
""",
"sources": [S_INDIACODE, S_NALSA, S_NHRC],
"related": ["fir-filed-against-you", "digital-arrest-scam", "after-the-fir"],
},
]
