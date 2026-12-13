# grinch_common.items.artefacts runtime API

- Module: grinch_common.items.artefacts
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:18:50Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### grinch_common.items.artefacts

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "AbilityTooltipConfigReader", 
    "GrinchAimingVisualScriptEquipment", 
    "GrinchVisualScriptEquipment", 
    "_xml", 
    "absolute_import", 
    "artefacts", 
    "component_constants"
  ]
}

### grinch_common.items.artefacts.AbilityTooltipConfigReader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_TOOLTIP_CONFIG_SLOTS", 
    "initTooltipsInformation", 
    "readTooltipsConfig"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.items.artefacts.AbilityTooltipConfigReader.initTooltipsInformation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.items.artefacts.AbilityTooltipConfigReader"
}

### grinch_common.items.artefacts.AbilityTooltipConfigReader.readTooltipsConfig

- Kind: method
- Signature: (self, xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.items.artefacts.AbilityTooltipConfigReader"
}

### grinch_common.items.artefacts.GrinchAimingVisualScriptEquipment

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_readConfig"
  ], 
  "bases": [
    "items.artefacts.VisualScriptEquipment", 
    "items.artefacts.AreaMarkerConfigReader", 
    "items.artefacts.ArcadeEquipmentConfigReader", 
    "grinch_common.items.artefacts.AbilityTooltipConfigReader"
  ]
}

### grinch_common.items.artefacts.GrinchAimingVisualScriptEquipment._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.items.artefacts.GrinchAimingVisualScriptEquipment"
}

### grinch_common.items.artefacts.GrinchVisualScriptEquipment

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_readConfig", 
    "debuffDuration", 
    "duration", 
    "radius"
  ], 
  "bases": [
    "items.artefacts.VisualScriptEquipment", 
    "grinch_common.items.artefacts.AbilityTooltipConfigReader"
  ]
}

### grinch_common.items.artefacts.GrinchVisualScriptEquipment._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.items.artefacts.GrinchVisualScriptEquipment"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- grinch_common.items.artefacts.AbilityTooltipConfigReader — DECLARES_METHOD → grinch_common.items.artefacts.AbilityTooltipConfigReader.initTooltipsInformation (Runtime class dictionary)
- grinch_common.items.artefacts.AbilityTooltipConfigReader — DECLARES_METHOD → grinch_common.items.artefacts.AbilityTooltipConfigReader.readTooltipsConfig (Runtime class dictionary)
- grinch_common.items.artefacts.AbilityTooltipConfigReader — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.items.artefacts.GrinchAimingVisualScriptEquipment — DECLARES_METHOD → grinch_common.items.artefacts.GrinchAimingVisualScriptEquipment._readConfig (Runtime class dictionary)
- grinch_common.items.artefacts.GrinchAimingVisualScriptEquipment — INHERITS → grinch_common.items.artefacts.AbilityTooltipConfigReader (Runtime class __bases__)
- grinch_common.items.artefacts.GrinchAimingVisualScriptEquipment — INHERITS → items.artefacts.ArcadeEquipmentConfigReader (Runtime class __bases__)
- grinch_common.items.artefacts.GrinchAimingVisualScriptEquipment — INHERITS → items.artefacts.AreaMarkerConfigReader (Runtime class __bases__)
- grinch_common.items.artefacts.GrinchAimingVisualScriptEquipment — INHERITS → items.artefacts.VisualScriptEquipment (Runtime class __bases__)
- grinch_common.items.artefacts.GrinchVisualScriptEquipment — DECLARES_METHOD → grinch_common.items.artefacts.GrinchVisualScriptEquipment._readConfig (Runtime class dictionary)
- grinch_common.items.artefacts.GrinchVisualScriptEquipment — INHERITS → grinch_common.items.artefacts.AbilityTooltipConfigReader (Runtime class __bases__)
- grinch_common.items.artefacts.GrinchVisualScriptEquipment — INHERITS → items.artefacts.VisualScriptEquipment (Runtime class __bases__)
- grinch_common.items.artefacts — IMPORTS → items._xml (Runtime module namespace reference)
- grinch_common.items.artefacts — IMPORTS → items.artefacts (Runtime module namespace reference)
- grinch_common.items.artefacts — IMPORTS → items.components.component_constants (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:42:18Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 14 relationships.
