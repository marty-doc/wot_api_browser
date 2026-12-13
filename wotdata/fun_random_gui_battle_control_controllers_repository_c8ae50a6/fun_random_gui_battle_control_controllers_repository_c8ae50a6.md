# fun_random.gui.battle_control.controllers.repository runtime API

- Module: fun_random.gui.battle_control.controllers.repository
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:17:48Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### fun_random.gui.battle_control.controllers.repository

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ClassicControllersRepository", 
    "FunRandomControllerRepository", 
    "absolute_import", 
    "createFunRandomBattleSoundsController"
  ]
}

### fun_random.gui.battle_control.controllers.repository.ClassicControllersRepository

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getAppearanceCacheController", 
    "create"
  ], 
  "bases": [
    "gui.battle_control.controllers.repositories.ControllersRepositoryByBonuses"
  ]
}

### fun_random.gui.battle_control.controllers.repository.ClassicControllersRepository._getAppearanceCacheController

- Kind: method
- Signature: (setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_control.controllers.repository.ClassicControllersRepository"
}

### fun_random.gui.battle_control.controllers.repository.ClassicControllersRepository.create

- Kind: method
- Signature: (cls, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_control.controllers.repository.ClassicControllersRepository"
}

### fun_random.gui.battle_control.controllers.repository.FunRandomControllerRepository

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "create"
  ], 
  "bases": [
    "gui.battle_control.controllers.repositories.ClassicControllersRepository"
  ]
}

### fun_random.gui.battle_control.controllers.repository.FunRandomControllerRepository.create

- Kind: method
- Signature: (cls, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_control.controllers.repository.FunRandomControllerRepository"
}

### fun_random.gui.battle_control.controllers.repository.createFunRandomBattleSoundsController

- Kind: function
- Signature: (setup)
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

- fun_random.gui.battle_control.controllers.repository.ClassicControllersRepository — DECLARES_METHOD → fun_random.gui.battle_control.controllers.repository.ClassicControllersRepository._getAppearanceCacheController (Runtime class dictionary)
- fun_random.gui.battle_control.controllers.repository.ClassicControllersRepository — DECLARES_METHOD → fun_random.gui.battle_control.controllers.repository.ClassicControllersRepository.create (Runtime class dictionary)
- fun_random.gui.battle_control.controllers.repository.ClassicControllersRepository — INHERITS → gui.battle_control.controllers.repositories.ControllersRepositoryByBonuses (Runtime class __bases__)
- fun_random.gui.battle_control.controllers.repository.FunRandomControllerRepository — DECLARES_METHOD → fun_random.gui.battle_control.controllers.repository.FunRandomControllerRepository.create (Runtime class dictionary)
- fun_random.gui.battle_control.controllers.repository.FunRandomControllerRepository — INHERITS → gui.battle_control.controllers.repositories.ClassicControllersRepository (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:41:02Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 5 relationships.
