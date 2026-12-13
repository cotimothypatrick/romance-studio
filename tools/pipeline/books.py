"""Per-book settings for the pipeline scripts. Pick a book with env BOOK=<slug> (default: watchmakers-wager)."""
import os
R = '/home/user/romance-studio'
BOOKS = {
 'watchmakers-wager': dict(title="The Watchmaker's Wager", canon_key='watchmakers_wager', canon_marker="# Book: The Watchmaker",
    odd='Camille', even='Henri', cards=('camille', 'henri'), heat='2.5',
    extra=("- Narrator tells are EXHAUSTED for both (Camille setting something down before a true line; Henri squaring something already square). Never use either.\n"
           "- Part 3 trim list (each already used 3+ times): Henri 'priced/pricing'; 'good at waiting' / 'doesn't fill the gap'; Mireille pushing food; hanging up without goodbye; hands behind back like a museum; 'load-bearing'; counting seconds out loud. Props past cap (do not describe again): shop bell, knuckle nick, bronze stand-in; 'five years' credential cap reached.\n"
           "- Domains: Henri never uses sound/tuning/tolerance words; Camille never uses money/ledger/structure/leverage words.\n"),
    gloss_for="a non-watchmaker reader", tellnote="both narrator tells are exhausted"),
 'first-mover': dict(title="First Mover", canon_key='first_mover', canon_marker="# Book: First Mover",
    odd='Claire', even='Reed', cards=('claire', 'reed'), heat='2.5',
    extra=("- Narrator tells are rationed (max 3 uses in the whole book, per the voice card); use one only if the scene earns it, and log it.\n"
           "- Domains: Claire (diner, kitchen; never radiators) never uses running, jazz, river or leverage/exit words; Reed (running, jazz, river, weather) never uses diner/kitchen/ink words and never prices people.\n"
           "- READER: she reads on her phone without full focus. Keep AI, venture-capital and board words plain: show what a thing does, never stack two terms in a sentence, gloss via the glossary not inline. Every big choice a lead makes must be visibly set up in the scene. Start each chapter by orienting the reader (weekday, place, time) within the first lines.\n"),
    gloss_for="a reader new to AI, startups and venture capital", tellnote="narrator tells are rationed (max 3 per book)"),
}
BOOK = os.environ.get('BOOK', 'watchmakers-wager')
CFG = BOOKS[BOOK]
B = R + '/books/' + BOOK
