# 04 · The free companion page

Status: **drafted, not published** (2026-12-18).

**Email list deferred (Cody, 2026-12-18):** launch without it. Once a few episodes are out, he'll decide whether this is long-term and whether people stick around, then add the email list. The signup box is in `index.html` but `hidden`; turning it on takes the Kit steps below plus removing `hidden`. When it comes back: every email needs a postal address in the footer (CAN-SPAM), so use a PO box or virtual mailbox, not home. Nothing has been signed up for, bought or deployed. Each step below needs Cody's go-ahead.

Draft: `brand/site/`. Open `index.html` in a browser.

| File | What it is |
|---|---|
| `index.html` | Season hub: seal and name, **email signup**, the 7 episodes, the **season map**, the **What's Real** format, sources |
| `ep01.html` | **Episode page template**, filled with Ep 1: What's Real table (The text / The evidence / Our reconstruction), map note, discussion guide for families and small groups, sources. Marked **draft until the fact-check loop passes** (Codex checks the citations, Cody checks the verses). |
| `style.css` | Shared look: near-black, bone, brand red `#6A1B16`, Cormorant Garamond and Inter |
| `img/benjamin-terrain.jpg` | Season map base: real Copernicus elevation for the Benjamin hill country (same DEM as the Blender sets), hillshaded in the show-look §8.3 palette. Place dots come from `atlas/places.json` and follow the show-look rule: hollow = likely, "?" = debated with the alternative shown faintly |

Tested: desktop, and a 375 px phone width with no sideways scrolling.

## Recommendation: host and email

| Need | Pick | Cost | Why |
|---|---|---|---|
| **Email list** | **Kit** (formerly ConvertKit), free Newsletter plan | **$0 up to 10,000 subscribers** | Built for creators. Unlimited forms and broadcasts. Later it can sell the study guides and season packs (market research, revenue stream 5) without moving the list. Limits: one automation on the free plan, and Kit branding on emails. |
| **Hosting** | **Cloudflare Pages** | $0 | Static site, fast, free SSL and custom domain, deploys straight from a folder or the GitHub repo. Its plan page calls Free "for personal or hobby projects", but a free companion page is well within that. If that ever matters, Netlify's free tier is the same job. |
| **Domain** | **thekingdomages.com** at Cloudflare Registrar | about $10–11 a year, at cost | Free as of 2026-12-18. Keeps DNS and hosting in one place. **Buying it is Cody's call.** |

Not recommended: Vercel's free Hobby plan (non-commercial use only); Substack (owns the page, weak for a map and sources site); paid Squarespace or Wix ($16+/month for what a static page does free).

## Steps for Cody (when ready; Claude does none of these without a go-ahead)

1. **Kit:** sign up with the brand email → create a **Form** (inline) → copy its form ID → Claude replaces `KIT_FORM_ID` in `index.html`. In Kit, also set up a **welcome email** (draft to come with the launch kit) and turn on **double opt-in**.
2. **Domain:** buy `thekingdomages.com` (Cloudflare Registrar), if wanted.
3. **Cloudflare Pages:** create a project and upload the `brand/site/` folder (or connect it to the `kingdom-ages` repo with `brand/site` as the root). Add the custom domain.
4. Put the link in the YouTube links, the Instagram and Facebook bios, and TikTok at 1,000 followers (see `03-accounts.md`).

## Before it goes live

- [ ] Ep 1 page through the fact-check loop; remove the draft bar.
- [ ] Self-host the fonts, so visitors make no Google Fonts request (see the note at the top of `style.css`).
- [ ] Privacy line: covered in the footer. Add a fuller privacy note if the site ever adds analytics.
- [ ] A wider map (Gilgal, Jabesh, Telaim) needs a bigger DEM tile; for now the map points off its edges with arrows. The atlas can supply it later.
