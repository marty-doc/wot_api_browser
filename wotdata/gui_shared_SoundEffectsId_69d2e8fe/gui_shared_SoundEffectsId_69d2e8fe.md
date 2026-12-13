# gui.shared.SoundEffectsId runtime API

- Module: gui.shared.SoundEffectsId
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:31Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### gui.shared.SoundEffectsId

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "CONST_CONTAINER", 
    "SoundEffectsId", 
    "absolute_import"
  ]
}

### gui.shared.SoundEffectsId.CONST_CONTAINER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.SoundEffectsId.CONST_CONTAINER.ALL

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.SoundEffectsId.CONST_CONTAINER"
}

### gui.shared.SoundEffectsId.CONST_CONTAINER._CONST_CONTAINER__doInit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.SoundEffectsId.CONST_CONTAINER"
}

### gui.shared.SoundEffectsId.CONST_CONTAINER.getIterator

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.SoundEffectsId.CONST_CONTAINER"
}

### gui.shared.SoundEffectsId.CONST_CONTAINER.getKeyByValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.SoundEffectsId.CONST_CONTAINER"
}

### gui.shared.SoundEffectsId.CONST_CONTAINER.hasKey

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.SoundEffectsId.CONST_CONTAINER"
}

### gui.shared.SoundEffectsId.CONST_CONTAINER.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.SoundEffectsId.CONST_CONTAINER"
}

### gui.shared.SoundEffectsId.SoundEffectsId

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "ACTIVATE_ADDITIONAL_BRIEFING", 
    "ACTIVATE_BATTLE_PAYMENTS", 
    "ACTIVATE_DEFENCE_PERIOD", 
    "ACTIVATE_EVACUATION", 
    "ACTIVATE_HEAVY_TRUCKS", 
    "ACTIVATE_MILITARY_MANEUVERS", 
    "ACTIVATE_REQUISITION", 
    "ACTIVATE_SPECIALMISSION", 
    "ACTIVATE_TACTICAL_TRAINING", 
    "BATTLE_ROOM_TIMER_ALERT", 
    "CS_ANIMATION_DIVISION_DOWN", 
    "CS_ANIMATION_DIVISION_UP", 
    "CS_ANIMATION_DIVISION_UP_ALT", 
    "CS_ANIMATION_LEAGUE_DOWN", 
    "CS_ANIMATION_LEAGUE_UP", 
    "DEACTIVATE_DEFENCE_PERIOD", 
    "DYN_SQUAD_STARTING_DYNAMIC_PLATOON", 
    "EARN_CREDITS", 
    "EARN_CREDITS_GOLD", 
    "EARN_CRYSTAL", 
    "EARN_DEFAULT_SOUND", 
    "EARN_EQUIP_COIN", 
    "EARN_EVENT_COIN", 
    "EARN_GOLD", 
    "END_BUILDING_PROCESS_POSTFIX", 
    "ENEMY_DIRECTION_HOVER", 
    "ENEMY_DIRECTION_SELECTED", 
    "FORT_CLAN_WAR_DECLARED", 
    "MY_DIRECTION_SELECTED", 
    "RUDY_DOG", 
    "SELECT_RADIAL_BUTTON", 
    "SPEND_CREDITS", 
    "SPEND_CREDITS_GOLD", 
    "SPEND_CRYSTAL", 
    "SPEND_DEFAULT_SOUND", 
    "SPEND_EVENT_COIN", 
    "SPEND_GOLD", 
    "TRANSPORT_APPROVE", 
    "TRANSPORT_ENTER", 
    "TRANSPORT_EXIT", 
    "TRANSPORT_FIRST_STEP", 
    "TRANSPORT_NEXT_STEP", 
    "_FORT_CLAN_WAR_RESULT_PREFIX", 
    "getEndBuildingProcess", 
    "getFortClanWarResult"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.shared.SoundEffectsId.SoundEffectsId.getEndBuildingProcess

- Kind: method
- Signature: (cls, buildingID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.SoundEffectsId.SoundEffectsId"
}

### gui.shared.SoundEffectsId.SoundEffectsId.getFortClanWarResult

- Kind: method
- Signature: (cls, battleResult)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.SoundEffectsId.SoundEffectsId"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.shared.SoundEffectsId.CONST_CONTAINER — DECLARES_METHOD → gui.shared.SoundEffectsId.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.shared.SoundEffectsId.CONST_CONTAINER — DECLARES_METHOD → gui.shared.SoundEffectsId.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.shared.SoundEffectsId.CONST_CONTAINER — DECLARES_METHOD → gui.shared.SoundEffectsId.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.shared.SoundEffectsId.CONST_CONTAINER — DECLARES_METHOD → gui.shared.SoundEffectsId.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.shared.SoundEffectsId.CONST_CONTAINER — DECLARES_METHOD → gui.shared.SoundEffectsId.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.shared.SoundEffectsId.CONST_CONTAINER — DECLARES_METHOD → gui.shared.SoundEffectsId.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.shared.SoundEffectsId.CONST_CONTAINER — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.SoundEffectsId.SoundEffectsId — DECLARES_METHOD → gui.shared.SoundEffectsId.SoundEffectsId.getEndBuildingProcess (Runtime class dictionary)
- gui.shared.SoundEffectsId.SoundEffectsId — DECLARES_METHOD → gui.shared.SoundEffectsId.SoundEffectsId.getFortClanWarResult (Runtime class dictionary)
- gui.shared.SoundEffectsId.SoundEffectsId — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:31Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
