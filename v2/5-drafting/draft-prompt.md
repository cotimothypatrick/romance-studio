Write {label} of the novel. Narrator: {pov}. About {words} words.

Write only what this chapter's outline asks for, in its order, at its ladder rung. The next chapter's outline is there so you end in the right place; do not write any of it. The previous chapter is canon: pick up where its people, places and moods left off. The world state below is canon too: when a place, object or person reappears, stay consistent with what is recorded there, but do not describe it again. Mention at most one detail, in new words.

Return exactly two blocks and nothing else:

<chapter>
(the chapter text, starting with a heading line "# {heading}", scenes separated by a line containing only ---)
</chapter>
<facts>
One line per concrete detail this chapter introduced or changed, in this exact form (KIND | name | detail). Write "none" if there are none.
LOCATION | <place> | <physical detail: layout, floor, furniture, what a window faces, a sound>
OBJECT | <object> | <what it is, where it is now, who has it>
CHARACTER | <person> | <current state: where they live or are staying, injuries, what they now feel or want, a look detail>
KNOWS | <person> | <a fact they have now learned, and how>
THREAD | <short name> | open: <what is unresolved>   (or)   closed
</facts>

=== PHRASES ALREADY USED IN 3 OR MORE CHAPTERS (do not use them again; a name or a plot term the scene truly needs is fine) ===
{overused}

=== WORLD STATE (recorded from earlier chapters) ===
{facts}

=== PREVIOUS CHAPTER (full text) ===
{previous}

=== NEXT CHAPTER'S OUTLINE ===
{next_outline}

=== THIS CHAPTER'S OUTLINE ===
{this_outline}
