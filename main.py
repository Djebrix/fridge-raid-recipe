import os

TEXT = """Fridge-Raid Crispy Oat-Egg Smash
The 10-minute breakfast for the morning your fridge is nearly empty — and somehow better for it.

Serves 1 • 10 minutes • 1 pan • ~25g protein

Ingredients
- 2 eggs
- 40g rolled oats
- 4 tbsp Greek yogurt
- 1 handful (80g) frozen peas and sweetcorn
- 1 slice bread
- 1 tsp oil or butter
- Salt, pepper, 1/2 tsp smoked paprika, hot sauce

Steps
1. Beat the eggs with the oats, 3 tbsp yogurt, paprika, salt and pepper; rest 2 minutes so the oats soften.
2. Heat the oil in a pan on medium, tip in the frozen veg and fry 2 minutes until it hisses, thaws, and dries out — wet veg kills the crisp.
3. Pour in the egg-oat mix, swirl once, cook 3 minutes until the edges crisp and the middle just sets.
4. The twist: toast the bread, crush it into crumbs, and scatter over the top — student croutons.
5. Dollop the last tbsp of yogurt and hot sauce on top, then eat straight from the pan."""


def main():
    # Competition gate: entry text must be 1-1000 chars; fail loudly instead of writing an invalid entry.
    stripped = TEXT.strip()
    if not stripped:
        raise ValueError("entry text is empty")
    if len(stripped) > 1000:
        raise ValueError(f"entry text is {len(stripped)} chars, over the 1000-char limit")
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
