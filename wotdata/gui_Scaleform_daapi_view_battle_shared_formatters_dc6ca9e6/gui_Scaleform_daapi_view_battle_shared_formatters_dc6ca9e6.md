# gui.Scaleform.daapi.view.battle.shared.formatters runtime API

- Module: gui.Scaleform.daapi.view.battle.shared.formatters
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:26:20Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.battle.shared.formatters

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "LOG_ERROR", 
    "LOG_WARNING", 
    "absolute_import", 
    "division", 
    "formatHealthProgress", 
    "getHealthPercent", 
    "math", 
    "normalizeHealth", 
    "normalizeHealthPercent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.formatters.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.formatters.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.formatters.formatHealthProgress

- Kind: function
- Signature: (health, maxHealth)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.formatters.getHealthPercent

- Kind: function
- Signature: (health, maxHealth)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.formatters.normalizeHealth

- Kind: function
- Signature: (health)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.formatters.normalizeHealthPercent

- Kind: function
- Signature: (health, maxHealth)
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

- gui.Scaleform.daapi.view.battle.shared.formatters — IMPORTS → math (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:26:20Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 1 relationships.
