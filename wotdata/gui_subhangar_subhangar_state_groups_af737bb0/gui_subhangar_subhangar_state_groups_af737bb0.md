# gui.subhangar.subhangar_state_groups runtime API

- Module: gui.subhangar.subhangar_state_groups
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:48:15Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### gui.subhangar.subhangar_state_groups

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CameraMover", 
    "Enum", 
    "SmoothCameraMover", 
    "SubhangarStateGroupConfig", 
    "SubhangarStateGroupConfigProvider", 
    "SubhangarStateGroups"
  ]
}

### gui.subhangar.subhangar_state_groups.CameraMover

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "moveCamera", 
    "moveCameraFailed"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.subhangar.subhangar_state_groups.CameraMover.moveCamera

- Kind: method
- Signature: (self, cameraManager, cameraName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.subhangar.subhangar_state_groups.CameraMover", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cameraManager", 
      "cameraName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/subhangar/subhangar_state_groups.py", 
    "first_line": 6, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.subhangar.subhangar_state_groups.CameraMover.moveCameraFailed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.subhangar.subhangar_state_groups.CameraMover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/subhangar/subhangar_state_groups.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.subhangar.subhangar_state_groups.Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Generic enumeration.

    Derive from this class to define new enumerations.



Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.subhangar.subhangar_state_groups.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.subhangar.subhangar_state_groups.Enum", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "name", 
      "module", 
      "filter", 
      "source"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/site-packages/enum34-1.1.10/enum/__init__.py", 
    "first_line": 789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.subhangar.subhangar_state_groups.SmoothCameraMover

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "moveCamera"
  ], 
  "bases": [
    "gui.subhangar.subhangar_state_groups.CameraMover"
  ]
}

### gui.subhangar.subhangar_state_groups.SmoothCameraMover.moveCamera

- Kind: method
- Signature: (self, cameraManager, cameraName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.subhangar.subhangar_state_groups.SmoothCameraMover", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cameraManager", 
      "cameraName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/subhangar/subhangar_state_groups.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.subhangar.subhangar_state_groups.SubhangarStateGroupConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.subhangar.subhangar_state_groups.SubhangarStateGroupConfigProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getSubhangarStateGroupConfig"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.subhangar.subhangar_state_groups.SubhangarStateGroupConfigProvider.getSubhangarStateGroupConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.subhangar.subhangar_state_groups.SubhangarStateGroupConfigProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/subhangar/subhangar_state_groups.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.subhangar.subhangar_state_groups.SubhangarStateGroups

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "Comp7PostBattleCommon", 
    "Comp7PostBattleDefeat", 
    "Comp7PostBattleLarge", 
    "Comp7PostBattleMedium", 
    "Comp7PostBattleSmall", 
    "Comp7PostBattleVictory", 
    "Customization", 
    "PersonalMissions", 
    "PetDenStorage", 
    "PostBattleCommon", 
    "PostBattleDefeat", 
    "PostBattleLarge", 
    "PostBattleMedium", 
    "PostBattleSmall", 
    "PostBattleVictory", 
    "VehicleHub", 
    "VehicleHubArmorLargeTank", 
    "VehicleHubArmorMediumTank", 
    "VehicleHubArmorSmallTank", 
    "VehicleHubModulesLargeTank", 
    "VehicleHubModulesMediumTank", 
    "VehicleHubModulesSmallTank", 
    "VehicleHubOverviewLargeTank", 
    "VehicleHubOverviewMediumTank", 
    "VehicleHubOverviewSmallTank", 
    "VehicleHubStatsLargeTank", 
    "VehicleHubStatsMediumTank", 
    "VehicleHubStatsSmallTank", 
    "VehicleHubUpgradesLargeTank", 
    "VehicleHubUpgradesMediumTank", 
    "VehicleHubUpgradesSmallTank", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.subhangar.subhangar_state_groups.CameraMover — DECLARES_METHOD → gui.subhangar.subhangar_state_groups.CameraMover.moveCamera (Runtime class dictionary)
- gui.subhangar.subhangar_state_groups.CameraMover — DECLARES_METHOD → gui.subhangar.subhangar_state_groups.CameraMover.moveCameraFailed (Runtime class dictionary)
- gui.subhangar.subhangar_state_groups.CameraMover — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.subhangar.subhangar_state_groups.Enum — DECLARES_METHOD → gui.subhangar.subhangar_state_groups.Enum._convert (Runtime class dictionary)
- gui.subhangar.subhangar_state_groups.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.subhangar.subhangar_state_groups.SmoothCameraMover — DECLARES_METHOD → gui.subhangar.subhangar_state_groups.SmoothCameraMover.moveCamera (Runtime class dictionary)
- gui.subhangar.subhangar_state_groups.SmoothCameraMover — INHERITS → gui.subhangar.subhangar_state_groups.CameraMover (Runtime class __bases__)
- gui.subhangar.subhangar_state_groups.SubhangarStateGroupConfigProvider — DECLARES_METHOD → gui.subhangar.subhangar_state_groups.SubhangarStateGroupConfigProvider.getSubhangarStateGroupConfig (Runtime class dictionary)
- gui.subhangar.subhangar_state_groups.SubhangarStateGroupConfigProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.subhangar.subhangar_state_groups.SubhangarStateGroupConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.subhangar.subhangar_state_groups.SubhangarStateGroups — INHERITS → enum.Enum (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:48:15Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 11 relationships.
