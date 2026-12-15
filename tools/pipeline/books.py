"""Per-book settings for the pipeline scripts. Pick a book with env BOOK=<slug> (default: watchmakers-wager)."""
import os
R = '/home/user/romance-studio'
BOOKS = {
 'watchmakers-wager': dict(title="The Watchmaker's Wager", canon_key='watchmakers_wager', canon_marker="# Book: The Watchmaker",
    odd='Camille', even='Henri', cards=('camille', 'henri'), heat='2.5',
    extra=("- Narrator tells are EXHAUSTED for both (Camille setting something down before a true line; Henri squaring something already square). Never use either.\n"
           "- Part 3 trim list (each already used 3+ times): Henri 'priced/pricing'; 'good at waiting' / 'doesn't fill the gap'; Mireille pushing food; hanging up without goodbye; hands behind back like a museum; 'load-bearing'; counting seconds out loud. Props past cap (do not describe again): shop bell, knuckle nick, bronze stand-in; 'five years' credential cap reached.\n"
           "- Domains: Henri never uses sound/tuning/tolerance words; Camille never uses money/ledger/structure/leverage words.\n"),
    skim_story="Camille is a young watchmaker in Geneva; Henri is the CEO who hires her; Edouard is her grandfather.",
    gloss_for="a non-watchmaker reader", tellnote="both narrator tells are exhausted"),
 'first-mover': dict(title="First Mover", canon_key='first_mover', universe='nyc_prescott', canon_marker="# Book: First Mover",
    odd='Claire', even='Reed', cards=('claire', 'reed'), heat='2.5',
    extra=("- Narrator tells are rationed (max 3 uses in the whole book, per the voice card); use one only if the scene earns it, and log it.\n"
           "- Domains: Claire (diner, kitchen; never radiators) never uses running, jazz, river or leverage/exit words; Reed (running, jazz, river, weather) never uses diner/kitchen/ink words and never prices people.\n"
           "- READER: she reads on her phone without full focus. Keep AI, venture-capital and board words plain: show what a thing does, never stack two terms in a sentence, gloss via the glossary not inline. Every big choice a lead makes must be visibly set up in the scene. Start each chapter by orienting the reader (weekday, place, time) within the first lines.\n"),
    skim_story="Claire runs a small film-tech startup; Reed is her boyfriend and an investor; his brother Warren and her ex Derek are the villains; Jenna and Omar are her team.",
    gloss_for="a reader new to AI, startups and venture capital", tellnote="narrator tells are rationed (max 3 per book)"),
 'in-good-standing': dict(title="In Good Standing", canon_key='in_good_standing', universe='london_marlowe', canon_marker="# Book: In Good Standing",
    odd='Alice', even='Benedict', cards=('alice', 'benedict'), heat='2.5',
    extra=("- Narrator tells are rationed (max 3 uses in the whole book, per the voice card); use one only if the scene earns it, and log it.\n"
           "- Domains: Alice (cloth and sewing, South London buses, rain, tea; never gardens, maps, biography, whisky) ; Benedict (gardens and growing, old maps and campaigns, peat and cask; never sewing, buses, running, rivers, jazz, weather). Neither uses radiators or boilers.\n"
           "- Benedict speaks without contractions. Villain execution: Rupert is loud, entitled and legal-process minded, never a physical or secretly-brilliant schemer; Thornton is the real strategist. Do not copy Warren's (First Mover) board-coup beats.\n"
           "- READER: she reads on her phone without full focus. Legal, trust and probate detail shows as a result someone can see or hear; plain phrase first, the term at most once; a non-lawyer in the scene stands in for her; no mechanism explanations. Start each chapter by orienting the reader (weekday, place, part of day) within the first lines.\n"),
    skim_story="Alice Fletcher is a legal secretary at a London law firm; Benedict Marlowe is her new boss; Hartwell's is a department store on Piccadilly whose heirs (Rupert, Lydia, Charlotte) are fighting over it.",
    gloss_for="a reader new to English trusts, probate and courts", tellnote="narrator tells are rationed (max 3 per book)"),
}
BOOK = os.environ.get('BOOK')
if not BOOK or BOOK not in BOOKS:
    raise SystemExit('Set BOOK=<slug> (one of: %s). There is no default: a silent default once tested the wrong book.' % ', '.join(BOOKS))
CFG = BOOKS[BOOK]
B = R + '/books/' + BOOK
