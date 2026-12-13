# gui.impl.lobby.common.view_helpers runtime API

- Module: gui.impl.lobby.common.view_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:55:22Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### gui.impl.lobby.common.view_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_logger", 
    "_packBonusTooltip", 
    "absolute_import", 
    "getDefaultBonusPacker", 
    "logging", 
    "packBonusModelAndTooltipData", 
    "processAttachmentsSetTokens", 
    "typing"
  ]
}

### gui.impl.lobby.common.view_helpers._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.impl.lobby.common.view_helpers._packBonusTooltip

- Kind: function
- Signature: (bonusModel, bonusIndex, bonusTooltipList, bonusContentIdList, tooltipData, tooltipIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.common.view_helpers.getDefaultBonusPacker

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.common.view_helpers.packBonusModelAndTooltipData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.common.view_helpers.processAttachmentsSetTokens

- Kind: function
- Signature: (bonuses, showAttachmentsSets)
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

- gui.impl.lobby.common.view_helpers — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.common.view_helpers — IMPORTS → logging (Runtime module namespace reference)
- gui.impl.lobby.common.view_helpers — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:55:22Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 3 relationships.
