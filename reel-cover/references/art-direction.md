# Art direction: what makes a cover look premium

Style files say *what* a cover is. This page says how to make it look like a campaign by a premium AI brand, not like a YouTube thumbnail, a stock photo or a Canva template. Apply all of it to every style. If a style file contradicts it, the style file wins only on purpose: for example, `comic-pop` is meant to be loud, `genz-flash` is meant to be snapshot-raw.

## Why this page exists
The first version of this skill followed every style file correctly: the right text, the same face, the same outfit, the style's signature visible. The covers still looked cheap. Three things gave it away:
- **Type:** the same tall, condensed poster capitals on nearly every cover.
- **Light:** the person centred, grinning at the camera, lit bright and even.
- **Props and colour:** too many topic props and oversaturated colours.

Premium reference covers do the opposite on each point:
- **Type:** a short title with a clear hierarchy.
- **Light:** one strong photographic idea, lit with one motivated light.
- **Colour:** a muted grade with one accent colour.

## 1. Headline → title + kicker
A cover title is not the video's sentence.
- **Title:** 1–3 words, the hook, taken from the user's own words. Large.
- **Kicker** (optional): the rest of the sentence or a short context line, 2–6 words. About a quarter of the title's size, light or medium weight, often in spaced-out capitals, set above or below the title.
- **Example:** "I opened a coffee shop" → kicker "I OPENED A", title "COFFEE SHOP". Or kicker "day one of", title "my café".
- If the user insists on the full sentence, set it in two sizes anyway: the hook words big, the rest small.
- Never more than 7 words on the cover in total.

## 2. Typography
- **Never plain:** two contrasting voices (script or spaced caps + a big title) and one or two effects that tie the letters to the scene: the scene's light falling across them, halation bloom, letters behind the head, chrome reflecting the scene, glow, sparkle accent.
- **Never use tall condensed poster capitals.** That is the Impact / Bebas / Anton look: narrow, tall letters, the default "thumbnail font". When a style file says "heavy sans", it means a **wide extended grotesk**, with every letter wider than it is tall.
- The model drifts to condensed type whenever it can, and "wide" alone does not stop it (tested). What works is naming a reference face and the proportion: "an ultra-wide extended display sans like Monument Extended or Druk Wide: squat letters about 1.5 times wider than they are tall, round O like a wide oval, the first word spanning most of the frame width; NOT a condensed or narrow font". Also put "condensed letters, Impact-like or Bebas-like type" in AVOID.
- **Per model (tested):** the wide-grotesk recipe above works on GPT Image 2/2.6. **Seedream 5.0 Pro inverts it:** every "extra-wide grotesk in capitals", "Monument Extended / Druk Wide" or "Poppins Black" request came out as tall condensed capitals, even with the proportion spelled out (6 of 9 covers in one set, the user rejected them). Repeating the instruction louder does not help; change the family. On Seedream use: a high-contrast Didone serif (mixed case), a large italic serif (e.g. "Morning *Flow*"), a flowing brush script, lowercase rounded geometric sans (Futura-like, medium weight), a chunky soft round serif (Cooper Black-like), or the style's own material (chrome bubble, neon tubes, pixel, clay, embers). Avoid all-caps sans titles entirely, and put "all-caps block poster headlines" in AVOID.
- **Spelling on Seedream:** quote every word, write a word with a hyphen or a rare spelling letter by letter ("sold out (s-o-l-d o-u-t)"), and say "written once, do not repeat any word" for multi-line titles; it doubled a word once. Never put template labels like "kicker" or "title" inside the quoted text; it printed them.
- Give the kicker's size as a fraction: "tiny, one fifth of the title height, thin, widely letter-spaced". The word "small" alone comes out almost as big as the title.
- Choose one family per cover:
  - a wide extended grotesk;
  - a refined high-contrast serif (Didone);
  - a geometric sans with generous spacing;
  - or the style's own display treatment (chrome, brush, pixel...).
- Two weights at most: the title heavy or elegant, the kicker light.
- Integrate the title into the image:
  - it sits in negative space (sky, wall, studio background);
  - or it sits behind the head, partly hidden;
  - or it lies in the scene's own light and colour.
- No outline or drop shadow unless the style asks for one. No boxes, pills or plates unless the style defines them.

## 3. Photography (photographic styles)
- Direct it like a film frame, not a photo: name the camera body, lenses and film stock, then write shot size and camera height, lens mm and T-stop, the key light's source, side and angle, the grade, and a specific setting with real materials. Every undescribed choice is a guess, and the model's guesses look like stock (see `prompt-template.md`).
- **Shot style:** a high-end campaign or editorial photograph, not a stock photo.
- **Light:** one motivated key light (window, practical lamp, low sun, a screen's glow) with real shadow falloff. Deep shadows and negative space are welcome. Never flat, bright, even, frontal light.
- **Lens and focus:** name a real lens, either 35 mm environmental or 85 mm portrait. Use shallow depth of field, or deep focus for a vast space.
- **Grade:** a muted, slightly desaturated film grade (Kodak Portra / Vision3 look) with ONE accent colour from the topic. No HDR, no oversaturated colours, no orange-teal cliché.
- **Finish:** a real camera feel: fine grain, slight halation on highlights, true skin texture.
- **Write the result, not only the equipment.** Naming "ARRI Alexa 35, 85mm T1.8" alone gave glossy beauty-ad stills; the user said it looked as if no camera was given. Every camera line ends with what the lens does to the picture: "only she is sharp, the background melts into soft creamy bokeh; visible fine 35mm film grain over the whole frame, slight halation on bright edges, gentle vignette; it looks like a real film frame, not a digital render." Add one line of unretouched skin: "real skin with pores, fine peach fuzz, individual lashes and beard hairs; not airbrushed, no beauty filter, no plastic skin."

## 4. The person acts, not poses
- **Expression:** the person is in a moment: absorbed in the task, looking off-frame at something, mid-gesture, thinking. Do not write "smiling at the camera", "thumbs up" or "arms open".
- **Framing:** vary it per cover. Pick one of:
  - tight portrait (head and shoulders);
  - medium shot from a low angle;
  - a small figure in a vast space;
  - over-the-shoulder.

  The centred full-body standing shot is the last resort.
- **Placement:** put the person off-centre (rule of thirds) unless the style is symmetrical by design.

## 5. One idea, few props
- **One idea:** build one strong visual metaphor for the topic, not a pile of literal props. For "coffee shop", one striking image beats cup + beans + croissant + espresso machine. Examples: the person alone in an empty café at dawn under one hanging lamp, or the person tiny on top of a giant cup.
- **Few objects:** at most one or two topic objects, each "exactly one".
- **Calm background:** keep it simple and dark, or clean white/grey. Never a busy pattern behind the title.

## 6. Colour
- **Palette:**
  - Low-key: near-black, deep greys, the scene's own dark tones.
  - Or clean: white/light grey studio, paper.
- **Accent:** add one accent colour from the topic, in the title or one object.
- **Gradients:** only subtle, two-stop gradients in the title (white→silver, white→peach, white→lime).

## 7. Taste gate (before showing anything)
Put each result next to the image the user gave as a reference, or next to a premium AI brand's cover grid, and look at it in the profile-grid crop too (`scripts/grid_check.py`): people judge a cover where they see it, on the grid, so a title or neckline cut by the 3:4 crop fails even if the full frame is perfect. Then ask:
1. Would a design-led brand post this? If it reads as a YouTube thumbnail, a stock photo or a template, it fails.
2. Is the title short, wide or elegant, and clearly hierarchical? If the letters are condensed or it's a long sentence in one size, it fails.
3. Is there one motivated light and a muted grade? If the light is even and bright or the colours are oversaturated, it fails.
4. Is the person in a moment, not posing for the camera?
5. Is there one idea, not a prop pile?

A failure means a fresh regeneration with the failing line strengthened. Never show a failed cover.

## Reference mode (strongest)
If the user attaches a cover they like (theirs or any brand's), pass it as **Image 2**, with this line: "Image 2 is a STYLE reference only: copy its typography hierarchy, colour grade, light and layout feel; do not copy its text, logo, person or objects." Image 1 is always the person. This matches a look far better than any text description.
