# gui.prb_control.entities.base.squad.ctx runtime API

- Module: gui.prb_control.entities.base.squad.ctx
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:47Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### gui.prb_control.entities.base.squad.ctx

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "PREBATTLE_TYPE", 
    "ReprInjector", 
    "SquadSettingsCtx", 
    "UnitRequestCtx", 
    "prb_settings"
  ]
}

### gui.prb_control.entities.base.squad.ctx.PREBATTLE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "CLUBS", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANY", 
    "CREATE_EX_FROM_SERVER", 
    "CREATE_EX_FROM_WEB", 
    "CREATE_FROM_CLIENT", 
    "CREATE_FROM_WEB", 
    "EPIC", 
    "EPIC_PREBATTLES", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXTERNAL_PREBATTLES", 
    "E_SPORT_COMMON", 
    "FALLOUT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "JOIN_EX", 
    "LAST_STAND", 
    "LEGACY_PREBATTLES", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NONE", 
    "RANGE", 
    "REMOVED", 
    "RTS", 
    "RTS_PREBATTLES", 
    "RTS_TRAINING", 
    "SQUAD", 
    "SQUAD_PREBATTLES", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "TOURNAMENT", 
    "TRAINING", 
    "TRAININGS", 
    "TRAINING_COMP7", 
    "TRANSFER_PREBATTLES", 
    "UNIT", 
    "UNIT_MGR_PREBATTLES"
  ], 
  "bases": []
}

### gui.prb_control.entities.base.squad.ctx.ReprInjector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "simple", 
    "withParent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.entities.base.squad.ctx.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.ctx.ReprInjector"
}

### gui.prb_control.entities.base.squad.ctx.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.ctx.ReprInjector"
}

### gui.prb_control.entities.base.squad.ctx.SquadSettingsCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_SquadSettingsCtx__accountsToInvite", 
    "getAccountsToInvite", 
    "getID", 
    "getRequestType"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

### gui.prb_control.entities.base.squad.ctx.SquadSettingsCtx.getAccountsToInvite

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.ctx.SquadSettingsCtx"
}

### gui.prb_control.entities.base.squad.ctx.SquadSettingsCtx.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.ctx.SquadSettingsCtx"
}

### gui.prb_control.entities.base.squad.ctx.SquadSettingsCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.ctx.SquadSettingsCtx"
}

### gui.prb_control.entities.base.squad.ctx.UnitRequestCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "getCooldown", 
    "getID"
  ], 
  "bases": [
    "gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx"
  ]
}

### gui.prb_control.entities.base.squad.ctx.UnitRequestCtx.getCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.ctx.UnitRequestCtx"
}

### gui.prb_control.entities.base.squad.ctx.UnitRequestCtx.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.ctx.UnitRequestCtx"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.prb_control.entities.base.squad.ctx.ReprInjector — DECLARES_METHOD → gui.prb_control.entities.base.squad.ctx.ReprInjector.simple (Runtime class dictionary)
- gui.prb_control.entities.base.squad.ctx.ReprInjector — DECLARES_METHOD → gui.prb_control.entities.base.squad.ctx.ReprInjector.withParent (Runtime class dictionary)
- gui.prb_control.entities.base.squad.ctx.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.squad.ctx.SquadSettingsCtx — DECLARES_METHOD → gui.prb_control.entities.base.squad.ctx.SquadSettingsCtx.getAccountsToInvite (Runtime class dictionary)
- gui.prb_control.entities.base.squad.ctx.SquadSettingsCtx — DECLARES_METHOD → gui.prb_control.entities.base.squad.ctx.SquadSettingsCtx.getID (Runtime class dictionary)
- gui.prb_control.entities.base.squad.ctx.SquadSettingsCtx — DECLARES_METHOD → gui.prb_control.entities.base.squad.ctx.SquadSettingsCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.base.squad.ctx.SquadSettingsCtx — INHERITS → gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.squad.ctx.UnitRequestCtx — DECLARES_METHOD → gui.prb_control.entities.base.squad.ctx.UnitRequestCtx.getCooldown (Runtime class dictionary)
- gui.prb_control.entities.base.squad.ctx.UnitRequestCtx — DECLARES_METHOD → gui.prb_control.entities.base.squad.ctx.UnitRequestCtx.getID (Runtime class dictionary)
- gui.prb_control.entities.base.squad.ctx.UnitRequestCtx — INHERITS → gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.squad.ctx — IMPORTS → gui.prb_control.settings (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:47Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 11 relationships.
