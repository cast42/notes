---
type: "article"
source_url: "https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-nano-banana"
canonical_url: "https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-nano-banana"
title: "The ultimate Nano Banana 3 prompting guide"
author: "Khulan Davaajav"
created_at: "2026-03-05"
date: "2026-03-05"
topics: ["designing_things_people_love"]
tags: []
resource: "https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-nano-banana"
generated: {"by": "process:note-ingest", "at": "2026-12-08T18:57:01+00:00"}
sources: [{"id": "original", "resource": "https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-nano-banana"}]
content_hash: "a2f65467735d1ada43cfa046e8bae210b0c27d8a447549796b00320748b5b8fa"
extracted_at: "2026-12-08T18:57:01+00:00"
extractor: "jina-reader"
---

# Raw content

Source: https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-nano-banana


Title: The ultimate Nano Banana prompting guide

URL Source: https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-nano-banana

Published Time: 2026-03-06

Markdown Content:
Creativity starts with a prompt.

Our [earlier guide](https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-nano-banana-2026) shared best practices for creating compelling images with Nano Banana 2 and Nano Banana Pro. Now, Nano Banana 3 is our best image model yet, built to give creatives more precision and control, including understanding individual objects, depth layers, typography, and brand details inside an image.

Below are the prompting formulas, workflows, and visual examples that work best, plus a quick refresher on the basics at the end if you’re new to Nano Banana.

Note: This guide covers the full set of capabilities available in Nano Banana 3. Depending on the tool you use, some features and settings may vary. If you are building directly with the API, see the [developer's guide to Nano Banana 3.](https://cloud.google.com/blog/topics/developers-practitioners/devs-guide-to-nano-banana-3)

**What you'll learn in this guide:**

1.   What's new in Nano Banana 3 and capabilities at a glance

2.   Prompting basics for beginners

3.   Four habits for writing reliable prompts using Nano Banana 3

4.   Step-by-step frameworks for every new capability

5.   Quick fixes for common issues

### **What's new in Nano Banana 3**

Nano Banana 3 understands the individual objects, surfaces, and text inside an image:

*   **Precise edits:** Edit specific regions by prompt, by adding visual annotations (circles, arrows, or callouts) directly on the image, or with a mask that locks everything outside it.

*   **Transparent cutouts:** Generate die-cut stickers, brand logos, and isolated products or pull individual products straight out of a photoshoot, on true transparency.

*   **Layer decomposition:** Break down any image or finished ad into a clean background and separate transparent layers you can rearrange, edit, or animate.

*   **Layered SVG with editable text:** Output ads, posters, and slides with live editable text and movable image layers so you can update headlines or stats without regenerating.

*   **Color and font control:** Apply HEX colors (such as #1626C7), match named or uploaded reference fonts, wrap labels onto 3D packaging, and combine multiple reference images.

*   **Long editing sessions:**Keep faces, products, and room geometry steady across long editing sessions without quality drifting.

*   **Up to 8K and real-world grounding:**Native 1K and 2K generation, with upscaling to 2K, 4K, and 8K, and ground visuals in web search, video, or PDFs.

![Image 1: https://storage.googleapis.com/gweb-cloudblog-publish/images/01_-_Hero_multi-reference_room_staging_ErY.max-2200x2200.png](https://storage.googleapis.com/gweb-cloudblog-publish/images/01_-_Hero_multi-reference_room_staging_ErY.max-2200x2200.png)

**Capabilities at a glance**Check the official [Nano Banana 3 documentation](https://docs.cloud.google.com/gemini/platform/models/gemini/nano-banana-3) for the latest details:

*   **Inputs:** Text, multiple reference images (PNG, JPEG, WEBP, HEIC, HEIF), videos (MP4 or YouTube links), and PDFs.

*   **Outputs:** Standard images, transparent PNG cutouts (with full-range alpha transparency for soft shadows and fine edges), multi-layer PNG stacks, and layered SVGs with editable text.

*   **Sizes and aspect ratios:** 1K, 2K, 4K, and 8K, across 14 preset ratios (including 1:1, 4:5, 16:9, 9:16, 21:9, and ultra-wide or tall banners) plus custom ratios like 2:1.

*   **Thinking levels:** Use **minimal** for fast drafts, **medium** (default) for everyday work, and **high** for dense text, fine details, complex layouts, and aligned layer decomposition.

*   **Grounding and trust:** Grounded in the Gemini model’s real-world knowledge and web search. Generated images carry an imperceptible SynthID watermark and C2PA Content Credentials.

### **New to Nano Banana? The prompting basics**

Five fundamentals make every generation sharper from turn one:

*   **Write a narrative scene, not keywords:** Follow [Subject] + [Action] + [Location/context] + [Composition] + [Style/specs]: "A matte ceramic espresso cup with a thin gold rim, steam rising from fresh crema, resting solidly on a travertine counter in morning window light. Low angle, cup in the left third with clean space on the right for copy."

*   **Use a photographer's brief for realism:** Name the camera, lens, film stock, light, and imperfect texture, plus a short avoid list: "Shot on a medium-format 6x7 film camera, 105mm lens, warm 400-speed color negative film, natural window light. Visible skin pores, natural fabric weave, and creases. Avoid: airbrushed skin, HDR, CGI sheen, stock-photo posing."

*   **Direct lighting and mood like a creative director:**Changing just the lighting, surface, and film cues transforms the exact same chilled beverage can across three distinct campaign moods below.

*   **Control camera optics and art-style transfer independently:** From one approved 50mm anchor portrait, shift focal length (24mm low-angle wide, 85mm shallow-depth close-up) or restyle the medium (editorial risograph screenprint) while keeping likeness and wardrobe locked.

*   **Favor positive framing — with targeted exceptions:** Describe "empty cobblestone street" rather than "no cars," saving negatives for clean exclusions ("no logos, no watermarks") and removals ("remove the mug").

### **Four habits for better Nano Banana 3 prompts**

1.   **End every edit with a keep clause:** Name what must stay identical ("Keep the architecture, lighting, rug, and camera angle unchanged. Change nothing else.").

2.   **Target one unambiguous element:** Point by position ("the pendant lamp on the left"), reference number ("image 2"), or colored mark ("circled in red"). Use a mask when surrounding pixels must stay locked—you can generate masks quickly with a 1K draft pass or an agent rather than painting them by hand.

3.   **Use the right mode alongside your prompt:** When your tool offers dedicated options for transparent backgrounds, editable SVG, or upscaling, turn them on and reinforce them in your prompt rather than relying on text alone.

4.   **Branch from an approved master, then upscale last:** Draft at 1K–2K, branch variants in 1–2 hops from your sharpest master instead of long chains, and finish with upscaling.

### **Prompting frameworks for new capabilities**

#### 1. Precise edits: prompt, sketch, or mask

Use the lightest control that fits: a prompt for color, material, or finish swaps, a sketch to mark placement visually, or a mask when products, faces, or layouts must stay locked.

*   **Prompt edit:**[Change] + [Target] + [Material/color details] + [Keep clause] — Prompt: "Reupholster the cobalt sofa in this Milanese design gallery in warm terracotta bouclé (#C86D49) and swap the green marble plinth for honed travertine. Keep the amber Murano glass lamp, glass vessels, terrazzo floor, daylight, and camera angle identical."

*   **Sketch annotation:**[Annotated image] + [Meaning of each colored mark] + [Remove all marks] + [Keep clause] — Prompt: "Move the cognac leather tubular-chrome lounge chair inside the dashed blue circle across to the sunlit window where the blue arrow points, angled inward toward the coffee table. Replace the wooden cube circled in red with an arched brushed-chrome floor lamp. Remove all drawn marks and match the room's daylight and shadows."

*   **Mask edit:**[Base image] + [Same-size mask] + [Product reference] + [What fills the masked area] + [Keep clause] — Prompt: "Replace only the masked jeans with the pleated black wool midi skirt from image 2. Keep the leather trench coat, pose, and concrete steps locked."

![Image 2: https://storage.googleapis.com/gweb-cloudblog-publish/images/02_-_Precise_edits_prompt_sketch_and_mask_.max-2200x2200.png](https://storage.googleapis.com/gweb-cloudblog-publish/images/02_-_Precise_edits_prompt_sketch_and_mask_.max-2200x2200.png)

**Tips:**

*   **Mask the entire old object plus its shadow and reflection** with a small margin so no leftover hem or cast shadow stays behind. Keep base images at 2K or under for mask edits, then upscale afterward if needed.

*   **Need a crisp mask fast?** Run a quick 1K minimal-thinking draft pass to output a black-and-white silhouette mask or extract the subject onto transparency, then use (or invert) that silhouette as your mask — or let an agent or creative tool build the mask for you.

#### 2. Transparent images and cutouts

Generate isolated studio products, die-cut stickers, and brand marks on true transparency, or extract individual catalog items straight out of a lifestyle shoot.

**Formula:**[Subject, sticker, or extraction target] + [Isolated on a transparent background] + [Border, margin, and edges] + [Reconstruction or alignment rule]

**In-place extraction:** "Extract each apparel item from this candid street-style shot onto a transparent background, reconstructing hidden sections ghost-mannequin style with crisp edges and no cast shadow."

![Image 3: https://storage.googleapis.com/gweb-cloudblog-publish/images/03_-_Transparent_cutouts_for_ecommerce.max-2200x2200.png](https://storage.googleapis.com/gweb-cloudblog-publish/images/03_-_Transparent_cutouts_for_ecommerce.max-2200x2200.png)
**Die-cut stickers:** "Die-cut matte vinyl sticker for a cloud platform: circular Swiss-grid badge in electric cobalt (#1626C7) and white with a vermilion (#FF4D00) dot, reading "99.99% UPTIME" and "GLOBAL CLOUD", surrounded by a thick even white die-cut contour. Crisp edges, generous margin on all sides, isolated on a transparent background. No cast shadow."

![Image 4: https://storage.googleapis.com/gweb-cloudblog-publish/images/04_-_Transparent_stickers_VSoxL5o.max-2200x2200.png](https://storage.googleapis.com/gweb-cloudblog-publish/images/04_-_Transparent_stickers_VSoxL5o.max-2200x2200.png)

**Tips:**

*   **Avoid backdrop words, and choose your shadow style.** Mentioning a floor or plinth competes with transparency. For clean stickers or catalog items, add "no cast shadow" and add shadows later in your design tool—or, when you want grounded drop-in assets right away, explicitly prompt for a "soft, semi-transparent contact shadow" using Nano Banana 3's partial transparency.

*   **Ask explicitly for a die-cut border on stickers.** Phrases like "thick even white die-cut vinyl contour" and "generous margin on all sides" give print-ready silhouettes without clipped edges.

*   **Call out interior gaps and hidden parts.** Specify "keep space inside handles transparent" or "reconstruct hidden sections ghost-mannequin style" when extracting worn garments.

#### 3. Layer decomposition

Split an overlapping scene or finished ad into a cleanly inpainted background plate plus separate aligned transparent layers, restoring hidden text or scenery behind foreground subjects so you can reformat in other tools or animate parallax rigs without regenerating.

**Formula:**[Decompose this image] + [Clean inpainted background] + [Named object or depth layers] + [Rebuild hidden parts] + [Preserve positions]

**Decompose → instantly re-compose an ad (marketing and design):** "Decompose this 16:9 poster into 4 aligned layers on the original canvas: Layer 1 clean inpainted warm plaster wall with the diagonal window shadow; Layer 2 transparent PNG of ONLY the giant bold "MOTION" headline with the hidden middle letters "O", "T", and "I" fully restored behind the shoe; Layer 3 transparent PNG of ONLY the floating sculptural running shoe; Layer 4 transparent PNG of the corner metadata text. Keep every layer at its exact original position and size."

![Image 5: https://storage.googleapis.com/gweb-cloudblog-publish/images/05_-_Layer_decomposition_and_ad_remix.max-2200x2200.png](https://storage.googleapis.com/gweb-cloudblog-publish/images/05_-_Layer_decomposition_and_ad_remix.max-2200x2200.png)
**Decomposed transparent parallax layers (gaming, film, and animation):** "Decompose this 16:9 adventure-game key art into 4 aligned depth layers for 2.5D parallax: Layer 1 clean inpainted golden sky, mountains, and valley with the bridge, traveler, and pine trees removed; Layer 2 transparent PNG of ONLY the ancient sandstone viaduct with the hidden stone arch behind the traveler reconstructed; Layer 3 transparent PNG of ONLY the traveler in the orange cloak and mossy cliff ledge; Layer 4 transparent PNG of ONLY the right-edge foreground pine tree and ferns. Keep exact original positions and scale."

![Image 6: https://storage.googleapis.com/gweb-cloudblog-publish/images/06_-_Layer_decomposition_3D_parallax.max-2200x2200.png](https://storage.googleapis.com/gweb-cloudblog-publish/images/06_-_Layer_decomposition_3D_parallax.max-2200x2200.png)

**Tips:**

*   **Name every object or depth plane you want separated.** Unnamed items stay baked into the background; group small props together ("traveler and mossy cliff ledge as one layer").

*   **Ask explicitly to restore hidden areas.** Calling out "with the hidden middle letters 'N', 'E', and 'T' fully restored" or "reconstruct the stone arch behind the traveler" produces clean plates you can move freely in your design tools.

*   **Use high thinking for aligned layers.** While medium thinking is ideal for everyday work, high thinking keeps objects locked to their original canvas coordinates, while lower settings can return enlarged, centered cutouts.

#### 4. Layered SVG with editable text

Generate or convert ads, posters, and slides into an SVG with live editable text and movable image plates, letting teams update headlines, stats, or translations right in their design tool with zero extra generations.

**Formula:**[Layered design + format] + [Each quoted text string + role] + [Font style and HEX colors] + [Clean imagery]

*   **New layered ad:** "Turn this editorial portrait wearing over-ear headphones into a layered 16:9 campaign ad with editable vector text layers. Left side in warm white (#FAF5EE) Google Sans Display: "In your own world."; smaller subline beneath: "Noise-canceling headphones". Keep the subject, burgundy knit polo, armchair, lamp, vinyl shelves, and warm wood lighting untouched. No other text."

*   **Convert an existing slide:** "Rebuild this slide as a layered SVG with live editable text layers for the headline, stat, and labels, keeping the sourdough photograph on its own layer."

![Image 7: https://storage.googleapis.com/gweb-cloudblog-publish/images/07_-_Layered_SVG_with_editable_text.max-2200x2200.png](https://storage.googleapis.com/gweb-cloudblog-publish/images/07_-_Layered_SVG_with_editable_text.max-2200x2200.png)

**Tips:**

*   **State "layered" and "editable text" in the prompt** and quote each copy block separately with its role (headline, stat, CTA).

*   **Name standard or web-available fonts.** Nano Banana 3 falls back to the closest visual match for proprietary fonts; treat image-to-SVG conversion as a structured rebuild, not a pixel trace.

#### 5. Brand control: exact colors, curved packaging typography, fonts, and localization

Replace vague adjectives ("brand red," "clean serif") with HEX values, named fonts, uploaded typeface specimens, or flat label artwork that Nano Banana 3 bends cleanly onto 3D packaging.

**Curved and crumpled packaging wrap + exact HEX flavors:**

*   **Step 1 (wrap flat label graphic onto a blank can):** "Wrap the label from image 2 around the blank aluminum can in image 1 in satin #E2F13B ink with cobalt #1626C7 text, leaving the silver lid exposed and bending the wavy lettering under the water droplets."

*   **Step 2 (branch HEX flavors and squeezed geometry in 1 hop):** "Branch Tart Cherry (#E62429), Matcha Mint (#25B567), and a finished, popped-tab Wild Berry (#8C52FF) can be heavily squeezed sideways so every letter creases across the crushed metal."

![Image 8: https://storage.googleapis.com/gweb-cloudblog-publish/images/08_-_Exact_brand_colors_with_HEX_bXP3CsX.max-2200x2200.png](https://storage.googleapis.com/gweb-cloudblog-publish/images/08_-_Exact_brand_colors_with_HEX_bXP3CsX.max-2200x2200.png)
**Reference font matching:** "Re-set only the headline words "NEXT" and "RISE" in image 1 to match the heavy slab-serif specimen in image 2, keeping height, color, milestones, and lighting identical."

![Image 9: https://storage.googleapis.com/gweb-cloudblog-publish/images/09_-_Reference_font_matching_UcqXRGD.max-1600x1600.png](https://storage.googleapis.com/gweb-cloudblog-publish/images/09_-_Reference_font_matching_UcqXRGD.max-1600x1600.png)
**Multilingual localization:** "Localize all English text on this Swiss-grid cloud platform slide into Spanish ("PLATAFORMA CLOUD · 2026", "LANZA MÁS RÁPIDO. CERO CAÍDAS.", "12 ms red global · SLA 99.99%", and the tiny printed "RED GLOBAL" label on the white anodized aluminum telemetry dial). Keep the drafting grid, vermilion rotary knob, and studio shadow identical."

![Image 10: https://storage.googleapis.com/gweb-cloudblog-publish/images/10_-_Multilingual_localization_F3Z4u31.max-2200x2200.png](https://storage.googleapis.com/gweb-cloudblog-publish/images/10_-_Multilingual_localization_F3Z4u31.max-2200x2200.png)

**Tips:**

*   **Describe surface physics when wrapping 3D packaging.** Start from an evenly lit blank product shot plus your flat label graphic, and specify cylindrical or creased perspective, ink finish, exposed metal rims, and condensation droplets.

*   **Quote translations for product terms.** Use high thinking when localizing curved packaging copy.

#### 6. Long editing sessions and multi-turn consistency

Nano Banana 3 preserves room geometry, product proportions, brand palettes, and talent likeness across multi-turn edits, so you can walk through step-by-step client revisions or expand one visual spark into a full brand launch without drift.

**Formula per turn:**[One clear incremental addition or revision] + [Exact keep clause locking architecture, camera, and prior edits]

**Chained design session (turns 1–8 from one locked angle):** Start from an empty architectural shell (Turn 1), then build and revise step by step—adding a fluted travertine espresso bar (Turn 2), smoked-oak shelving (Turn 3), seating (Turn 4), an olive tree and brushed-chrome dome pendants (Turn 5), a live client cushion swap from cobalt wool to cognac leather (Turn 6), morning styling (Turn 7), and late evening night lighting (Turn 8). Ending every turn with "Keep the exact camera angle, window frames, walls, and all previously placed fixtures identical. Change nothing else" holds every beam and shelf steady across the whole session.

![Image 11: https://storage.googleapis.com/gweb-cloudblog-publish/images/11_-_Multi-turn_design_session_consistency.max-2200x2200_40SSNN8.png](https://storage.googleapis.com/gweb-cloudblog-publish/images/11_-_Multi-turn_design_session_consistency.max-2200x2200_40SSNN8.png)
**Spark to brand (botanical spark + locked mark → full brand system):** Pair two lightweight references—one tactile botanical spark (fresh fig leaf and halved figs on terracotta #C86D49 with a cobalt #1626C7 edge) plus a locked master mark (cobalt fig-leaf emblem over a white high-contrast serif FIGUE 04 wordmark)—then branch consistently across a 35mm campaign poster, an unfolded perfume box dieline with exact quoted notes, flagship retail signage, and a coordinated fragrance line (flacon, travel spray, ceramic candle, and discovery vials).

![Image 12: https://storage.googleapis.com/gweb-cloudblog-publish/images/12_-_Spark_to_brand_identity_and_packaging.max-2200x2200.png](https://storage.googleapis.com/gweb-cloudblog-publish/images/12_-_Spark_to_brand_identity_and_packaging.max-2200x2200.png)

**Tips:**

*   **Make one change per turn.** Separating build-out steps (fixtures → shelving → seating → finish swap → final styling) keeps earlier details crisp and makes client rollbacks effortless.

*   **Quote every word on flat packaging dielines.** Nano Banana 3 builds accurate carton flaps, crease lines, and calibration bars, but leaving small text unspecified invites filler copy; quote exact short strings for each panel.

*   **Label reference images by role, and what****not****to copy.** Separate talent, palette, props, and location into clear numbered roles so unwanted backgrounds or lighting don't bleed in.

#### 7. 8K output and real-world grounding

**Upscaling to 8K:**Generate native 1K and 2K outputs, with options to upscale up to 8K for maximum detail on hero visuals. Once an approved 1K–2K asset is locked, upscale it to 4K or 8K. It skips generative edits, preserving fine bee hairs, translucent wing veins, individual pollen grains, delicate flower petals, and fine typography faithfully with no prompt required.

![Image 13: https://storage.googleapis.com/gweb-cloudblog-publish/images/13_-_8K_upsample-only_macro_detail.max-2100x2100.png](https://storage.googleapis.com/gweb-cloudblog-publish/images/13_-_8K_upsample-only_macro_detail.max-2100x2100.png)

**Web search, video, and PDF:** Tell Nano Banana 3 where to look, what to pull, and how to visualize it ([Source] + [What to pull] + [Visual format]).

*   **Search-grounded infographic:** "Search for typical fermentation, roasting, conching, and tempering times and temperatures for single-origin dark chocolate, then design a 16:9 five-stage process slide titled "BEAN TO BAR" with rounded photo cards and verified timings and temperatures beneath each stage."

*   **Video or PDF:** Attach an MP4, YouTube link, or PDF and prompt: "Summarize the three Q3 growth drivers from this PDF into a clean 16:9 executive slide in #1A73E8 and #1F1F1F."

![Image 14: https://storage.googleapis.com/gweb-cloudblog-publish/images/14_-_Grounded_infographic_with_Google_Sear.max-2200x2200_wQVHKzC.png](https://storage.googleapis.com/gweb-cloudblog-publish/images/14_-_Grounded_infographic_with_Google_Sear.max-2200x2200_wQVHKzC.png)

**Tips:** Turn on web search when you need live facts or real-world visual references. Always double-check generated dates, figures, and citations before publishing.

### **Quick fixes for common issues**

*   **Edit changed untouched areas:** Add a keep clause; if it still drifts, circle the area or use a mask.

*   **Shadow or old object remnant left behind:** Expand the mask slightly past the full silhouette, shadow, and reflection.

*   **Cutout or layer shifted position:** Keep the original aspect ratio unchanged, state "keep exact original position and size," and switch to high thinking for layers.

*   **People look plastic or pasted onto the background:** Describe concrete skin texture ("fine lines, pores, natural freckles, prominent film texture"), vary pose and head angle across turns, and specify how the scene's light bounces on skin, hair, and eyes.

*   **Phantom light or unwanted logos:** Name every light source ("lit only by the amber lamp; no ceiling lights"), add "no logos, no extra text," and cut anything you don't want drawn.

*   **Quality softens across long chains:** Branch variants in 1–2 hops from one sharp master, and upscale last.

### **Go further**

Beyond retail and marketing campaigns, Nano Banana 3 handles specialized visual workflows across architecture and cinema pre-visualization in a single prompt, including seamless CAD wireframe-to-photo architectural splits and multi-panel illustrated storyboards with locked character silhouettes and camera notes.

![Image 15: https://storage.googleapis.com/gweb-cloudblog-publish/images/17a_-_CAD_wireframe-to-photo_architectural.max-2200x2200_UVon8jo.png](https://storage.googleapis.com/gweb-cloudblog-publish/images/17a_-_CAD_wireframe-to-photo_architectural.max-2200x2200_UVon8jo.png)![Image 16: https://storage.googleapis.com/gweb-cloudblog-publish/images/17b_-_Multi-panel_film_storyboard_TubWHHx.max-2200x2200.png](https://storage.googleapis.com/gweb-cloudblog-publish/images/17b_-_Multi-panel_film_storyboard_TubWHHx.max-2200x2200.png)

*   **Nano Banana 3 + Gemini model:** Pair Nano Banana 3 with Gemini to apply shared brand guidelines automatically across campaigns or orchestrate multi-step creative workflows.

*   **Nano Banana 3 + Gemini Omni and Lyria:** Generate locked keyframes, storyboards, or decomposed layers in Nano Banana 3, animate them in Gemini Omni, and score them with Lyria.

### Ready to try it?

Starting today, Nano Banana 3 is available in [Gemini for business](https://cloud.google.com/gemini) via the API and rolling out to the agent.

Building with the API? Read the [developer's guide](https://cloud.google.com/blog/topics/developers-practitioners/devs-guide-to-nano-banana-3) to Nano Banana 3.

Posted in
*   [AI & Machine Learning](https://cloud.google.com/blog/products/ai-machine-learning)
