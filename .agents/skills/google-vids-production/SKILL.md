---
name: google-vids-production
description: Use when automating Google Vids with vids-mcp to produce long 1+ minute films, presenter ads, or multi-character dialogue scenes without character or setting drift
---

# Google Vids Production (`vids-mcp`)

End-to-end production workflow for automating Google Vids through [`threatmind-dev/vids-mcp`](https://github.com/threatmind-dev/vids-mcp) (supports Claude Code, Antigravity, and Codex; requires local **Node.js >= 20**, **Google Chrome**, and **FFmpeg** — browser-only chat UIs cannot run local MCPs).

---

## 1. Setup & Account Preconditions

1. **Install & connect `vids-mcp`** as an MCP server named `vids` (using `threatmind-dev/vids-mcp`, which includes the Dec 2026 Google Vids UI fixes).
2. **Switch Google Account to English (Mandatory):** Non-English accounts (e.g., Portuguese) fail to match Vids buttons and trigger session conflicts.
   - Change Google Account language to **English**, then **sign out and sign back in** (changing language without re-authenticating is not enough).
3. **Keep the MCP Chrome window open:** Log in once in the Chrome instance launched by `vids-mcp`. You may minimize or background it, **never close it**.
4. **First-use Image Rights modal:** The first time an uploaded image/frame is used, Vids pauses on a usage-rights warning until someone clicks **Agree** once.
5. **Tier limits:** Full HD long films and AI avatars require **Google AI Pro**; free accounts are limited to short, lower-resolution clips.
6. **When an MCP tool fails mid-run:** `vids-mcp` drives the Vids web UI, not an official API. If Google changes a button, inspect and patch the selector in `vids-mcp` and retry that step — do **not** restart the production from scratch.

---

## 2. Production Mode Selection

| Goal | Workflow | Key Technique |
|---|---|---|
| **1+ min single-shot film** | Last-Frame Chain + Movie Bible | Start each 15s block from the exact last frame of the previous block |
| **Presenter / product ad** | AI Avatar + PiP | 4s full-screen hook → corner circle PiP + generated background + music + watermark blur |
| **Dialogue / soap opera** | Native clip speech + Last-Frame Chain | Specify exact accent in one prompt sentence (e.g., *"Lisbon European Portuguese"*) |
| **Crisp text, charts, UI** | **Do not use Vids** | Use code-driven rendering (e.g., Remotion/FFmpeg/HTML) instead; Vids excels at people, places, and movement |

---

## 3. Workflow A: Long Films (1+ Minute, Zero Face Drift)

Naive Vids `Extend` chains drift faces, clothes, and lighting, and re-uploading trimmed video to extend is blocked in regions such as the EU/Portugal. Use the **Last-Frame Chain** instead:

### Step 1 — Single-Message Intake
Before generating anything, ask everything in **one message**:
- Propose **3 single-location film ideas**
- Ask at most **3 questions** with recommended defaults:
  1. **Aspect ratio:** `16:9` (YouTube) or `9:16` (Shorts / Reels / TikTok)
  2. **Duration:** e.g. `60s` (`4 × 15s` blocks)
  3. **Style:** `Realistic` or `3D Animation`

### Step 2 — Write the Movie Bible
Lock these four elements before generating Block 1, and **copy the Movie Bible word-for-word into every block prompt**:
1. **Visual style** (lighting, palette, rendering style)
2. **Setting** with every background object in a fixed place
3. **Characters** described **strictly by visual appearance** (face, hair, clothes, proportions)
4. **Fixed camera** framing

**Scene-design rules:**
- **Prefer:** Continuous single-location action in front of the camera (decorating a cake, planting a bowl garden, shaping clay on a potter's wheel).
- **Avoid:** Rain, smoke, sparks, and loose/floating tools — Vids frequently breaks continuity on them across splices.

### Step 3 — Generate & QC Each 15s Block
For each block `i = 1..N`:
1. **Block 1:** Generate from the Movie Bible + Block 1 action.
2. **Block `i > 1`:** Extract the **exact last frame** of Block `i-1` as an image, upload/send it to Vids, and animate Block `i` starting from that image with the **verbatim Movie Bible** + Block `i` action.
3. **Per-block QC (Contact Sheet):** Extract 1 frame every `1.5s` from the generated clip and inspect for:
   - Objects appearing out of nowhere
   - Face, clothing, or lighting drift
   - Subject leaving the frame
4. **Retry budget:** If a block fails QC, remake that block **once** before moving on.

### Step 4 — FFmpeg Assembly & Delivery
1. Concatenate all blocks (`0s`, `15s`, `30s`, `45s`, ...), **trimming the duplicated boundary frame** at each splice so transitions are seamless.
2. **Level audio** across blocks.
3. Deliver the final Full HD video along with a **timestamped defect list** noting any minor imperfections and the exact second they occur.

---

## 4. Workflow B: Presenter Ads (No Reference Photo Needed)

1. **Avatar:** Pick a pre-made Vids avatar or describe the presenter in text (e.g., age, hair, wardrobe, setting). Vids generates 4 portraits — select the most natural one.
2. **Layout & Pacing:**
   - **0–4s:** Full-screen presenter hook.
   - **4s–end:** Shrink presenter to a **corner circle (PiP)** over a Vids-generated background.
3. **Finish:** Add background music, **blur/mask the Vids corner watermark**, and export Full HD.
4. **Accent note:** Vids avatars default to **Brazilian Portuguese** even when given European Portuguese text. Use Workflow C if European Portuguese is required.

---

## 5. Workflow C: Multi-Character Dialogue / Soap Operas

1. Write character lines directly into the clip prompt (Vids generates lip-synced speech).
2. Lock the accent explicitly in **one sentence** of the prompt (e.g., *"Characters speak in European Portuguese with a Lisbon accent"* vs *"Brazilian Portuguese"*).
3. Chain scenes with the **Last-Frame Trick** (Workflow A, Step 3) to keep character faces and voices consistent across cuts.
