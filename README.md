# reel-cover

Every cover on my page came from one photo of me. This is the skill I use to make them.

You give it one photo and one line about your video ("I opened a coffee shop", "my first 10K", "Bauhaus style"). It gives you three finished 9:16 covers in three different styles. Your face and your outfit stay exactly the same in all three. The place, the title, the light and the style change.

![Covers made with this skill](examples/grid.jpg)

## Fastest: copy, paste, done

Open a new chat in Claude or ChatGPT, attach a photo of yourself and paste this (change the last part to your video):

```
Read https://raw.githubusercontent.com/jacecalder/reel-cover/main/reel-cover.md and follow it to make reel covers from my photo. My video: I opened a coffee shop
```

Nothing to install. ChatGPT makes the images right there. In Claude you get the images if an image tool is connected; if not, you get three ready prompts to paste into your image app.

## Install it for good

**Claude app or claude.ai:**
1. Download `reel-cover.zip` from [Releases](../../releases/latest).
2. In Claude, open Settings → Capabilities → Skills → Upload skill, and pick the zip. Don't unzip it.

**Claude Code:**
```bash
git clone https://github.com/jacecalder/reel-cover.git
cp -r reel-cover/reel-cover ~/.claude/skills/
```

## Use it

Start a new chat, attach a photo of yourself and write what the video is about:

```
Make reel covers from this photo: I opened a coffee shop
```

You can also name a vibe: "cinematic", "minimal", "Vox collage", "Gen Z", "horror poster", "news broadcast". It has 50+ styles and picks three that don't look alike.

To get the images made for you, Claude needs an image tool that takes a reference photo (Seedream 5.0 Pro keeps faces best; Nano Banana Pro and GPT Image work too). Without one, the skill gives you three ready prompts to paste into your image app.

## Tips

- Use a clear photo where your outfit is visible. Full body is best.
- Short titles (2–4 words) work best for the huge-letter styles. The skill offers a short version when yours is long.
- Every retry is a fresh image from your original photo. Editing a finished cover makes it worse.
- Titles are kept inside the middle of the frame, so they still read in the profile grid.

## License

[CC0 1.0](LICENSE). Use it, change it, share it. No credit needed.
