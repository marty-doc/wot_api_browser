# holiday_ops.gui.battle_control.controllers.repository runtime API

- Module: holiday_ops.gui.battle_control.controllers.repository
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:31:30Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### holiday_ops.gui.battle_control.controllers.repository

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "ClassicControllersRepository", 
    "HolidayOpsControllerRepository", 
    "HolidayOpsSoundController", 
    "absolute_import", 
    "registerDynamicBattleControllerRepo", 
    "registerHolidayOpsBattleRepo"
  ]
}

### holiday_ops.gui.battle_control.controllers.repository.ClassicControllersRepository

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

### holiday_ops.gui.battle_control.controllers.repository.ClassicControllersRepository._getAppearanceCacheController

- Kind: method
- Signature: (setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.battle_control.controllers.repository.ClassicControllersRepository"
}

### holiday_ops.gui.battle_control.controllers.repository.ClassicControllersRepository.create

- Kind: method
- Signature: (cls, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.battle_control.controllers.repository.ClassicControllersRepository"
}

### holiday_ops.gui.battle_control.controllers.repository.HolidayOpsControllerRepository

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

### holiday_ops.gui.battle_control.controllers.repository.HolidayOpsControllerRepository.create

- Kind: method
- Signature: (cls, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.battle_control.controllers.repository.HolidayOpsControllerRepository"
}

### holiday_ops.gui.battle_control.controllers.repository.HolidayOpsSoundController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_HolidayOpsSoundController__hoController", 
    "_initializeSoundPlayers", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.sound_ctrls.common.SoundPlayersBattleController"
  ]
}

### holiday_ops.gui.battle_control.controllers.repository.HolidayOpsSoundController._initializeSoundPlayers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.battle_control.controllers.repository.HolidayOpsSoundController"
}

### holiday_ops.gui.battle_control.controllers.repository.HolidayOpsSoundController.startControl

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.battle_control.controllers.repository.HolidayOpsSoundController"
}

### holiday_ops.gui.battle_control.controllers.repository.HolidayOpsSoundController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.battle_control.controllers.repository.HolidayOpsSoundController"
}

### holiday_ops.gui.battle_control.controllers.repository.registerDynamicBattleControllerRepo

- Kind: function
- Signature: (repoCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.battle_control.controllers.repository.registerHolidayOpsBattleRepo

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

- holiday_ops.gui.battle_control.controllers.repository.ClassicControllersRepository — DECLARES_METHOD → holiday_ops.gui.battle_control.controllers.repository.ClassicControllersRepository._getAppearanceCacheController (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.repository.ClassicControllersRepository — DECLARES_METHOD → holiday_ops.gui.battle_control.controllers.repository.ClassicControllersRepository.create (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.repository.ClassicControllersRepository — INHERITS → gui.battle_control.controllers.repositories.ControllersRepositoryByBonuses (Runtime class __bases__)
- holiday_ops.gui.battle_control.controllers.repository.HolidayOpsControllerRepository — DECLARES_METHOD → holiday_ops.gui.battle_control.controllers.repository.HolidayOpsControllerRepository.create (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.repository.HolidayOpsControllerRepository — INHERITS → gui.battle_control.controllers.repositories.ClassicControllersRepository (Runtime class __bases__)
- holiday_ops.gui.battle_control.controllers.repository.HolidayOpsSoundController — DECLARES_METHOD → holiday_ops.gui.battle_control.controllers.repository.HolidayOpsSoundController._initializeSoundPlayers (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.repository.HolidayOpsSoundController — DECLARES_METHOD → holiday_ops.gui.battle_control.controllers.repository.HolidayOpsSoundController.startControl (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.repository.HolidayOpsSoundController — DECLARES_METHOD → holiday_ops.gui.battle_control.controllers.repository.HolidayOpsSoundController.stopControl (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.repository.HolidayOpsSoundController — INHERITS → gui.battle_control.controllers.sound_ctrls.common.SoundPlayersBattleController (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:31:30Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 9 relationships.
