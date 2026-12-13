# visual_script.pve_battle_hud_blocks runtime API

- Module: visual_script.pve_battle_hud_blocks
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:57Z
- Symbols: 14
- Resources: 0

## Runtime symbols

### visual_script.pve_battle_hud_blocks

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "Meta", 
    "PVEBattleHUDMeta", 
    "absolute_import"
  ]
}

### visual_script.pve_battle_hud_blocks.Meta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "blockAspects", 
    "blockCategory", 
    "blockColor", 
    "blockIcon", 
    "blockModule", 
    "blockName", 
    "initParams", 
    "mode"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script.pve_battle_hud_blocks.Meta.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.pve_battle_hud_blocks.Meta"
}

### visual_script.pve_battle_hud_blocks.Meta.blockCategory

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.pve_battle_hud_blocks.Meta"
}

### visual_script.pve_battle_hud_blocks.Meta.blockColor

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.pve_battle_hud_blocks.Meta"
}

### visual_script.pve_battle_hud_blocks.Meta.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.pve_battle_hud_blocks.Meta"
}

### visual_script.pve_battle_hud_blocks.Meta.blockModule

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.pve_battle_hud_blocks.Meta"
}

### visual_script.pve_battle_hud_blocks.Meta.blockName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.pve_battle_hud_blocks.Meta"
}

### visual_script.pve_battle_hud_blocks.Meta.initParams

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.pve_battle_hud_blocks.Meta"
}

### visual_script.pve_battle_hud_blocks.Meta.mode

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.pve_battle_hud_blocks.Meta"
}

### visual_script.pve_battle_hud_blocks.PVEBattleHUDMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "blockCategory", 
    "blockColor", 
    "blockIcon"
  ], 
  "bases": [
    "visual_script.block.Meta"
  ]
}

### visual_script.pve_battle_hud_blocks.PVEBattleHUDMeta.blockCategory

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.pve_battle_hud_blocks.PVEBattleHUDMeta"
}

### visual_script.pve_battle_hud_blocks.PVEBattleHUDMeta.blockColor

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.pve_battle_hud_blocks.PVEBattleHUDMeta"
}

### visual_script.pve_battle_hud_blocks.PVEBattleHUDMeta.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.pve_battle_hud_blocks.PVEBattleHUDMeta"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- visual_script.pve_battle_hud_blocks.Meta — DECLARES_METHOD → visual_script.pve_battle_hud_blocks.Meta.blockAspects (Runtime class dictionary)
- visual_script.pve_battle_hud_blocks.Meta — DECLARES_METHOD → visual_script.pve_battle_hud_blocks.Meta.blockCategory (Runtime class dictionary)
- visual_script.pve_battle_hud_blocks.Meta — DECLARES_METHOD → visual_script.pve_battle_hud_blocks.Meta.blockColor (Runtime class dictionary)
- visual_script.pve_battle_hud_blocks.Meta — DECLARES_METHOD → visual_script.pve_battle_hud_blocks.Meta.blockIcon (Runtime class dictionary)
- visual_script.pve_battle_hud_blocks.Meta — DECLARES_METHOD → visual_script.pve_battle_hud_blocks.Meta.blockModule (Runtime class dictionary)
- visual_script.pve_battle_hud_blocks.Meta — DECLARES_METHOD → visual_script.pve_battle_hud_blocks.Meta.blockName (Runtime class dictionary)
- visual_script.pve_battle_hud_blocks.Meta — DECLARES_METHOD → visual_script.pve_battle_hud_blocks.Meta.initParams (Runtime class dictionary)
- visual_script.pve_battle_hud_blocks.Meta — DECLARES_METHOD → visual_script.pve_battle_hud_blocks.Meta.mode (Runtime class dictionary)
- visual_script.pve_battle_hud_blocks.Meta — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.pve_battle_hud_blocks.PVEBattleHUDMeta — DECLARES_METHOD → visual_script.pve_battle_hud_blocks.PVEBattleHUDMeta.blockCategory (Runtime class dictionary)
- visual_script.pve_battle_hud_blocks.PVEBattleHUDMeta — DECLARES_METHOD → visual_script.pve_battle_hud_blocks.PVEBattleHUDMeta.blockColor (Runtime class dictionary)
- visual_script.pve_battle_hud_blocks.PVEBattleHUDMeta — DECLARES_METHOD → visual_script.pve_battle_hud_blocks.PVEBattleHUDMeta.blockIcon (Runtime class dictionary)
- visual_script.pve_battle_hud_blocks.PVEBattleHUDMeta — INHERITS → visual_script.block.Meta (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:57Z | runtime_introspection | Read-only REPL inventory: 14 symbols and 13 relationships.
