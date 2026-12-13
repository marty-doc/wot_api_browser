# grinch.gui.prebattle_hints.random_prb_hints runtime API

- Module: grinch.gui.prebattle_hints.random_prb_hints
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:18:41Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### grinch.gui.prebattle_hints.random_prb_hints

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "GrinchPrbRandomHintManager", 
    "R", 
    "_createHtmlTextWithDescr", 
    "_makeImgPath", 
    "absolute_import", 
    "backport", 
    "makeHtmlString", 
    "random"
  ]
}

### grinch.gui.prebattle_hints.random_prb_hints.GrinchPrbRandomHintManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_fillPrbHintTexts", 
    "_fillPrbImgs", 
    "getHintImagePath", 
    "getHintText", 
    "incrementIndexes"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.prebattle_hints.random_prb_hints.GrinchPrbRandomHintManager._fillPrbHintTexts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prebattle_hints.random_prb_hints.GrinchPrbRandomHintManager"
}

### grinch.gui.prebattle_hints.random_prb_hints.GrinchPrbRandomHintManager._fillPrbImgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prebattle_hints.random_prb_hints.GrinchPrbRandomHintManager"
}

### grinch.gui.prebattle_hints.random_prb_hints.GrinchPrbRandomHintManager.getHintImagePath

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prebattle_hints.random_prb_hints.GrinchPrbRandomHintManager"
}

### grinch.gui.prebattle_hints.random_prb_hints.GrinchPrbRandomHintManager.getHintText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prebattle_hints.random_prb_hints.GrinchPrbRandomHintManager"
}

### grinch.gui.prebattle_hints.random_prb_hints.GrinchPrbRandomHintManager.incrementIndexes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prebattle_hints.random_prb_hints.GrinchPrbRandomHintManager"
}

### grinch.gui.prebattle_hints.random_prb_hints._createHtmlTextWithDescr

- Kind: function
- Signature: (title, descrTxt)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### grinch.gui.prebattle_hints.random_prb_hints._makeImgPath

- Kind: function
- Signature: (index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### grinch.gui.prebattle_hints.random_prb_hints.makeHtmlString

- Kind: function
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

- grinch.gui.prebattle_hints.random_prb_hints.GrinchPrbRandomHintManager — DECLARES_METHOD → grinch.gui.prebattle_hints.random_prb_hints.GrinchPrbRandomHintManager._fillPrbHintTexts (Runtime class dictionary)
- grinch.gui.prebattle_hints.random_prb_hints.GrinchPrbRandomHintManager — DECLARES_METHOD → grinch.gui.prebattle_hints.random_prb_hints.GrinchPrbRandomHintManager._fillPrbImgs (Runtime class dictionary)
- grinch.gui.prebattle_hints.random_prb_hints.GrinchPrbRandomHintManager — DECLARES_METHOD → grinch.gui.prebattle_hints.random_prb_hints.GrinchPrbRandomHintManager.getHintImagePath (Runtime class dictionary)
- grinch.gui.prebattle_hints.random_prb_hints.GrinchPrbRandomHintManager — DECLARES_METHOD → grinch.gui.prebattle_hints.random_prb_hints.GrinchPrbRandomHintManager.getHintText (Runtime class dictionary)
- grinch.gui.prebattle_hints.random_prb_hints.GrinchPrbRandomHintManager — DECLARES_METHOD → grinch.gui.prebattle_hints.random_prb_hints.GrinchPrbRandomHintManager.incrementIndexes (Runtime class dictionary)
- grinch.gui.prebattle_hints.random_prb_hints.GrinchPrbRandomHintManager — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.prebattle_hints.random_prb_hints — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- grinch.gui.prebattle_hints.random_prb_hints — IMPORTS → random (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:42:10Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 8 relationships.
