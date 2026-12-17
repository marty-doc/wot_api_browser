# arena_component_system.epic_random_battle_component_assembler runtime API

- Module: arena_component_system.epic_random_battle_component_assembler
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:47:24Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### arena_component_system.epic_random_battle_component_assembler

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ClientArenaComponentAssembler", 
    "EpicRandomBattleComponentAssembler", 
    "absolute_import", 
    "getPlayerTypeSpecificComponentsForEpicRandom"
  ]
}

### arena_component_system.epic_random_battle_component_assembler.ClientArenaComponentAssembler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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

### arena_component_system.epic_random_battle_component_assembler.ClientArenaComponentAssembler._addArenaComponent

- Kind: method
- Signature: (componentSystem, name, componentClass)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.epic_random_battle_component_assembler.ClientArenaComponentAssembler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "componentSystem", 
      "name", 
      "componentClass"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/client_arena_component_assembler.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.epic_random_battle_component_assembler.ClientArenaComponentAssembler._addArenaComponents

- Kind: method
- Signature: (componentSystem, componentsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.epic_random_battle_component_assembler.ClientArenaComponentAssembler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "componentSystem", 
      "componentsList"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/client_arena_component_assembler.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.epic_random_battle_component_assembler.ClientArenaComponentAssembler._assembleBonusCapsComponents

- Kind: method
- Signature: (componentSystem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.epic_random_battle_component_assembler.ClientArenaComponentAssembler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "componentSystem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/client_arena_component_assembler.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.epic_random_battle_component_assembler.ClientArenaComponentAssembler.assembleComponents

- Kind: method
- Signature: (componentSystem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.epic_random_battle_component_assembler.ClientArenaComponentAssembler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "componentSystem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/client_arena_component_assembler.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.epic_random_battle_component_assembler.ClientArenaComponentAssembler.disassembleComponents

- Kind: method
- Signature: (componentSystem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.epic_random_battle_component_assembler.ClientArenaComponentAssembler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "componentSystem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/client_arena_component_assembler.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.epic_random_battle_component_assembler.EpicRandomBattleComponentAssembler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "assembleComponents", 
    "disassembleComponents"
  ], 
  "bases": [
    "arena_component_system.client_arena_component_assembler.ClientArenaComponentAssembler"
  ]
}

### arena_component_system.epic_random_battle_component_assembler.EpicRandomBattleComponentAssembler.assembleComponents

- Kind: method
- Signature: (componentSystem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.epic_random_battle_component_assembler.EpicRandomBattleComponentAssembler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "componentSystem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/epic_random_battle_component_assembler.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.epic_random_battle_component_assembler.EpicRandomBattleComponentAssembler.disassembleComponents

- Kind: method
- Signature: (componentSystem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.epic_random_battle_component_assembler.EpicRandomBattleComponentAssembler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "componentSystem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/epic_random_battle_component_assembler.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.epic_random_battle_component_assembler.getPlayerTypeSpecificComponentsForEpicRandom

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/player_type_specific_components.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- arena_component_system.epic_random_battle_component_assembler.ClientArenaComponentAssembler — DECLARES_METHOD → arena_component_system.epic_random_battle_component_assembler.ClientArenaComponentAssembler._addArenaComponent (Runtime class dictionary)
- arena_component_system.epic_random_battle_component_assembler.ClientArenaComponentAssembler — DECLARES_METHOD → arena_component_system.epic_random_battle_component_assembler.ClientArenaComponentAssembler._addArenaComponents (Runtime class dictionary)
- arena_component_system.epic_random_battle_component_assembler.ClientArenaComponentAssembler — DECLARES_METHOD → arena_component_system.epic_random_battle_component_assembler.ClientArenaComponentAssembler._assembleBonusCapsComponents (Runtime class dictionary)
- arena_component_system.epic_random_battle_component_assembler.ClientArenaComponentAssembler — DECLARES_METHOD → arena_component_system.epic_random_battle_component_assembler.ClientArenaComponentAssembler.assembleComponents (Runtime class dictionary)
- arena_component_system.epic_random_battle_component_assembler.ClientArenaComponentAssembler — DECLARES_METHOD → arena_component_system.epic_random_battle_component_assembler.ClientArenaComponentAssembler.disassembleComponents (Runtime class dictionary)
- arena_component_system.epic_random_battle_component_assembler.ClientArenaComponentAssembler — INHERITS → __builtin__.object (Runtime class __bases__)
- arena_component_system.epic_random_battle_component_assembler.EpicRandomBattleComponentAssembler — DECLARES_METHOD → arena_component_system.epic_random_battle_component_assembler.EpicRandomBattleComponentAssembler.assembleComponents (Runtime class dictionary)
- arena_component_system.epic_random_battle_component_assembler.EpicRandomBattleComponentAssembler — DECLARES_METHOD → arena_component_system.epic_random_battle_component_assembler.EpicRandomBattleComponentAssembler.disassembleComponents (Runtime class dictionary)
- arena_component_system.epic_random_battle_component_assembler.EpicRandomBattleComponentAssembler — INHERITS → arena_component_system.client_arena_component_assembler.ClientArenaComponentAssembler (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:47:24Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 9 relationships.
