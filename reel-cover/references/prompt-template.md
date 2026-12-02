# Prompt template

Write the prompt in English, as plain paragraphs with these labelled blocks, in this order. Fill them from the style file, the photo and the request.

Realism comes from directing the camera like a film. A prompt that only says "cinematic photo" leaves the model to guess, and the guess looks like stock. Every block below is there for a reason; never skip one for a photographic style.

```
A frame grab from a high-end [indie film | A24-style film | fashion campaign | documentary] shot on an [ARRI Alexa 35 | ARRI Alexa Mini LF | Sony Venice 2] with [Cooke S4 | Panavision Ultra Speed | Zeiss Supreme] prime lenses, graded to a [Kodak Vision3 250D | Vision3 500T (night) | Portra 400] film look, used as a premium Instagram reel cover. Vertical 9:16. NOT a stock photo, NOT a catalogue image, NOT HDR: a real cinema still with designed title typography.

SUBJECT: the [man | woman | person] from Image 1, exactly the same face, [hair], [beard], [jewellery], same body, wearing exactly the same outfit as Image 1: [outfit written out]. Do not change the clothes. [What they are doing in the topic's moment, with one concrete action and one prop ("exactly one")], [inner state as an action: looking past the lens at..., absorbed in...], lips closed.

SHOT SIZE AND ANGLE: [shot size: close-up / medium / full], camera at [height] from [position], [where the person sits in the frame], [what is in the foreground, soft]; the [upper | lower] 35–40% of the frame is [calm background], left clear for the title.

LENS AND FOCUS: [35 | 40 | 50 | 85]mm spherical prime at T[1.4–2.8], focus on [the eyes]. [What falls into which kind of bokeh]. Only [the person] is sharp; visible fine 35mm film grain over the whole frame, slight halation on bright edges, gentle vignette, slight edge softness, no wide-angle distortion; it looks like a real film frame, not a digital render.

LIGHTING: [the key: source, side, angle, hard or soft, colour temperature], [fill or bounce], [rim or practicals in the frame]. Mixed colour temperature where it is natural. No flat frontal light, no flash look [unless the style is a flash snapshot].

COLOUR GRADE: [midtones], [highlight roll-off], [shadows], fine [35mm | 500T] grain, a touch of halation on bright edges. The outfit keeps its real colours. Real unretouched skin with pores, fine peach fuzz, individual lashes and beard hairs; not airbrushed, no beauty filter, no plastic skin.

SETTING: [a real, specific place with 4–6 concrete materials and objects], no signs, no menu boards, no lettering anywhere.

LAYOUT, from top to bottom: first an empty band of plain [sky / wall / dark space] with nothing in it, as tall as a quarter of the frame; then the title block; then, directly under the title, the person's head; then [body and props]; at the very bottom [floor / ground / table]. (This line keeps the title inside the profile-grid crop. Numeric positions like "12% from the top" are ignored by the models; the order of things is not.)

TITLE TYPOGRAPHY (the only text): [where, relative to the subject: "floating just above her head, never in the top quarter of the frame"; 6% from each side]. [KICKER in a contrasting style: script / small spaced caps / handwritten]. [TITLE: named face style and proportion, e.g. "huge refined high-contrast serif in mixed case with ligatures" / "chunky rounded bubble letters in glossy liquid chrome" / "ultra-wide extended sans like Monument Extended"]. [ONE OR TWO EFFECTS that tie the type to the scene: the scene's light falls across the letters (part glowing, part in shade); halation bloom; letters partly behind the head in depth; chrome reflecting the scene's colours; soft glow; motion streak; embossed or engraved; a tiny sparkle or hand-drawn accent]. Letters crisp, correctly spelled, never condensed.

AVOID: stock-photo look, YouTube-thumbnail look, smiling at the camera, oversaturated colours, extra text, logos, watermark, duplicated objects, clothes other than the outfit, [style avoid].
```

For non-photographic styles (collage, clay, pixel, comic, Bauhaus...), replace the first line with the medium ("a mixed-media paper collage designed by a top editorial art director"). Keep SUBJECT, SHOT SIZE, LIGHTING (written as the medium's light) and TITLE TYPOGRAPHY. Drop LENS AND FOCUS and COLOUR GRADE where they make no sense for the medium.

## Typography: never plain
A flat headline in one font is what makes a cover look like a template. Every title gets:
- **Two voices:** a small kicker and a big title in contrasting styles (script + serif, spaced caps + bubble chrome, handwritten + extended sans).
- **One or two effects** that tie the type to the scene's light, depth or material: see the list above and `references/art-direction.md`.
- **A named face and proportion,** never only "bold sans".

## Lessons from testing
- Placement: "at least 12–15% from the top" put the title's first line at 5–11% in 9 of 9 Seedream 5.5 covers, so the profile grid cut it. The LAYOUT line (top band empty → title → head → body → ground) plus "never in the top quarter" kept it inside the grid in 2 of 2. Generating 3:4 and outpainting to 9:16 also works but the outpaint re-renders the whole picture (new background, new light), so it is only a fallback.
- Writing the outfit out word for word plus "Do not change the clothes" kept the outfit identical in 20 of 20 covers.
- GPT Image 2 / 2.6 follow typography instructions closely but drift faces; Nano Banana Pro drifts to condensed capitals unless the face and proportion are named.
- Seedream 5.0 Pro keeps the face best and is the default; on it, choose the title family from `references/art-direction.md` §2 (no all-caps wide sans) and add "AVOID: all-caps block poster headlines".
- Name the reference as `@Image1` in the prompt on tools that bind references by mention; with a character sheet, add "take the face from the large close-up portrait on the sheet".
- The model invents text everywhere it can (signs, menus, labels): name what those surfaces show instead and add "no lettering anywhere".
- Name what screens show ("original invented game art"), or the model copies famous games.
