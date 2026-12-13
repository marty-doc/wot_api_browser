# account_helpers.rare_achievements runtime API

- Module: account_helpers.rare_achievements
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:37:07Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### account_helpers.rare_achievements

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "LOG_CURRENT_EXCEPTION", 
    "LOG_ERROR", 
    "ResMgr", 
    "absolute_import", 
    "functools", 
    "getRareAchievementImage", 
    "getRareAchievementImageBig", 
    "getRareAchievementImageUrl", 
    "getRareAchievementText"
  ]
}

### account_helpers.rare_achievements.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_helpers.rare_achievements.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_helpers.rare_achievements.getRareAchievementImage

- Kind: function
- Signature: (achievementId, onImageLoadedCallback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_helpers.rare_achievements.getRareAchievementImageBig

- Kind: function
- Signature: (achievementId, onImageLoadedCallback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_helpers.rare_achievements.getRareAchievementImageUrl

- Kind: function
- Signature: (urlName, achievementId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_helpers.rare_achievements.getRareAchievementText

- Kind: function
- Signature: (lang, achievementId, onTextLoadedCallback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- account_helpers.rare_achievements — IMPORTS → ResMgr (Runtime module namespace reference)
- account_helpers.rare_achievements — IMPORTS → functools (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:07Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 2 relationships.
