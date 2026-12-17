# last_stand.gui.battle_results.reusable runtime API

- Module: last_stand.gui.battle_results.reusable
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:59:23Z
- Symbols: 40
- Resources: 0

## Runtime symbols

### last_stand.gui.battle_results.reusable

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "LSVehicleDetailedInfo", 
    "LSVehicleSummarizeInfo", 
    "REUSABLE_FACTORY_ITEMS", 
    "ReusableInfoFactory", 
    "absolute_import", 
    "ext_shared"
  ]
}

### last_stand.gui.battle_results.reusable.LSVehicleDetailedInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_completedDifficultyMissions", 
    "_effectivenessPoints", 
    "_obeliskPoints", 
    "_phase", 
    "_phasesCount", 
    "_prevBestMissionsCount", 
    "_respawnsCount", 
    "_teamFightPlace", 
    "_totalPoints", 
    "completedDifficultyMissions", 
    "effectivenessPoints", 
    "makeForVehicle", 
    "obeliskPoints", 
    "phase", 
    "phasesCount", 
    "prevBestMissionsCount", 
    "respawnsCount", 
    "teamContribution", 
    "teamFightPlace", 
    "totalPoints"
  ], 
  "bases": [
    "gui.battle_results.reusable.shared.VehicleDetailedInfo"
  ]
}

### last_stand.gui.battle_results.reusable.LSVehicleDetailedInfo.completedDifficultyMissions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_results.reusable.LSVehicleDetailedInfo"
}

### last_stand.gui.battle_results.reusable.LSVehicleDetailedInfo.effectivenessPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_results.reusable.LSVehicleDetailedInfo"
}

### last_stand.gui.battle_results.reusable.LSVehicleDetailedInfo.makeForVehicle

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_results.reusable.LSVehicleDetailedInfo", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/shared.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.battle_results.reusable.LSVehicleDetailedInfo.obeliskPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_results.reusable.LSVehicleDetailedInfo"
}

### last_stand.gui.battle_results.reusable.LSVehicleDetailedInfo.phase

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_results.reusable.LSVehicleDetailedInfo"
}

### last_stand.gui.battle_results.reusable.LSVehicleDetailedInfo.phasesCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_results.reusable.LSVehicleDetailedInfo"
}

### last_stand.gui.battle_results.reusable.LSVehicleDetailedInfo.prevBestMissionsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_results.reusable.LSVehicleDetailedInfo"
}

### last_stand.gui.battle_results.reusable.LSVehicleDetailedInfo.respawnsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_results.reusable.LSVehicleDetailedInfo"
}

### last_stand.gui.battle_results.reusable.LSVehicleDetailedInfo.teamContribution

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_results.reusable.LSVehicleDetailedInfo"
}

### last_stand.gui.battle_results.reusable.LSVehicleDetailedInfo.teamFightPlace

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_results.reusable.LSVehicleDetailedInfo"
}

### last_stand.gui.battle_results.reusable.LSVehicleDetailedInfo.totalPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_results.reusable.LSVehicleDetailedInfo"
}

### last_stand.gui.battle_results.reusable.LSVehicleSummarizeInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "completedDifficultyMissions", 
    "effectivenessPoints", 
    "obeliskPoints", 
    "phase", 
    "phasesCount", 
    "prevBestMissionsCount", 
    "respawnsCount", 
    "teamContribution", 
    "teamFightPlace", 
    "totalPoints"
  ], 
  "bases": [
    "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
  ]
}

### last_stand.gui.battle_results.reusable.LSVehicleSummarizeInfo.completedDifficultyMissions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_results.reusable.LSVehicleSummarizeInfo"
}

### last_stand.gui.battle_results.reusable.LSVehicleSummarizeInfo.effectivenessPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_results.reusable.LSVehicleSummarizeInfo"
}

### last_stand.gui.battle_results.reusable.LSVehicleSummarizeInfo.obeliskPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_results.reusable.LSVehicleSummarizeInfo"
}

### last_stand.gui.battle_results.reusable.LSVehicleSummarizeInfo.phase

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_results.reusable.LSVehicleSummarizeInfo"
}

### last_stand.gui.battle_results.reusable.LSVehicleSummarizeInfo.phasesCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_results.reusable.LSVehicleSummarizeInfo"
}

### last_stand.gui.battle_results.reusable.LSVehicleSummarizeInfo.prevBestMissionsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_results.reusable.LSVehicleSummarizeInfo"
}

### last_stand.gui.battle_results.reusable.LSVehicleSummarizeInfo.respawnsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_results.reusable.LSVehicleSummarizeInfo"
}

### last_stand.gui.battle_results.reusable.LSVehicleSummarizeInfo.teamContribution

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_results.reusable.LSVehicleSummarizeInfo"
}

### last_stand.gui.battle_results.reusable.LSVehicleSummarizeInfo.teamFightPlace

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_results.reusable.LSVehicleSummarizeInfo"
}

### last_stand.gui.battle_results.reusable.LSVehicleSummarizeInfo.totalPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_results.reusable.LSVehicleSummarizeInfo"
}

### last_stand.gui.battle_results.reusable.ReusableInfoFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "Keys", 
    "_ReusableInfoFactory__default", 
    "_ReusableInfoFactory__getForBonusType", 
    "_ReusableInfoFactory__infoForBonusType", 
    "addForBonusType", 
    "avatarInfoForBonusType", 
    "avatarsInfoForBonusType", 
    "commonInfoForBonusType", 
    "fairplayViolationForBonusType", 
    "personalInfoForBonusType", 
    "playerInfoForBonusType", 
    "playersInfoForBonusType", 
    "setDefaults", 
    "squadBonusInfoForBonusType", 
    "teamBasesInfoForBonusType", 
    "vehicleDetailedInfoForBonusType", 
    "vehicleSummarizeInfoForBonusType", 
    "vehiclesInfoForBonusType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.battle_results.reusable.ReusableInfoFactory._ReusableInfoFactory__getForBonusType

- Kind: method
- Signature: (cls, bonusType, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_results.reusable.ReusableInfoFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonusType", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/extension_utils.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_results.reusable.ReusableInfoFactory.addForBonusType

- Kind: method
- Signature: (cls, bonusType, key, infoCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_results.reusable.ReusableInfoFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "bonusType", 
      "key", 
      "infoCls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/extension_utils.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_results.reusable.ReusableInfoFactory.avatarInfoForBonusType

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_results.reusable.ReusableInfoFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/extension_utils.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_results.reusable.ReusableInfoFactory.avatarsInfoForBonusType

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_results.reusable.ReusableInfoFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/extension_utils.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_results.reusable.ReusableInfoFactory.commonInfoForBonusType

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_results.reusable.ReusableInfoFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/extension_utils.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_results.reusable.ReusableInfoFactory.fairplayViolationForBonusType

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_results.reusable.ReusableInfoFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/extension_utils.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_results.reusable.ReusableInfoFactory.personalInfoForBonusType

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_results.reusable.ReusableInfoFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/extension_utils.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_results.reusable.ReusableInfoFactory.playerInfoForBonusType

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_results.reusable.ReusableInfoFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/extension_utils.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_results.reusable.ReusableInfoFactory.playersInfoForBonusType

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_results.reusable.ReusableInfoFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/extension_utils.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_results.reusable.ReusableInfoFactory.setDefaults

- Kind: method
- Signature: (cls, defaults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_results.reusable.ReusableInfoFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "defaults"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/extension_utils.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_results.reusable.ReusableInfoFactory.squadBonusInfoForBonusType

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_results.reusable.ReusableInfoFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/extension_utils.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_results.reusable.ReusableInfoFactory.teamBasesInfoForBonusType

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_results.reusable.ReusableInfoFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/extension_utils.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_results.reusable.ReusableInfoFactory.vehicleDetailedInfoForBonusType

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_results.reusable.ReusableInfoFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/extension_utils.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_results.reusable.ReusableInfoFactory.vehicleSummarizeInfoForBonusType

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_results.reusable.ReusableInfoFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/extension_utils.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_results.reusable.ReusableInfoFactory.vehiclesInfoForBonusType

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_results.reusable.ReusableInfoFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/extension_utils.py", 
    "first_line": 71, 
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

- last_stand.gui.battle_results.reusable.LSVehicleDetailedInfo — DECLARES_METHOD → last_stand.gui.battle_results.reusable.LSVehicleDetailedInfo.makeForVehicle (Runtime class dictionary)
- last_stand.gui.battle_results.reusable.LSVehicleDetailedInfo — DECLARES_PROPERTY → last_stand.gui.battle_results.reusable.LSVehicleDetailedInfo.completedDifficultyMissions (Runtime property descriptor)
- last_stand.gui.battle_results.reusable.LSVehicleDetailedInfo — DECLARES_PROPERTY → last_stand.gui.battle_results.reusable.LSVehicleDetailedInfo.effectivenessPoints (Runtime property descriptor)
- last_stand.gui.battle_results.reusable.LSVehicleDetailedInfo — DECLARES_PROPERTY → last_stand.gui.battle_results.reusable.LSVehicleDetailedInfo.obeliskPoints (Runtime property descriptor)
- last_stand.gui.battle_results.reusable.LSVehicleDetailedInfo — DECLARES_PROPERTY → last_stand.gui.battle_results.reusable.LSVehicleDetailedInfo.phase (Runtime property descriptor)
- last_stand.gui.battle_results.reusable.LSVehicleDetailedInfo — DECLARES_PROPERTY → last_stand.gui.battle_results.reusable.LSVehicleDetailedInfo.phasesCount (Runtime property descriptor)
- last_stand.gui.battle_results.reusable.LSVehicleDetailedInfo — DECLARES_PROPERTY → last_stand.gui.battle_results.reusable.LSVehicleDetailedInfo.prevBestMissionsCount (Runtime property descriptor)
- last_stand.gui.battle_results.reusable.LSVehicleDetailedInfo — DECLARES_PROPERTY → last_stand.gui.battle_results.reusable.LSVehicleDetailedInfo.respawnsCount (Runtime property descriptor)
- last_stand.gui.battle_results.reusable.LSVehicleDetailedInfo — DECLARES_PROPERTY → last_stand.gui.battle_results.reusable.LSVehicleDetailedInfo.teamContribution (Runtime property descriptor)
- last_stand.gui.battle_results.reusable.LSVehicleDetailedInfo — DECLARES_PROPERTY → last_stand.gui.battle_results.reusable.LSVehicleDetailedInfo.teamFightPlace (Runtime property descriptor)
- last_stand.gui.battle_results.reusable.LSVehicleDetailedInfo — DECLARES_PROPERTY → last_stand.gui.battle_results.reusable.LSVehicleDetailedInfo.totalPoints (Runtime property descriptor)
- last_stand.gui.battle_results.reusable.LSVehicleDetailedInfo — INHERITS → gui.battle_results.reusable.shared.VehicleDetailedInfo (Runtime class __bases__)
- last_stand.gui.battle_results.reusable.LSVehicleSummarizeInfo — DECLARES_PROPERTY → last_stand.gui.battle_results.reusable.LSVehicleSummarizeInfo.completedDifficultyMissions (Runtime property descriptor)
- last_stand.gui.battle_results.reusable.LSVehicleSummarizeInfo — DECLARES_PROPERTY → last_stand.gui.battle_results.reusable.LSVehicleSummarizeInfo.effectivenessPoints (Runtime property descriptor)
- last_stand.gui.battle_results.reusable.LSVehicleSummarizeInfo — DECLARES_PROPERTY → last_stand.gui.battle_results.reusable.LSVehicleSummarizeInfo.obeliskPoints (Runtime property descriptor)
- last_stand.gui.battle_results.reusable.LSVehicleSummarizeInfo — DECLARES_PROPERTY → last_stand.gui.battle_results.reusable.LSVehicleSummarizeInfo.phase (Runtime property descriptor)
- last_stand.gui.battle_results.reusable.LSVehicleSummarizeInfo — DECLARES_PROPERTY → last_stand.gui.battle_results.reusable.LSVehicleSummarizeInfo.phasesCount (Runtime property descriptor)
- last_stand.gui.battle_results.reusable.LSVehicleSummarizeInfo — DECLARES_PROPERTY → last_stand.gui.battle_results.reusable.LSVehicleSummarizeInfo.prevBestMissionsCount (Runtime property descriptor)
- last_stand.gui.battle_results.reusable.LSVehicleSummarizeInfo — DECLARES_PROPERTY → last_stand.gui.battle_results.reusable.LSVehicleSummarizeInfo.respawnsCount (Runtime property descriptor)
- last_stand.gui.battle_results.reusable.LSVehicleSummarizeInfo — DECLARES_PROPERTY → last_stand.gui.battle_results.reusable.LSVehicleSummarizeInfo.teamContribution (Runtime property descriptor)
- last_stand.gui.battle_results.reusable.LSVehicleSummarizeInfo — DECLARES_PROPERTY → last_stand.gui.battle_results.reusable.LSVehicleSummarizeInfo.teamFightPlace (Runtime property descriptor)
- last_stand.gui.battle_results.reusable.LSVehicleSummarizeInfo — DECLARES_PROPERTY → last_stand.gui.battle_results.reusable.LSVehicleSummarizeInfo.totalPoints (Runtime property descriptor)
- last_stand.gui.battle_results.reusable.LSVehicleSummarizeInfo — INHERITS → gui.battle_results.reusable.shared.VehicleSummarizeInfo (Runtime class __bases__)
- last_stand.gui.battle_results.reusable.ReusableInfoFactory — DECLARES_METHOD → last_stand.gui.battle_results.reusable.ReusableInfoFactory._ReusableInfoFactory__getForBonusType (Runtime class dictionary)
- last_stand.gui.battle_results.reusable.ReusableInfoFactory — DECLARES_METHOD → last_stand.gui.battle_results.reusable.ReusableInfoFactory.addForBonusType (Runtime class dictionary)
- last_stand.gui.battle_results.reusable.ReusableInfoFactory — DECLARES_METHOD → last_stand.gui.battle_results.reusable.ReusableInfoFactory.avatarInfoForBonusType (Runtime class dictionary)
- last_stand.gui.battle_results.reusable.ReusableInfoFactory — DECLARES_METHOD → last_stand.gui.battle_results.reusable.ReusableInfoFactory.avatarsInfoForBonusType (Runtime class dictionary)
- last_stand.gui.battle_results.reusable.ReusableInfoFactory — DECLARES_METHOD → last_stand.gui.battle_results.reusable.ReusableInfoFactory.commonInfoForBonusType (Runtime class dictionary)
- last_stand.gui.battle_results.reusable.ReusableInfoFactory — DECLARES_METHOD → last_stand.gui.battle_results.reusable.ReusableInfoFactory.fairplayViolationForBonusType (Runtime class dictionary)
- last_stand.gui.battle_results.reusable.ReusableInfoFactory — DECLARES_METHOD → last_stand.gui.battle_results.reusable.ReusableInfoFactory.personalInfoForBonusType (Runtime class dictionary)
- last_stand.gui.battle_results.reusable.ReusableInfoFactory — DECLARES_METHOD → last_stand.gui.battle_results.reusable.ReusableInfoFactory.playerInfoForBonusType (Runtime class dictionary)
- last_stand.gui.battle_results.reusable.ReusableInfoFactory — DECLARES_METHOD → last_stand.gui.battle_results.reusable.ReusableInfoFactory.playersInfoForBonusType (Runtime class dictionary)
- last_stand.gui.battle_results.reusable.ReusableInfoFactory — DECLARES_METHOD → last_stand.gui.battle_results.reusable.ReusableInfoFactory.setDefaults (Runtime class dictionary)
- last_stand.gui.battle_results.reusable.ReusableInfoFactory — DECLARES_METHOD → last_stand.gui.battle_results.reusable.ReusableInfoFactory.squadBonusInfoForBonusType (Runtime class dictionary)
- last_stand.gui.battle_results.reusable.ReusableInfoFactory — DECLARES_METHOD → last_stand.gui.battle_results.reusable.ReusableInfoFactory.teamBasesInfoForBonusType (Runtime class dictionary)
- last_stand.gui.battle_results.reusable.ReusableInfoFactory — DECLARES_METHOD → last_stand.gui.battle_results.reusable.ReusableInfoFactory.vehicleDetailedInfoForBonusType (Runtime class dictionary)
- last_stand.gui.battle_results.reusable.ReusableInfoFactory — DECLARES_METHOD → last_stand.gui.battle_results.reusable.ReusableInfoFactory.vehicleSummarizeInfoForBonusType (Runtime class dictionary)
- last_stand.gui.battle_results.reusable.ReusableInfoFactory — DECLARES_METHOD → last_stand.gui.battle_results.reusable.ReusableInfoFactory.vehiclesInfoForBonusType (Runtime class dictionary)
- last_stand.gui.battle_results.reusable.ReusableInfoFactory — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.battle_results.reusable — IMPORTS → last_stand.gui.battle_results.reusable.ext_shared (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:59:23Z | runtime_introspection | Read-only REPL inventory: 40 symbols and 40 relationships.
