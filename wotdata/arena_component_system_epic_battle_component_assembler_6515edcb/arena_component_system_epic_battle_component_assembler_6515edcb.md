# arena_component_system.epic_battle_component_assembler runtime API

- Module: arena_component_system.epic_battle_component_assembler
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:37:28Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### arena_component_system.epic_battle_component_assembler

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ClientArenaComponentAssembler", 
    "EpicBattleComponentAssembler", 
    "absolute_import", 
    "getPlayerTypeSpecificComponentsForEpicBattle"
  ]
}

### arena_component_system.epic_battle_component_assembler.ClientArenaComponentAssembler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_addArenaComponent", 
    "_addArenaComponents", 
    "_assembleBonusCapsComponents", 
    "assembleComponents", 
    "disassembleComponents"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### arena_component_system.epic_battle_component_assembler.ClientArenaComponentAssembler._addArenaComponent

- Kind: method
- Signature: (componentSystem, name, componentClass)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.epic_battle_component_assembler.ClientArenaComponentAssembler"
}

### arena_component_system.epic_battle_component_assembler.ClientArenaComponentAssembler._addArenaComponents

- Kind: method
- Signature: (componentSystem, componentsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.epic_battle_component_assembler.ClientArenaComponentAssembler"
}

### arena_component_system.epic_battle_component_assembler.ClientArenaComponentAssembler._assembleBonusCapsComponents

- Kind: method
- Signature: (componentSystem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.epic_battle_component_assembler.ClientArenaComponentAssembler"
}

### arena_component_system.epic_battle_component_assembler.ClientArenaComponentAssembler.assembleComponents

- Kind: method
- Signature: (componentSystem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.epic_battle_component_assembler.ClientArenaComponentAssembler"
}

### arena_component_system.epic_battle_component_assembler.ClientArenaComponentAssembler.disassembleComponents

- Kind: method
- Signature: (componentSystem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.epic_battle_component_assembler.ClientArenaComponentAssembler"
}

### arena_component_system.epic_battle_component_assembler.EpicBattleComponentAssembler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "assembleComponents", 
    "disassembleComponents"
  ], 
  "bases": [
    "arena_component_system.client_arena_component_assembler.ClientArenaComponentAssembler"
  ]
}

### arena_component_system.epic_battle_component_assembler.EpicBattleComponentAssembler.assembleComponents

- Kind: method
- Signature: (componentSystem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.epic_battle_component_assembler.EpicBattleComponentAssembler"
}

### arena_component_system.epic_battle_component_assembler.EpicBattleComponentAssembler.disassembleComponents

- Kind: method
- Signature: (componentSystem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.epic_battle_component_assembler.EpicBattleComponentAssembler"
}

### arena_component_system.epic_battle_component_assembler.getPlayerTypeSpecificComponentsForEpicBattle

- Kind: function
- Signature: ()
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

- arena_component_system.epic_battle_component_assembler.ClientArenaComponentAssembler — DECLARES_METHOD → arena_component_system.epic_battle_component_assembler.ClientArenaComponentAssembler._addArenaComponent (Runtime class dictionary)
- arena_component_system.epic_battle_component_assembler.ClientArenaComponentAssembler — DECLARES_METHOD → arena_component_system.epic_battle_component_assembler.ClientArenaComponentAssembler._addArenaComponents (Runtime class dictionary)
- arena_component_system.epic_battle_component_assembler.ClientArenaComponentAssembler — DECLARES_METHOD → arena_component_system.epic_battle_component_assembler.ClientArenaComponentAssembler._assembleBonusCapsComponents (Runtime class dictionary)
- arena_component_system.epic_battle_component_assembler.ClientArenaComponentAssembler — DECLARES_METHOD → arena_component_system.epic_battle_component_assembler.ClientArenaComponentAssembler.assembleComponents (Runtime class dictionary)
- arena_component_system.epic_battle_component_assembler.ClientArenaComponentAssembler — DECLARES_METHOD → arena_component_system.epic_battle_component_assembler.ClientArenaComponentAssembler.disassembleComponents (Runtime class dictionary)
- arena_component_system.epic_battle_component_assembler.ClientArenaComponentAssembler — INHERITS → __builtin__.object (Runtime class __bases__)
- arena_component_system.epic_battle_component_assembler.EpicBattleComponentAssembler — DECLARES_METHOD → arena_component_system.epic_battle_component_assembler.EpicBattleComponentAssembler.assembleComponents (Runtime class dictionary)
- arena_component_system.epic_battle_component_assembler.EpicBattleComponentAssembler — DECLARES_METHOD → arena_component_system.epic_battle_component_assembler.EpicBattleComponentAssembler.disassembleComponents (Runtime class dictionary)
- arena_component_system.epic_battle_component_assembler.EpicBattleComponentAssembler — INHERITS → arena_component_system.client_arena_component_assembler.ClientArenaComponentAssembler (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:28Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 9 relationships.
