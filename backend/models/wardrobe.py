"""
Smart Wardrobe AI
-----------------
Step 1  analyze_items()  -> a vision AI looks at each photo and describes the
                            clothing item (category, name, colour, pattern, occasions).
Step 2  build_outfits()  -> OUR OWN rule-based logic (colour theory + occasion
                            + pattern rules) combines those items into outfits.

So the AI "sees" the clothes, and the matching is explainable code you can
describe in your project report.
"""

import os
import io
import re
import json
import base64
import requests
from PIL import Image

# ------------------------------------------------------------------
# SETTINGS
# ------------------------------------------------------------------
# FREE option (default): Google Gemini via Google AI Studio  -> GEMINI_API_KEY
# Optional paid backup  : Anthropic Claude                    -> ANTHROPIC_API_KEY
# If GEMINI_MODEL is not set, these models are tried in 
# 2.5-flash"]
#h", "gemini-1.5-pro"]
GEMINI_MODELS = ["gemini-3.5-flash-lite", "gemini-3.6-flash", "gemini-2.5-flash"]
ANTHROPIC_MODEL = os.getenv("ANTHROPIC_MODEL", "claude-sonnet-5-5")

CATEGORIES = ["top", "bottom", "one_piece", "outerwear", "footwear", "accessory"]
OCCASIONS = ["casual", "formal", "party", "ethnic", "sporty"]
COLORS = [
    "black", "white", "grey", "beige", "navy", "brown", "denim",
    "red", "maroon", "pink", "orange", "yellow", "green", "olive",
    "blue", "purple", "other",
]
PATTERNS = ["solid", "striped", "checked", "printed"]

NEUTRALS = {"black", "white", "grey", "beige", "navy", "brown", "denim"}

# Non-neutral colour pairs that look good / clash together
GOOD_PAIRS = {
    frozenset(p) for p in [
        ("blue", "orange"), ("blue", "yellow"), ("purple", "yellow"),
        ("maroon", "olive"), ("pink", "purple"), ("green", "pink"),
        ("red", "blue"), ("olive", "orange"), ("maroon", "pink"),
    ]
}
CLASH_PAIRS = {
    frozenset(p) for p in [
        ("red", "pink"), ("red", "orange"), ("red", "green"),
        ("orange", "pink"), ("purple", "green"), ("red", "purple"),
        ("yellow", "pink"), ("orange", "purple"),
    ]
}


# ------------------------------------------------------------------
# STEP 1 : IMAGE ANALYSIS (vision AI)
# ------------------------------------------------------------------
SYSTEM_PROMPT = f"""You are a fashion-analysis engine. The user sends several photos,
each labelled "Image N:". Each photo should show ONE clothing item or accessory.

Return ONLY a JSON array (no markdown, no explanation) with one object per image,
in the same order, using exactly these keys:

  "image"       : the image number N (integer)
  "is_clothing" : true/false - false if the photo is not a clothing item/accessory
  "category"    : one of {CATEGORIES}
                  (top = shirt/t-shirt/kurti/blouse/sweater, bottom = jeans/trousers/skirt/shorts,
                   one_piece = dress/saree/jumpsuit/kurta set, outerwear = jacket/blazer/coat/hoodie,
                   footwear = any shoes/sandals, accessory = watch/bag/belt/scarf/cap etc.)
  "name"        : short descriptive name, e.g. "White cotton shirt"
  "color"       : the MAIN colour, one of {COLORS}
                  (use "denim" for blue jeans/denim, "navy" for dark blue)
  "pattern"     : one of {PATTERNS}
  "occasions"   : 1-3 values chosen from {OCCASIONS} that this item suits

If is_clothing is false, still return the object with category "accessory",
name "Not a clothing item", and sensible defaults."""


def _prepare_image(image_bytes, max_side=1024):
    """Resize + convert to JPEG so any png/webp/jpg works and uploads stay small."""
    img = Image.open(io.BytesIO(image_bytes))
    img = img.convert("RGB")
    img.thumbnail((max_side, max_side))
    buffer = io.BytesIO()
    img.save(buffer, format="JPEG", quality=85)
    return base64.standard_b64encode(buffer.getvalue()).decode("utf-8")


def _extract_json(text):
    """Pull a JSON array out of the model reply (handles ```json fences)."""
    text = text.strip()
    text = re.sub(r"^```(?:json)?", "", text).strip()
    text = re.sub(r"```$", "", text).strip()
    start, end = text.find("["), text.rfind("]")
    if start == -1 or end == -1:
        raise ValueError("AI did not return a JSON list.")
    return json.loads(text[start:end + 1])


def _clean_item(raw, index):
    """Make sure every value is one of the allowed options."""
    category = raw.get("category", "accessory")
    if category not in CATEGORIES:
        category = "accessory"

    color = str(raw.get("color", "other")).lower()
    if color not in COLORS:
        color = "other"

    pattern = str(raw.get("pattern", "solid")).lower()
    if pattern not in PATTERNS:
        pattern = "solid"

    occasions = [o for o in raw.get("occasions", []) if o in OCCASIONS]
    if not occasions:
        occasions = ["casual"]

    return {
        "index": index,
        "is_clothing": bool(raw.get("is_clothing", True)),
        "category": category,
        "name": str(raw.get("name", "Clothing item"))[:60],
        "color": color,
        "pattern": pattern,
        "occasions": occasions,
    }


def _call_gemini(api_key, image_b64_list):
    """Free option. Returns the model's text reply."""
    forced = os.getenv("GEMINI_MODEL")
    models = [forced] if forced else GEMINI_MODELS

    parts = []
    for number, b64 in enumerate(image_b64_list, start=1):
        parts.append({"text": f"Image {number}:"})
        parts.append({"inlineData": {"mimeType": "image/jpeg", "data": b64}})
    parts.append({"text": "Analyze every image and return the JSON array."})

    body = {
        "systemInstruction": {"parts": [{"text": SYSTEM_PROMPT}]},
        "contents": [{"role": "user", "parts": parts}],
        "generationConfig": {
            "temperature": 0.2,
            "responseMimeType": "application/json",
        },
    }

    last_problem = ""
    for model in models:
        url = (
            "https://generativelanguage.googleapis.com/v1beta/models/"
            f"{model}:generateContent"
        )
        try:
            resp = requests.post(
                url,
                headers={"x-goog-api-key": api_key, "Content-Type": "application/json"},
                json=body,
                timeout=110,
            )
        except requests.RequestException as error:
            last_problem = f"Could not reach Gemini: {error}"
            continue

        if resp.status_code == 200:
            candidates = resp.json().get("candidates", [])
            if not candidates:
                last_problem = "Gemini returned no answer (the photos may have been blocked)."
                continue
            texts = [
                part["text"]
                for part in candidates[0].get("content", {}).get("parts", [])
                if "text" in part and not part.get("thought")
            ]
            if texts:
                return "".join(texts)
            last_problem = "Gemini returned an empty answer."
            continue

        if resp.status_code == 429:
            last_problem = (
                "Free Gemini limit reached for now. Wait a minute and try again "
                "(the free tier also has a daily limit)."
            )
        elif resp.status_code in (400, 403) and "API key" in resp.text:
            raise RuntimeError(
                "Your GEMINI_API_KEY is not valid. Create a new one in Google AI Studio."
            )
        elif resp.status_code == 404:
            last_problem = f"Model '{model}' is not available for your key."
        else:
            last_problem = f"Gemini error {resp.status_code}: {resp.text[:200]}"

    raise RuntimeError(last_problem or "Gemini request failed.")


def _call_claude(api_key, image_b64_list):
    """Optional paid backup. Returns the model's text reply."""
    import anthropic  # only needed if you use this option

    client = anthropic.Anthropic(api_key=api_key)
    content = []
    for number, b64 in enumerate(image_b64_list, start=1):
        content.append({"type": "text", "text": f"Image {number}:"})
        content.append({
            "type": "image",
            "source": {"type": "base64", "media_type": "image/jpeg", "data": b64},
        })
    content.append({"type": "text", "text": "Analyze every image and return the JSON array."})

    response = client.messages.create(
        model=ANTHROPIC_MODEL,
        max_tokens=2000,
        system=SYSTEM_PROMPT,
        messages=[{"role": "user", "content": content}],
    )
    return "".join(b.text for b in response.content if b.type == "text")


def analyze_items(image_bytes_list):
    """
    image_bytes_list : list of raw image bytes (5-8 photos)
    returns          : list of cleaned item dicts, same order as the photos
    """
    gemini_key = os.getenv("GEMINI_API_KEY")
    claude_key = os.getenv("ANTHROPIC_API_KEY")

    if not gemini_key and not claude_key:
        raise RuntimeError(
            "No AI key found. Add GEMINI_API_KEY (free) to backend/.env"
        )

    image_b64_list = [_prepare_image(b) for b in image_bytes_list]

    if gemini_key:
        reply = _call_gemini(gemini_key, image_b64_list)
    else:
        reply = _call_claude(claude_key, image_b64_list)

    raw_items = _extract_json(reply)

    # map by image number so order mistakes cannot shuffle photos
    by_number = {}
    for raw in raw_items:
        try:
            by_number[int(raw.get("image"))] = raw
        except (TypeError, ValueError, AttributeError):
            continue

    items = []
    for number in range(1, len(image_bytes_list) + 1):
        raw = by_number.get(number)
        if raw is None:
            raw = {"is_clothing": False, "name": "Could not analyze"}
        items.append(_clean_item(raw, number - 1))
    return items


# ------------------------------------------------------------------
# STEP 2 : OUTFIT MATCHING (our own rules)
# ------------------------------------------------------------------
def _color_score(a, b):
    if a == "other" or b == "other":
        return 0
    a_neutral, b_neutral = a in NEUTRALS, b in NEUTRALS
    if a_neutral and b_neutral:
        return 2
    if a_neutral or b_neutral:
        return 3                      # neutral lets the bold colour stand out
    if a == b:
        return 1                      # monochrome
    pair = frozenset((a, b))
    if pair in GOOD_PAIRS:
        return 2
    if pair in CLASH_PAIRS:
        return -3
    return -1


def _pattern_score(a, b):
    if a != "solid" and b != "solid":
        return -3                     # two busy patterns fight each other
    return 1 if a == "solid" and b == "solid" else 0


def _occasion_score(a, b):
    if set(a) & set(b):
        return 2
    mix = {"formal", "sporty"}
    if (set(a) | set(b)) >= mix and not (set(a) & set(b)):
        return -4                     # formal + sporty never works
    return -1


def pair_score(x, y):
    return (
        _color_score(x["color"], y["color"])
        + _pattern_score(x["pattern"], y["pattern"])
        + _occasion_score(x["occasions"], y["occasions"])
    )


def _outfit_score(items):
    scores = [
        pair_score(items[i], items[j])
        for i in range(len(items))
        for j in range(i + 1, len(items))
    ]
    if not scores:
        return 60
    average = sum(scores) / len(scores)
    return int(max(30, min(98, round(30 + average * 12))))


def _best_extra(core, candidates, minimum_average=1.5):
    """Pick the candidate that fits the core items best (or None)."""
    best, best_avg = None, minimum_average
    outfit_occasions = set()
    for c in core:
        outfit_occasions |= set(c["occasions"])
    for candidate in candidates:
        # a jacket / accessory must suit at least one occasion of the outfit
        # (so a formal blazer is not thrown over a casual tee)
        if not (set(candidate["occasions"]) & outfit_occasions):
            continue
        average = sum(pair_score(candidate, c) for c in core) / len(core)
        if average >= best_avg:
            best, best_avg = candidate, average
    return best


def _best_shoe(core, shoes):
    best, best_avg = None, -999
    for shoe in shoes:
        average = sum(pair_score(shoe, c) for c in core) / len(core)
        if average > best_avg:
            best, best_avg = shoe, average
    return best


def _explain(items):
    core = items[:2] if items[0]["category"] != "one_piece" else items[:1]
    reasons = []

    if len(core) == 2:
        a, b = core
        if a["color"] in NEUTRALS and b["color"] in NEUTRALS:
            reasons.append(
                f"{a['name']} and {b['name'].lower()} are both neutral shades, "
                "so the look stays clean and easy to wear."
            )
        elif a["color"] in NEUTRALS or b["color"] in NEUTRALS:
            neutral, bold = (a, b) if a["color"] in NEUTRALS else (b, a)
            reasons.append(
                f"{neutral['name']} is a neutral piece, "
                f"so {bold['name'].lower()} stands out."
            )
        elif a["color"] == b["color"]:
            reasons.append(
                f"Both pieces are {a['color']}, which gives a matching monochrome look."
            )
        else:
            reasons.append(
                f"{a['color'].title()} and {b['color']} are a pairing that works well together."
            )
    else:
        reasons.append(f"The {items[0]['name'].lower()} works as a complete outfit on its own.")

    shared = set(items[0]["occasions"])
    for item in items[1:]:
        shared &= set(item["occasions"])
    if shared:
        reasons.append(f"Every piece suits a {sorted(shared)[0]} occasion.")

    if len(items) > len(core):
        extras = [i["name"].lower() for i in items[len(core):]]
        reasons.append("Finished with " + " and ".join(extras) + ".")
    return " ".join(reasons)


def _outfit_occasion(items):
    shared = set(items[0]["occasions"])
    for item in items[1:]:
        shared &= set(item["occasions"])
    if shared:
        return sorted(shared)[0]
    return items[0]["occasions"][0]


def build_outfits(items, max_outfits=6):
    """
    items   : analyzed items (only is_clothing == True are used)
    returns : (outfits, warnings)
    """
    usable = [i for i in items if i["is_clothing"]]
    by_cat = {c: [i for i in usable if i["category"] == c] for c in CATEGORIES}

    tops, bottoms = by_cat["top"], by_cat["bottom"]
    one_pieces = by_cat["one_piece"]
    outerwear, shoes, accessories = (
        by_cat["outerwear"], by_cat["footwear"], by_cat["accessory"]
    )

    warnings = []
    if not one_pieces and not (tops and bottoms):
        missing = []
        if not tops:
            missing.append("a top (shirt / t-shirt / kurti)")
        if not bottoms:
            missing.append("a bottom (jeans / trousers / skirt)")
        warnings.append(
            "To build outfits you need at least one top and one bottom "
            "(or a dress / one-piece). Please add " + " and ".join(missing) + "."
        )
        return [], warnings

    cores = [[t, b] for t in tops for b in bottoms] + [[o] for o in one_pieces]

    candidates = []
    for core in cores:
        outfit = list(core)
        shoe = _best_shoe(core, shoes) if shoes else None
        if shoe:
            outfit.append(shoe)
        layer = _best_extra(outfit, outerwear) if outerwear else None
        if layer:
            outfit.append(layer)
        extra = _best_extra(outfit, accessories) if accessories else None
        if extra:
            outfit.append(extra)
        candidates.append({"items": outfit, "core": core, "score": _outfit_score(outfit)})

    if not shoes:
        warnings.append("No footwear was uploaded, so shoes are not part of these outfits.")

    # pick the best outfits but avoid showing the same piece again and again
    chosen, usage = [], {}
    pool = candidates[:]
    while pool and len(chosen) < max_outfits:
        def adjusted(c):
            return c["score"] - 12 * sum(usage.get(i["index"], 0) for i in c["core"])
        best = max(pool, key=adjusted)
        pool.remove(best)
        chosen.append(best)
        for piece in best["core"]:
            usage[piece["index"]] = usage.get(piece["index"], 0) + 1

    chosen.sort(key=lambda c: c["score"], reverse=True)

    outfits = []
    for number, c in enumerate(chosen, start=1):
        outfits.append({
            "id": number,
            "title": f"Outfit {number}",
            "occasion": _outfit_occasion(c["items"]),
            "match_score": c["score"],
            "reason": _explain(c["items"]),
            "item_indexes": [i["index"] for i in c["items"]],
        })
    return outfits, warnings
