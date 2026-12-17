# arena_component_system.arena_equipment_component runtime API

- Module: arena_component_system.arena_equipment_component
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:47:22Z
- Symbols: 141
- Resources: 0

## Runtime symbols

### arena_component_system.arena_equipment_component

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "ARENA_GUI_TYPE", 
    "ARENA_SYNC_OBJECTS", 
    "ArenaEquipmentComponent", 
    "BattleRoyaleEquipments", 
    "BigWorld", 
    "CGF", 
    "CONST_CONTAINER", 
    "CTRL_MODE_NAME", 
    "CallbackDelayer", 
    "ClientArenaComponent", 
    "Effect", 
    "EffectData", 
    "FEEDBACK_EVENT_ID", 
    "FireCircleAffectComponent", 
    "HealPointArgs", 
    "HealPointArgsAdapter", 
    "IBattleDynamicObjectsCache", 
    "IBattleSessionProvider", 
    "InspireArgs", 
    "InspireArgsAdapter", 
    "LOG_ERROR_DEV", 
    "RepairAffectComponent", 
    "SmokeScreen", 
    "TrapAffectComponent", 
    "VEHICLE_VIEW_STATE", 
    "_EQUIPMENT_AFFECT_COMPONENTS", 
    "_logger", 
    "absolute_import", 
    "avatar_getter", 
    "dependency", 
    "logging", 
    "makeVehicleEntityMP", 
    "namedtuple", 
    "partial", 
    "vehicles", 
    "viewitems", 
    "viewvalues"
  ]
}

### arena_component_system.arena_equipment_component.ARENA_GUI_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "BATTLE_CHAT_SETTING_SUPPORTED", 
    "BATTLE_ROYALE", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_RANGE", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EPIC_RANGE", 
    "EPIC_TRAINING", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NON_DESERTION_ARENAS", 
    "RANDOM", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REPLAY_DISABLE_RANGE", 
    "RTS", 
    "RTS_BOOTCAMP", 
    "RTS_TRAINING", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "STRONGHOLD_RANGE", 
    "TOURNAMENT_COMP7", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "VOIP_SUPPORTED", 
    "WINBACK"
  ], 
  "bases": []
}

### arena_component_system.arena_equipment_component.ARENA_SYNC_OBJECTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BR_DEATH_ZONE", 
    "FRONT_LINE", 
    "OVERTIME", 
    "PLAYER_GROUP", 
    "PLAYER_RANK", 
    "RESPAWN", 
    "SECTOR", 
    "SMOKE"
  ], 
  "bases": []
}

### arena_component_system.arena_equipment_component.ArenaEquipmentComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "_ArenaEquipmentComponent__checkAffectComponent", 
    "_ArenaEquipmentComponent__doUpdateSmokePostEffect", 
    "_ArenaEquipmentComponent__dynamicObjectsCache", 
    "_ArenaEquipmentComponent__evaluateEffectSourceData", 
    "_ArenaEquipmentComponent__evaluateExposedData", 
    "_ArenaEquipmentComponent__getMotor", 
    "_ArenaEquipmentComponent__onCameraChanged", 
    "_ArenaEquipmentComponent__onSmokeScreenUpdated", 
    "_ArenaEquipmentComponent__onVehicleStateUpdated", 
    "_ArenaEquipmentComponent__removeEffect", 
    "_ArenaEquipmentComponent__restartEffectData", 
    "_ArenaEquipmentComponent__subscribe", 
    "_ArenaEquipmentComponent__unsubscribe", 
    "_ArenaEquipmentComponent__updateExposedToEffect", 
    "_ArenaEquipmentComponent__updateSmokePostEffect", 
    "_updateEffectSource", 
    "activate", 
    "deactivate", 
    "removeHealPoint", 
    "removeInspire", 
    "removeRepairPoint", 
    "sessionProvider", 
    "updateDebuff", 
    "updateHealOverTime", 
    "updateHealing", 
    "updateHealingSource", 
    "updateInspired", 
    "updateInspiringSource"
  ], 
  "bases": [
    "arena_component_system.client_arena_component_system.ClientArenaComponent", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### arena_component_system.arena_equipment_component.ArenaEquipmentComponent._ArenaEquipmentComponent__checkAffectComponent

- Kind: method
- Signature: (self, vehicleID, affectComponentType, isInfluenceZone)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.ArenaEquipmentComponent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "affectComponentType", 
      "isInfluenceZone"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/arena_equipment_component.py", 
    "first_line": 342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.ArenaEquipmentComponent._ArenaEquipmentComponent__doUpdateSmokePostEffect

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.ArenaEquipmentComponent", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/arena_equipment_component.py", 
    "first_line": 594, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.ArenaEquipmentComponent._ArenaEquipmentComponent__evaluateEffectSourceData

- Kind: method
- Signature: (self, data, period, effect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.ArenaEquipmentComponent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "data", 
      "period", 
      "effect"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/arena_equipment_component.py", 
    "first_line": 503, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.ArenaEquipmentComponent._ArenaEquipmentComponent__evaluateExposedData

- Kind: method
- Signature: (self, data, period, effect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.ArenaEquipmentComponent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "data", 
      "period", 
      "effect"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/arena_equipment_component.py", 
    "first_line": 467, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.ArenaEquipmentComponent._ArenaEquipmentComponent__getMotor

- Kind: method
- Signature: (self, vehicleId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.ArenaEquipmentComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/arena_equipment_component.py", 
    "first_line": 560, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.ArenaEquipmentComponent._ArenaEquipmentComponent__onCameraChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.ArenaEquipmentComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctrlMode", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/arena_component_system/arena_equipment_component.py", 
    "first_line": 587, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.ArenaEquipmentComponent._ArenaEquipmentComponent__onSmokeScreenUpdated

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.ArenaEquipmentComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/arena_equipment_component.py", 
    "first_line": 569, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.ArenaEquipmentComponent._ArenaEquipmentComponent__onVehicleStateUpdated

- Kind: method
- Signature: (self, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.ArenaEquipmentComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/arena_equipment_component.py", 
    "first_line": 583, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.ArenaEquipmentComponent._ArenaEquipmentComponent__removeEffect

- Kind: method
- Signature: (self, vehicleId, effect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.ArenaEquipmentComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleId", 
      "effect"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/arena_equipment_component.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.ArenaEquipmentComponent._ArenaEquipmentComponent__restartEffectData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.ArenaEquipmentComponent", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "effectData", 
      "effect", 
      "isSource", 
      "atPeriod"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client_common/arena_component_system/arena_equipment_component.py", 
    "first_line": 547, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.ArenaEquipmentComponent._ArenaEquipmentComponent__subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.ArenaEquipmentComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/arena_equipment_component.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.ArenaEquipmentComponent._ArenaEquipmentComponent__unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.ArenaEquipmentComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/arena_equipment_component.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.ArenaEquipmentComponent._ArenaEquipmentComponent__updateExposedToEffect

- Kind: method
- Signature: (self, vehicleID, senderKey, startTime, endTime, inactivationStartTime, inactivationEndTime, primary, equipmentID, effect, isInfluenceZone, inactivationSource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.ArenaEquipmentComponent", 
  "signature_details": {
    "arg_count": 12, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "senderKey", 
      "startTime", 
      "endTime", 
      "inactivationStartTime", 
      "inactivationEndTime", 
      "primary", 
      "equipmentID", 
      "effect", 
      "isInfluenceZone", 
      "inactivationSource"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/arena_equipment_component.py", 
    "first_line": 295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.ArenaEquipmentComponent._ArenaEquipmentComponent__updateSmokePostEffect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.ArenaEquipmentComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/arena_equipment_component.py", 
    "first_line": 590, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.ArenaEquipmentComponent._updateEffectSource

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.ArenaEquipmentComponent", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "startTime", 
      "endTime", 
      "inactivationDelay", 
      "effectSourceRadius", 
      "effect", 
      "equipmentID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/arena_component_system/arena_equipment_component.py", 
    "first_line": 372, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.ArenaEquipmentComponent.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.ArenaEquipmentComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/arena_equipment_component.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.ArenaEquipmentComponent.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.ArenaEquipmentComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/arena_equipment_component.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.ArenaEquipmentComponent.removeHealPoint

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.ArenaEquipmentComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/arena_equipment_component.py", 
    "first_line": 417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.ArenaEquipmentComponent.removeInspire

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.ArenaEquipmentComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/arena_equipment_component.py", 
    "first_line": 413, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.ArenaEquipmentComponent.removeRepairPoint

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.ArenaEquipmentComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/arena_equipment_component.py", 
    "first_line": 420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.ArenaEquipmentComponent.updateDebuff

- Kind: method
- Signature: (self, vehicleID, equipmentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.ArenaEquipmentComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "equipmentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/arena_equipment_component.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.ArenaEquipmentComponent.updateHealOverTime

- Kind: method
- Signature: (self, vehicleID, senderKey, startTime, endTime, inactivationStartTime, inactivationEndTime, isInfluenceZone)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.ArenaEquipmentComponent", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "senderKey", 
      "startTime", 
      "endTime", 
      "inactivationStartTime", 
      "inactivationEndTime", 
      "isInfluenceZone"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/arena_equipment_component.py", 
    "first_line": 438, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.ArenaEquipmentComponent.updateHealing

- Kind: method
- Signature: (self, vehicleID, senderKey, startTime, endTime, inactivationStartTime, inactivationEndTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.ArenaEquipmentComponent", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "senderKey", 
      "startTime", 
      "endTime", 
      "inactivationStartTime", 
      "inactivationEndTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/arena_equipment_component.py", 
    "first_line": 433, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.ArenaEquipmentComponent.updateHealingSource

- Kind: method
- Signature: (self, vehicleID, startTime, endTime, inactivationDelay, healingSourceRadius)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.ArenaEquipmentComponent", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "startTime", 
      "endTime", 
      "inactivationDelay", 
      "healingSourceRadius"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/arena_equipment_component.py", 
    "first_line": 461, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.ArenaEquipmentComponent.updateInspired

- Kind: method
- Signature: (self, vehicleID, startTime, endTime, inactivationStartTime, inactivationEndTime, primary, equipmentID, inactivationSource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.ArenaEquipmentComponent", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "startTime", 
      "endTime", 
      "inactivationStartTime", 
      "inactivationEndTime", 
      "primary", 
      "equipmentID", 
      "inactivationSource"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/arena_equipment_component.py", 
    "first_line": 425, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.ArenaEquipmentComponent.updateInspiringSource

- Kind: method
- Signature: (self, vehicleID, startTime, endTime, inactivationDelay, inspireSourceRadius, equipmentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.ArenaEquipmentComponent", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "startTime", 
      "endTime", 
      "inactivationDelay", 
      "inspireSourceRadius", 
      "equipmentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/arena_equipment_component.py", 
    "first_line": 454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.BattleRoyaleEquipments

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "ADAPTATION_HEALTH_RESTORE", 
    "AFTER_BURNING", 
    "ARCADE_SMOKE", 
    "BERSERKER", 
    "BOMBER", 
    "CLING_BRANDER", 
    "CORRODING_SHOT", 
    "FIRE_CIRCLE", 
    "HEAL_POINT", 
    "KAMIKAZE", 
    "LARGE_REPAIRKIT", 
    "MINE_FIELD", 
    "REGENERATION_KIT", 
    "REPAIR_POINT", 
    "SELF_BUFF", 
    "SHOT_PASSION", 
    "SMOKE", 
    "SMOKE_WITH_DAMAGE", 
    "THUNDER_STRIKE", 
    "TRAP_POINT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### arena_component_system.arena_equipment_component.CONST_CONTAINER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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

### arena_component_system.arena_equipment_component.CONST_CONTAINER.ALL

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.CONST_CONTAINER._CONST_CONTAINER__doInit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.CONST_CONTAINER.getIterator

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.CONST_CONTAINER.getKeyByValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.CONST_CONTAINER.hasKey

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.CONST_CONTAINER.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.CTRL_MODE_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "ARCADE", 
    "ARTY", 
    "DEATH_FREE_CAM", 
    "DEBUG", 
    "DEFAULT", 
    "DUAL_GUN", 
    "KILL_CAM", 
    "KILL_CAM_MODES", 
    "LOOK_AT_KILLER", 
    "MAP_CASE", 
    "MAP_CASE_ARCADE", 
    "MAP_CASE_ARCADE_EPIC_MINEFIELD", 
    "MAP_CASE_EPIC", 
    "POSTMORTEM", 
    "POSTMORTEM_CONTROL_MODES", 
    "PREBATTLE_HIGHLIGHTS", 
    "RESPAWN_DEATH", 
    "SM_ENTITY_VIEW", 
    "SM_STRATEGIC", 
    "SNIPER", 
    "STRATEGIC", 
    "TWIN_GUN", 
    "VEHICLES_SELECTION", 
    "VIDEO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### arena_component_system.arena_equipment_component.CallbackDelayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

### arena_component_system.arena_equipment_component.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### arena_component_system.arena_equipment_component.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.CallbackDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.CallbackDelayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "seconds", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### arena_component_system.arena_equipment_component.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.CallbackDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.ClientArenaComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "addSyncDataCallback", 
    "destroy", 
    "getSyncDataObjectData", 
    "removeSyncDataCallback", 
    "update"
  ], 
  "bases": [
    "components_base.component.Component"
  ]
}

### arena_component_system.arena_equipment_component.ClientArenaComponent.addSyncDataCallback

- Kind: method
- Signature: (self, syncDataObjectType, key, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.ClientArenaComponent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "syncDataObjectType", 
      "key", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/client_arena_component_system.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.ClientArenaComponent.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.ClientArenaComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/client_arena_component_system.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.ClientArenaComponent.getSyncDataObjectData

- Kind: method
- Signature: (self, syncDataObjectType, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.ClientArenaComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "syncDataObjectType", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/client_arena_component_system.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.ClientArenaComponent.removeSyncDataCallback

- Kind: method
- Signature: (self, syncDataObjectType, key, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.ClientArenaComponent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "syncDataObjectType", 
      "key", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/client_arena_component_system.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.ClientArenaComponent.update

- Kind: method
- Signature: (self, updateType, argStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.ClientArenaComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "updateType", 
      "argStr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/client_arena_component_system.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.Effect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "destroy"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### arena_component_system.arena_equipment_component.Effect.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.Effect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/arena_equipment_component.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.EffectData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "EFFECT_PERIOD", 
    "TimerTuple", 
    "_EffectData__invokeCallback", 
    "_EffectData__sessionProvider", 
    "cancelCallback", 
    "destroy", 
    "getNextPeriodAndStartTime", 
    "isActive", 
    "setNextCallback", 
    "updateTerrainCircle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### arena_component_system.arena_equipment_component.EffectData._EffectData__invokeCallback

- Kind: method
- Signature: (self, func, period)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.EffectData", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "func", 
      "period"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/arena_equipment_component.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.EffectData.cancelCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.EffectData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/arena_equipment_component.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.EffectData.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.EffectData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/arena_equipment_component.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.EffectData.getNextPeriodAndStartTime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.EffectData", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "currentTime", 
      "currentPeriod"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/arena_component_system/arena_equipment_component.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.EffectData.isActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.arena_equipment_component.EffectData"
}

### arena_component_system.arena_equipment_component.EffectData.setNextCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.EffectData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/arena_equipment_component.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.EffectData.updateTerrainCircle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.EffectData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/arena_equipment_component.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.FEEDBACK_EVENT_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 84, 
  "attribute_names": [
    "DAMAGE_LOG_SUMMARY", 
    "DEFENDER_BONUS", 
    "DESTRUCTIBLES_DEFENDED", 
    "DESTRUCTIBLE_DAMAGED", 
    "DESTRUCTIBLE_DESTROYED", 
    "ENEMY_DAMAGED_DEVICE_PLAYER", 
    "ENEMY_DAMAGED_HP_PLAYER", 
    "ENEMY_SECTOR_CAPTURED", 
    "ENTITY_IN_FOCUS", 
    "EQUIPMENT_TIMER_EXPIRED", 
    "HIDE_VEHICLE_DAMAGES_DEVICES", 
    "ILLUMINATION_FLARE_SPOTTED_MARKER", 
    "INSPIRE_ASSIST", 
    "LS_GAMEPLAY_ACTION", 
    "LS_NO_HIT", 
    "MINIMAP_MARK_BASE", 
    "MINIMAP_MARK_CELL", 
    "MINIMAP_MARK_OBJECTIVE", 
    "MINIMAP_MARK_POSITION", 
    "MINIMAP_SHOW_MARKER", 
    "PLAYER_ASSIST_TO_KILL_ENEMY", 
    "PLAYER_ASSIST_TO_STUN_ENEMY", 
    "PLAYER_BLOCKED_CAPTURE", 
    "PLAYER_CAPTURED_BASE", 
    "PLAYER_DAMAGED_DEVICE_ENEMY", 
    "PLAYER_DAMAGED_HP_ENEMY", 
    "PLAYER_DROPPED_CAPTURE", 
    "PLAYER_KILLED_ENEMY", 
    "PLAYER_SPOTTED_ENEMY", 
    "PLAYER_STUN_ENEMIES", 
    "PLAYER_USED_ARMOR", 
    "POSTMORTEM_SUMMARY", 
    "SHOW_VEHICLE_DAMAGES_DEVICES", 
    "SMOKE_ASSIST", 
    "TARGET_DESIGNATOR_SPOTTED_MARKER", 
    "VEHICLE_ACTIVE_GUN_CHANGED", 
    "VEHICLE_AGGRESSIVE_DETECTION", 
    "VEHICLE_ALLY_SUPPORT", 
    "VEHICLE_AOE_HEAL", 
    "VEHICLE_AOE_INSPIRE", 
    "VEHICLE_ARMOR_MISSED", 
    "VEHICLE_ARMOR_PIERCED", 
    "VEHICLE_ARMOR_SCREEN_BLOCKED", 
    "VEHICLE_ATTRS_CHANGED", 
    "VEHICLE_BERSERK", 
    "VEHICLE_CONCENTRATION", 
    "VEHICLE_CRITICAL_HIT", 
    "VEHICLE_CRITICAL_HIT_CHASSIS", 
    "VEHICLE_CRITICAL_HIT_CHASSIS_PIERCED", 
    "VEHICLE_CUSTOM_MARKER", 
    "VEHICLE_DEAD", 
    "VEHICLE_DEBUFF", 
    "VEHICLE_DETECTED", 
    "VEHICLE_FAST_RECHARGE", 
    "VEHICLE_FRONTLINE_REGENERATION_KIT_ACTIVE", 
    "VEHICLE_FRONTLINE_STEALTH_RADAR_ACTIVE", 
    "VEHICLE_HAS_AMMO", 
    "VEHICLE_HEALTH", 
    "VEHICLE_HEALTH_ADDED", 
    "VEHICLE_HEAL_POINT", 
    "VEHICLE_HIT", 
    "VEHICLE_HUNTER", 
    "VEHICLE_INSPIRE", 
    "VEHICLE_JUGGERNAUT", 
    "VEHICLE_MARCH", 
    "VEHICLE_PASSIVE_ENGINEERING", 
    "VEHICLE_POINT_RECON", 
    "VEHICLE_RECOVERY_CANCELED", 
    "VEHICLE_RECOVERY_KEY_PRESSED", 
    "VEHICLE_RECOVERY_STATE_UPDATE", 
    "VEHICLE_RED_LINE", 
    "VEHICLE_REPAIR_POINT", 
    "VEHICLE_RICOCHET", 
    "VEHICLE_RISKY_ATTACK_BUFF", 
    "VEHICLE_RISKY_ATTACK_HEAL", 
    "VEHICLE_SHOW_MARKER", 
    "VEHICLE_SHOW_MESSAGE", 
    "VEHICLE_SIGHT_POINTER_SPOTTED", 
    "VEHICLE_SNIPER", 
    "VEHICLE_STUN", 
    "VEHICLE_SURE_SHOT", 
    "VEHICLE_TRACK_BLOCKED", 
    "VEHICLE_VISIBILITY_CHANGED", 
    "VEHICLE_WHEEL_BLOCKED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### arena_component_system.arena_equipment_component.FireCircleAffectComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "AffectComponent.AffectComponent"
  ]
}

### arena_component_system.arena_equipment_component.HealPointArgs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

HealPointArgs(isSourceVehicle, isInactivation, endTime, duration, senderKey)

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "duration", 
    "endTime", 
    "isInactivation", 
    "isSourceVehicle", 
    "senderKey"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### arena_component_system.arena_equipment_component.HealPointArgs._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.HealPointArgs", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.HealPointArgs._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new HealPointArgs object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.HealPointArgs", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.HealPointArgs._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new HealPointArgs object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.HealPointArgs", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### arena_component_system.arena_equipment_component.HealPointArgs.duration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.arena_equipment_component.HealPointArgs"
}

### arena_component_system.arena_equipment_component.HealPointArgs.endTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.arena_equipment_component.HealPointArgs"
}

### arena_component_system.arena_equipment_component.HealPointArgs.isInactivation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.arena_equipment_component.HealPointArgs"
}

### arena_component_system.arena_equipment_component.HealPointArgs.isSourceVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.arena_equipment_component.HealPointArgs"
}

### arena_component_system.arena_equipment_component.HealPointArgs.senderKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.arena_equipment_component.HealPointArgs"
}

### arena_component_system.arena_equipment_component.HealPointArgsAdapter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "arena_component_system.arena_equipment_component.HealPointArgs"
  ]
}

### arena_component_system.arena_equipment_component.IBattleDynamicObjectsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getConfig", 
    "getFeaturesConfig", 
    "load", 
    "unload"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### arena_component_system.arena_equipment_component.IBattleDynamicObjectsCache.getConfig

- Kind: method
- Signature: (self, arenaType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.IBattleDynamicObjectsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/dynamic_objects_cache.py", 
    "first_line": 3, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.IBattleDynamicObjectsCache.getFeaturesConfig

- Kind: method
- Signature: (self, feature)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.IBattleDynamicObjectsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "feature"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/dynamic_objects_cache.py", 
    "first_line": 6, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.IBattleDynamicObjectsCache.load

- Kind: method
- Signature: (self, arenaType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.IBattleDynamicObjectsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/dynamic_objects_cache.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.IBattleDynamicObjectsCache.unload

- Kind: method
- Signature: (self, arenaType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.IBattleDynamicObjectsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/dynamic_objects_cache.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.IBattleSessionProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "addArenaCtrl", 
    "addHitDirection", 
    "addViewComponent", 
    "arenaVisitor", 
    "battleCache", 
    "dynamic", 
    "exit", 
    "getArenaDP", 
    "getCtx", 
    "getExitResult", 
    "handleContexChatCommand", 
    "handleShortcutChatCommand", 
    "invalidateVehicleState", 
    "invitations", 
    "isReplayPlaying", 
    "movingToRespawnBase", 
    "onBattleSessionStart", 
    "onBattleSessionStop", 
    "onUpdateObservedVehicleData", 
    "registerViewComponents", 
    "registerViewComponentsCtrl", 
    "removeArenaCtrl", 
    "removeViewComponent", 
    "repairPointAction", 
    "sendRequest", 
    "setPlayerVehicle", 
    "setVehicleHealth", 
    "shared", 
    "start", 
    "startVehicleVisual", 
    "stop", 
    "stopVehicleVisual", 
    "switchToPostmortem", 
    "switchVehicle", 
    "updateAvatarPrivateStats", 
    "updateObservedVehicleData", 
    "updateVehicleEffects", 
    "updateVehicleQuickShellChanger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### arena_component_system.arena_equipment_component.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1018, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "hitDirYaw", 
      "attackerID", 
      "damage", 
      "isBlocked", 
      "critFlags", 
      "isHighExplosive", 
      "damagedID", 
      "attackReasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1087, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "componentID", 
      "component"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1034, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### arena_component_system.arena_equipment_component.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.arena_equipment_component.IBattleSessionProvider"
}

### arena_component_system.arena_equipment_component.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.arena_equipment_component.IBattleSessionProvider"
}

### arena_component_system.arena_equipment_component.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.arena_equipment_component.IBattleSessionProvider"
}

### arena_component_system.arena_equipment_component.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1046, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1014, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 998, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1042, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "state", 
      "value", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1071, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.arena_equipment_component.IBattleSessionProvider"
}

### arena_component_system.arena_equipment_component.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.arena_equipment_component.IBattleSessionProvider"
}

### arena_component_system.arena_equipment_component.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1067, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1030, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1026, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1022, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "componentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1038, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "repairPointIndex", 
      "action", 
      "nextActionTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback", 
      "allowDelay"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1002, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "vDesc"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1006, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "isPlayerVehicle", 
      "vehicleID", 
      "newHealth", 
      "attackerID", 
      "attackReasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1075, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.arena_equipment_component.IBattleSessionProvider"
}

### arena_component_system.arena_equipment_component.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1051, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vProxy", 
      "isImmediate"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1092, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1055, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "isPlayerVehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1096, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "noRespawnPossible", 
      "respawnAvailable"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1059, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1010, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stats"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1083, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "extraData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isActive"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1063, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.InspireArgs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

InspireArgs(isSourceVehicle, isInactivation, endTime, duration, primary, equipmentID)

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "duration", 
    "endTime", 
    "equipmentID", 
    "isInactivation", 
    "isSourceVehicle", 
    "primary"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### arena_component_system.arena_equipment_component.InspireArgs._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.InspireArgs", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.InspireArgs._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new InspireArgs object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.InspireArgs", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.InspireArgs._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new InspireArgs object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.InspireArgs", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### arena_component_system.arena_equipment_component.InspireArgs.duration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.arena_equipment_component.InspireArgs"
}

### arena_component_system.arena_equipment_component.InspireArgs.endTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.arena_equipment_component.InspireArgs"
}

### arena_component_system.arena_equipment_component.InspireArgs.equipmentID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.arena_equipment_component.InspireArgs"
}

### arena_component_system.arena_equipment_component.InspireArgs.isInactivation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.arena_equipment_component.InspireArgs"
}

### arena_component_system.arena_equipment_component.InspireArgs.isSourceVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.arena_equipment_component.InspireArgs"
}

### arena_component_system.arena_equipment_component.InspireArgs.primary

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.arena_equipment_component.InspireArgs"
}

### arena_component_system.arena_equipment_component.InspireArgsAdapter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "arena_component_system.arena_equipment_component.InspireArgs"
  ]
}

### arena_component_system.arena_equipment_component.LOG_ERROR_DEV

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 82015, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### arena_component_system.arena_equipment_component.RepairAffectComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_RepairAffectComponent__guiSessionProvider"
  ], 
  "bases": [
    "AffectComponent.AffectComponent"
  ]
}

### arena_component_system.arena_equipment_component.SmokeScreen

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_SmokeScreen__loadSmokeScreen", 
    "_SmokeScreen__stopSmokeScreen", 
    "activeVignetteEquipmentID", 
    "enableSmokePostEffect", 
    "renderSettings", 
    "stop", 
    "vignetteEnabled"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### arena_component_system.arena_equipment_component.SmokeScreen._SmokeScreen__loadSmokeScreen

- Kind: method
- Signature: (self, equipmentID, position, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.SmokeScreen", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "equipmentID", 
      "position", 
      "team"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/smoke_screen.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.SmokeScreen._SmokeScreen__stopSmokeScreen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.SmokeScreen", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/smoke_screen.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.SmokeScreen.enableSmokePostEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.SmokeScreen", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "enabled", 
      "smokeInfos"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/smoke_screen.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.SmokeScreen.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.arena_equipment_component.SmokeScreen", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/smoke_screen.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.TrapAffectComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_TrapAffectComponent__guiSessionProvider"
  ], 
  "bases": [
    "AffectComponent.AffectComponent"
  ]
}

### arena_component_system.arena_equipment_component.VEHICLE_VIEW_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 79, 
  "attribute_names": [
    "ADAPTATION_HEALTH_RESTORE", 
    "AGGRESSIVE_DETECTION", 
    "ALLY_SUPPORT", 
    "AOE_HEAL", 
    "AOE_INSPIRE", 
    "AOE_ZONE", 
    "AUTO_ROTATION", 
    "BERSERK", 
    "BERSERKER", 
    "BLIZZARD_ZONE", 
    "BURNOUT", 
    "BURNOUT_UNAVAILABLE_DUE_TO_BROKEN_ENGINE", 
    "BURNOUT_WARNING", 
    "CAPTURE_BLOCKED", 
    "CLIENT_ONLY", 
    "CONCENTRATION", 
    "CORRODING_SHOT", 
    "CREW_DEACTIVATED", 
    "CRUISE_MODE", 
    "DANGER_ZONE", 
    "DEATHZONE", 
    "DEATHZONE_TIMER", 
    "DEATH_INFO", 
    "DEBUFF", 
    "DESTROYED", 
    "DESTROY_TIMER", 
    "DEVICES", 
    "DOT_EFFECT", 
    "DUAL_GUN_CHARGER", 
    "DUAL_GUN_MODE", 
    "DUAL_GUN_STATE_UPDATED", 
    "FAST_RECHARGE", 
    "FIRE", 
    "FIRE_CIRCLE", 
    "FIRE_ZONE", 
    "FOG_ZONE", 
    "GUN_RELOAD_BOOST", 
    "HEALING", 
    "HEALTH", 
    "HUNTER", 
    "ILLUMINATION_FLARE_SPOTTED", 
    "INSPIRE", 
    "JUGGERNAUT", 
    "LOOT", 
    "LS_BUFF", 
    "LS_MAX_HEALTH", 
    "MAP_DEATH_ZONE", 
    "MARCH", 
    "PERSONAL_DEATHZONE", 
    "PLAYER_INFO", 
    "POINT_OF_INTEREST_STATE", 
    "POINT_OF_INTEREST_VEHICLE_STATE", 
    "PROGRESS_CIRCLE", 
    "RAIN_ZONE", 
    "RECOVERY", 
    "REPAIRING", 
    "REPAIR_POINT", 
    "RESPAWNING", 
    "RISKY_ATTACK_BUFF", 
    "RISKY_ATTACK_HEAL", 
    "SANDSTORM_ZONE", 
    "SCC_DISABLE_SHOT", 
    "SHOT_PASSION", 
    "SIEGE_MODE", 
    "SMOKE", 
    "SMOKE_ZONE", 
    "SNIPER", 
    "SPEED", 
    "STEALTH_RADAR", 
    "STUN", 
    "SURE_SHOT", 
    "SWITCHING", 
    "TARGET_DESIGNATOR", 
    "THUNDER_STRIKE", 
    "TORNADO_ZONE", 
    "UNDER_FIRE", 
    "VEHICLE_CHANGED", 
    "WARNING_ZONE", 
    "WEATHER_ZONES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### arena_component_system.arena_equipment_component._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### arena_component_system.arena_equipment_component.makeVehicleEntityMP

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/matrix_factory.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.arena_equipment_component.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### arena_component_system.arena_equipment_component.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### arena_component_system.arena_equipment_component.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### arena_component_system.arena_equipment_component.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- arena_component_system.arena_equipment_component.ArenaEquipmentComponent — DECLARES_METHOD → arena_component_system.arena_equipment_component.ArenaEquipmentComponent._ArenaEquipmentComponent__checkAffectComponent (Runtime class dictionary)
- arena_component_system.arena_equipment_component.ArenaEquipmentComponent — DECLARES_METHOD → arena_component_system.arena_equipment_component.ArenaEquipmentComponent._ArenaEquipmentComponent__doUpdateSmokePostEffect (Runtime class dictionary)
- arena_component_system.arena_equipment_component.ArenaEquipmentComponent — DECLARES_METHOD → arena_component_system.arena_equipment_component.ArenaEquipmentComponent._ArenaEquipmentComponent__evaluateEffectSourceData (Runtime class dictionary)
- arena_component_system.arena_equipment_component.ArenaEquipmentComponent — DECLARES_METHOD → arena_component_system.arena_equipment_component.ArenaEquipmentComponent._ArenaEquipmentComponent__evaluateExposedData (Runtime class dictionary)
- arena_component_system.arena_equipment_component.ArenaEquipmentComponent — DECLARES_METHOD → arena_component_system.arena_equipment_component.ArenaEquipmentComponent._ArenaEquipmentComponent__getMotor (Runtime class dictionary)
- arena_component_system.arena_equipment_component.ArenaEquipmentComponent — DECLARES_METHOD → arena_component_system.arena_equipment_component.ArenaEquipmentComponent._ArenaEquipmentComponent__onCameraChanged (Runtime class dictionary)
- arena_component_system.arena_equipment_component.ArenaEquipmentComponent — DECLARES_METHOD → arena_component_system.arena_equipment_component.ArenaEquipmentComponent._ArenaEquipmentComponent__onSmokeScreenUpdated (Runtime class dictionary)
- arena_component_system.arena_equipment_component.ArenaEquipmentComponent — DECLARES_METHOD → arena_component_system.arena_equipment_component.ArenaEquipmentComponent._ArenaEquipmentComponent__onVehicleStateUpdated (Runtime class dictionary)
- arena_component_system.arena_equipment_component.ArenaEquipmentComponent — DECLARES_METHOD → arena_component_system.arena_equipment_component.ArenaEquipmentComponent._ArenaEquipmentComponent__removeEffect (Runtime class dictionary)
- arena_component_system.arena_equipment_component.ArenaEquipmentComponent — DECLARES_METHOD → arena_component_system.arena_equipment_component.ArenaEquipmentComponent._ArenaEquipmentComponent__restartEffectData (Runtime class dictionary)
- arena_component_system.arena_equipment_component.ArenaEquipmentComponent — DECLARES_METHOD → arena_component_system.arena_equipment_component.ArenaEquipmentComponent._ArenaEquipmentComponent__subscribe (Runtime class dictionary)
- arena_component_system.arena_equipment_component.ArenaEquipmentComponent — DECLARES_METHOD → arena_component_system.arena_equipment_component.ArenaEquipmentComponent._ArenaEquipmentComponent__unsubscribe (Runtime class dictionary)
- arena_component_system.arena_equipment_component.ArenaEquipmentComponent — DECLARES_METHOD → arena_component_system.arena_equipment_component.ArenaEquipmentComponent._ArenaEquipmentComponent__updateExposedToEffect (Runtime class dictionary)
- arena_component_system.arena_equipment_component.ArenaEquipmentComponent — DECLARES_METHOD → arena_component_system.arena_equipment_component.ArenaEquipmentComponent._ArenaEquipmentComponent__updateSmokePostEffect (Runtime class dictionary)
- arena_component_system.arena_equipment_component.ArenaEquipmentComponent — DECLARES_METHOD → arena_component_system.arena_equipment_component.ArenaEquipmentComponent._updateEffectSource (Runtime class dictionary)
- arena_component_system.arena_equipment_component.ArenaEquipmentComponent — DECLARES_METHOD → arena_component_system.arena_equipment_component.ArenaEquipmentComponent.activate (Runtime class dictionary)
- arena_component_system.arena_equipment_component.ArenaEquipmentComponent — DECLARES_METHOD → arena_component_system.arena_equipment_component.ArenaEquipmentComponent.deactivate (Runtime class dictionary)
- arena_component_system.arena_equipment_component.ArenaEquipmentComponent — DECLARES_METHOD → arena_component_system.arena_equipment_component.ArenaEquipmentComponent.removeHealPoint (Runtime class dictionary)
- arena_component_system.arena_equipment_component.ArenaEquipmentComponent — DECLARES_METHOD → arena_component_system.arena_equipment_component.ArenaEquipmentComponent.removeInspire (Runtime class dictionary)
- arena_component_system.arena_equipment_component.ArenaEquipmentComponent — DECLARES_METHOD → arena_component_system.arena_equipment_component.ArenaEquipmentComponent.removeRepairPoint (Runtime class dictionary)
- arena_component_system.arena_equipment_component.ArenaEquipmentComponent — DECLARES_METHOD → arena_component_system.arena_equipment_component.ArenaEquipmentComponent.updateDebuff (Runtime class dictionary)
- arena_component_system.arena_equipment_component.ArenaEquipmentComponent — DECLARES_METHOD → arena_component_system.arena_equipment_component.ArenaEquipmentComponent.updateHealOverTime (Runtime class dictionary)
- arena_component_system.arena_equipment_component.ArenaEquipmentComponent — DECLARES_METHOD → arena_component_system.arena_equipment_component.ArenaEquipmentComponent.updateHealing (Runtime class dictionary)
- arena_component_system.arena_equipment_component.ArenaEquipmentComponent — DECLARES_METHOD → arena_component_system.arena_equipment_component.ArenaEquipmentComponent.updateHealingSource (Runtime class dictionary)
- arena_component_system.arena_equipment_component.ArenaEquipmentComponent — DECLARES_METHOD → arena_component_system.arena_equipment_component.ArenaEquipmentComponent.updateInspired (Runtime class dictionary)
- arena_component_system.arena_equipment_component.ArenaEquipmentComponent — DECLARES_METHOD → arena_component_system.arena_equipment_component.ArenaEquipmentComponent.updateInspiringSource (Runtime class dictionary)
- arena_component_system.arena_equipment_component.ArenaEquipmentComponent — INHERITS → arena_component_system.client_arena_component_system.ClientArenaComponent (Runtime class __bases__)
- arena_component_system.arena_equipment_component.ArenaEquipmentComponent — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- arena_component_system.arena_equipment_component.BattleRoyaleEquipments — INHERITS → __builtin__.object (Runtime class __bases__)
- arena_component_system.arena_equipment_component.CONST_CONTAINER — DECLARES_METHOD → arena_component_system.arena_equipment_component.CONST_CONTAINER.ALL (Runtime class dictionary)
- arena_component_system.arena_equipment_component.CONST_CONTAINER — DECLARES_METHOD → arena_component_system.arena_equipment_component.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- arena_component_system.arena_equipment_component.CONST_CONTAINER — DECLARES_METHOD → arena_component_system.arena_equipment_component.CONST_CONTAINER.getIterator (Runtime class dictionary)
- arena_component_system.arena_equipment_component.CONST_CONTAINER — DECLARES_METHOD → arena_component_system.arena_equipment_component.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- arena_component_system.arena_equipment_component.CONST_CONTAINER — DECLARES_METHOD → arena_component_system.arena_equipment_component.CONST_CONTAINER.hasKey (Runtime class dictionary)
- arena_component_system.arena_equipment_component.CONST_CONTAINER — DECLARES_METHOD → arena_component_system.arena_equipment_component.CONST_CONTAINER.hasValue (Runtime class dictionary)
- arena_component_system.arena_equipment_component.CONST_CONTAINER — INHERITS → __builtin__.object (Runtime class __bases__)
- arena_component_system.arena_equipment_component.CTRL_MODE_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- arena_component_system.arena_equipment_component.CallbackDelayer — DECLARES_METHOD → arena_component_system.arena_equipment_component.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- arena_component_system.arena_equipment_component.CallbackDelayer — DECLARES_METHOD → arena_component_system.arena_equipment_component.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- arena_component_system.arena_equipment_component.CallbackDelayer — DECLARES_METHOD → arena_component_system.arena_equipment_component.CallbackDelayer.delayCallback (Runtime class dictionary)
- arena_component_system.arena_equipment_component.CallbackDelayer — DECLARES_METHOD → arena_component_system.arena_equipment_component.CallbackDelayer.destroy (Runtime class dictionary)
- arena_component_system.arena_equipment_component.CallbackDelayer — DECLARES_METHOD → arena_component_system.arena_equipment_component.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- arena_component_system.arena_equipment_component.CallbackDelayer — DECLARES_METHOD → arena_component_system.arena_equipment_component.CallbackDelayer.stopCallback (Runtime class dictionary)
- arena_component_system.arena_equipment_component.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- arena_component_system.arena_equipment_component.ClientArenaComponent — DECLARES_METHOD → arena_component_system.arena_equipment_component.ClientArenaComponent.addSyncDataCallback (Runtime class dictionary)
- arena_component_system.arena_equipment_component.ClientArenaComponent — DECLARES_METHOD → arena_component_system.arena_equipment_component.ClientArenaComponent.destroy (Runtime class dictionary)
- arena_component_system.arena_equipment_component.ClientArenaComponent — DECLARES_METHOD → arena_component_system.arena_equipment_component.ClientArenaComponent.getSyncDataObjectData (Runtime class dictionary)
- arena_component_system.arena_equipment_component.ClientArenaComponent — DECLARES_METHOD → arena_component_system.arena_equipment_component.ClientArenaComponent.removeSyncDataCallback (Runtime class dictionary)
- arena_component_system.arena_equipment_component.ClientArenaComponent — DECLARES_METHOD → arena_component_system.arena_equipment_component.ClientArenaComponent.update (Runtime class dictionary)
- arena_component_system.arena_equipment_component.ClientArenaComponent — INHERITS → components_base.component.Component (Runtime class __bases__)
- arena_component_system.arena_equipment_component.EffectData — DECLARES_METHOD → arena_component_system.arena_equipment_component.EffectData._EffectData__invokeCallback (Runtime class dictionary)
- arena_component_system.arena_equipment_component.EffectData — DECLARES_METHOD → arena_component_system.arena_equipment_component.EffectData.cancelCallback (Runtime class dictionary)
- arena_component_system.arena_equipment_component.EffectData — DECLARES_METHOD → arena_component_system.arena_equipment_component.EffectData.destroy (Runtime class dictionary)
- arena_component_system.arena_equipment_component.EffectData — DECLARES_METHOD → arena_component_system.arena_equipment_component.EffectData.getNextPeriodAndStartTime (Runtime class dictionary)
- arena_component_system.arena_equipment_component.EffectData — DECLARES_METHOD → arena_component_system.arena_equipment_component.EffectData.setNextCallback (Runtime class dictionary)
- arena_component_system.arena_equipment_component.EffectData — DECLARES_METHOD → arena_component_system.arena_equipment_component.EffectData.updateTerrainCircle (Runtime class dictionary)
- arena_component_system.arena_equipment_component.EffectData — DECLARES_PROPERTY → arena_component_system.arena_equipment_component.EffectData.isActive (Runtime property descriptor)
- arena_component_system.arena_equipment_component.EffectData — INHERITS → __builtin__.object (Runtime class __bases__)
- arena_component_system.arena_equipment_component.Effect — DECLARES_METHOD → arena_component_system.arena_equipment_component.Effect.destroy (Runtime class dictionary)
- arena_component_system.arena_equipment_component.Effect — INHERITS → __builtin__.object (Runtime class __bases__)
- arena_component_system.arena_equipment_component.FEEDBACK_EVENT_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- arena_component_system.arena_equipment_component.FireCircleAffectComponent — INHERITS → AffectComponent.AffectComponent (Runtime class __bases__)
- arena_component_system.arena_equipment_component.HealPointArgsAdapter — INHERITS → arena_component_system.arena_equipment_component.HealPointArgs (Runtime class __bases__)
- arena_component_system.arena_equipment_component.HealPointArgs — DECLARES_METHOD → arena_component_system.arena_equipment_component.HealPointArgs._asdict (Runtime class dictionary)
- arena_component_system.arena_equipment_component.HealPointArgs — DECLARES_METHOD → arena_component_system.arena_equipment_component.HealPointArgs._make (Runtime class dictionary)
- arena_component_system.arena_equipment_component.HealPointArgs — DECLARES_METHOD → arena_component_system.arena_equipment_component.HealPointArgs._replace (Runtime class dictionary)
- arena_component_system.arena_equipment_component.HealPointArgs — DECLARES_PROPERTY → arena_component_system.arena_equipment_component.HealPointArgs.duration (Runtime property descriptor)
- arena_component_system.arena_equipment_component.HealPointArgs — DECLARES_PROPERTY → arena_component_system.arena_equipment_component.HealPointArgs.endTime (Runtime property descriptor)
- arena_component_system.arena_equipment_component.HealPointArgs — DECLARES_PROPERTY → arena_component_system.arena_equipment_component.HealPointArgs.isInactivation (Runtime property descriptor)
- arena_component_system.arena_equipment_component.HealPointArgs — DECLARES_PROPERTY → arena_component_system.arena_equipment_component.HealPointArgs.isSourceVehicle (Runtime property descriptor)
- arena_component_system.arena_equipment_component.HealPointArgs — DECLARES_PROPERTY → arena_component_system.arena_equipment_component.HealPointArgs.senderKey (Runtime property descriptor)
- arena_component_system.arena_equipment_component.HealPointArgs — INHERITS → __builtin__.tuple (Runtime class __bases__)
- arena_component_system.arena_equipment_component.IBattleDynamicObjectsCache — DECLARES_METHOD → arena_component_system.arena_equipment_component.IBattleDynamicObjectsCache.getConfig (Runtime class dictionary)
- arena_component_system.arena_equipment_component.IBattleDynamicObjectsCache — DECLARES_METHOD → arena_component_system.arena_equipment_component.IBattleDynamicObjectsCache.getFeaturesConfig (Runtime class dictionary)
- arena_component_system.arena_equipment_component.IBattleDynamicObjectsCache — DECLARES_METHOD → arena_component_system.arena_equipment_component.IBattleDynamicObjectsCache.load (Runtime class dictionary)
- arena_component_system.arena_equipment_component.IBattleDynamicObjectsCache — DECLARES_METHOD → arena_component_system.arena_equipment_component.IBattleDynamicObjectsCache.unload (Runtime class dictionary)
- arena_component_system.arena_equipment_component.IBattleDynamicObjectsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- arena_component_system.arena_equipment_component.IBattleSessionProvider — DECLARES_METHOD → arena_component_system.arena_equipment_component.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- arena_component_system.arena_equipment_component.IBattleSessionProvider — DECLARES_METHOD → arena_component_system.arena_equipment_component.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- arena_component_system.arena_equipment_component.IBattleSessionProvider — DECLARES_METHOD → arena_component_system.arena_equipment_component.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- arena_component_system.arena_equipment_component.IBattleSessionProvider — DECLARES_METHOD → arena_component_system.arena_equipment_component.IBattleSessionProvider.exit (Runtime class dictionary)
- arena_component_system.arena_equipment_component.IBattleSessionProvider — DECLARES_METHOD → arena_component_system.arena_equipment_component.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- arena_component_system.arena_equipment_component.IBattleSessionProvider — DECLARES_METHOD → arena_component_system.arena_equipment_component.IBattleSessionProvider.getCtx (Runtime class dictionary)
- arena_component_system.arena_equipment_component.IBattleSessionProvider — DECLARES_METHOD → arena_component_system.arena_equipment_component.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- arena_component_system.arena_equipment_component.IBattleSessionProvider — DECLARES_METHOD → arena_component_system.arena_equipment_component.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- arena_component_system.arena_equipment_component.IBattleSessionProvider — DECLARES_METHOD → arena_component_system.arena_equipment_component.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- arena_component_system.arena_equipment_component.IBattleSessionProvider — DECLARES_METHOD → arena_component_system.arena_equipment_component.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- arena_component_system.arena_equipment_component.IBattleSessionProvider — DECLARES_METHOD → arena_component_system.arena_equipment_component.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- arena_component_system.arena_equipment_component.IBattleSessionProvider — DECLARES_METHOD → arena_component_system.arena_equipment_component.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- arena_component_system.arena_equipment_component.IBattleSessionProvider — DECLARES_METHOD → arena_component_system.arena_equipment_component.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- arena_component_system.arena_equipment_component.IBattleSessionProvider — DECLARES_METHOD → arena_component_system.arena_equipment_component.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- arena_component_system.arena_equipment_component.IBattleSessionProvider — DECLARES_METHOD → arena_component_system.arena_equipment_component.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- arena_component_system.arena_equipment_component.IBattleSessionProvider — DECLARES_METHOD → arena_component_system.arena_equipment_component.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- arena_component_system.arena_equipment_component.IBattleSessionProvider — DECLARES_METHOD → arena_component_system.arena_equipment_component.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- arena_component_system.arena_equipment_component.IBattleSessionProvider — DECLARES_METHOD → arena_component_system.arena_equipment_component.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- arena_component_system.arena_equipment_component.IBattleSessionProvider — DECLARES_METHOD → arena_component_system.arena_equipment_component.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- arena_component_system.arena_equipment_component.IBattleSessionProvider — DECLARES_METHOD → arena_component_system.arena_equipment_component.IBattleSessionProvider.start (Runtime class dictionary)
- arena_component_system.arena_equipment_component.IBattleSessionProvider — DECLARES_METHOD → arena_component_system.arena_equipment_component.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- arena_component_system.arena_equipment_component.IBattleSessionProvider — DECLARES_METHOD → arena_component_system.arena_equipment_component.IBattleSessionProvider.stop (Runtime class dictionary)
- arena_component_system.arena_equipment_component.IBattleSessionProvider — DECLARES_METHOD → arena_component_system.arena_equipment_component.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- arena_component_system.arena_equipment_component.IBattleSessionProvider — DECLARES_METHOD → arena_component_system.arena_equipment_component.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- arena_component_system.arena_equipment_component.IBattleSessionProvider — DECLARES_METHOD → arena_component_system.arena_equipment_component.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- arena_component_system.arena_equipment_component.IBattleSessionProvider — DECLARES_METHOD → arena_component_system.arena_equipment_component.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- arena_component_system.arena_equipment_component.IBattleSessionProvider — DECLARES_METHOD → arena_component_system.arena_equipment_component.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- arena_component_system.arena_equipment_component.IBattleSessionProvider — DECLARES_METHOD → arena_component_system.arena_equipment_component.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- arena_component_system.arena_equipment_component.IBattleSessionProvider — DECLARES_METHOD → arena_component_system.arena_equipment_component.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- arena_component_system.arena_equipment_component.IBattleSessionProvider — DECLARES_PROPERTY → arena_component_system.arena_equipment_component.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- arena_component_system.arena_equipment_component.IBattleSessionProvider — DECLARES_PROPERTY → arena_component_system.arena_equipment_component.IBattleSessionProvider.battleCache (Runtime property descriptor)
- arena_component_system.arena_equipment_component.IBattleSessionProvider — DECLARES_PROPERTY → arena_component_system.arena_equipment_component.IBattleSessionProvider.dynamic (Runtime property descriptor)
- arena_component_system.arena_equipment_component.IBattleSessionProvider — DECLARES_PROPERTY → arena_component_system.arena_equipment_component.IBattleSessionProvider.invitations (Runtime property descriptor)
- arena_component_system.arena_equipment_component.IBattleSessionProvider — DECLARES_PROPERTY → arena_component_system.arena_equipment_component.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- arena_component_system.arena_equipment_component.IBattleSessionProvider — DECLARES_PROPERTY → arena_component_system.arena_equipment_component.IBattleSessionProvider.shared (Runtime property descriptor)
- arena_component_system.arena_equipment_component.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- arena_component_system.arena_equipment_component.InspireArgsAdapter — INHERITS → arena_component_system.arena_equipment_component.InspireArgs (Runtime class __bases__)
- arena_component_system.arena_equipment_component.InspireArgs — DECLARES_METHOD → arena_component_system.arena_equipment_component.InspireArgs._asdict (Runtime class dictionary)
- arena_component_system.arena_equipment_component.InspireArgs — DECLARES_METHOD → arena_component_system.arena_equipment_component.InspireArgs._make (Runtime class dictionary)
- arena_component_system.arena_equipment_component.InspireArgs — DECLARES_METHOD → arena_component_system.arena_equipment_component.InspireArgs._replace (Runtime class dictionary)
- arena_component_system.arena_equipment_component.InspireArgs — DECLARES_PROPERTY → arena_component_system.arena_equipment_component.InspireArgs.duration (Runtime property descriptor)
- arena_component_system.arena_equipment_component.InspireArgs — DECLARES_PROPERTY → arena_component_system.arena_equipment_component.InspireArgs.endTime (Runtime property descriptor)
- arena_component_system.arena_equipment_component.InspireArgs — DECLARES_PROPERTY → arena_component_system.arena_equipment_component.InspireArgs.equipmentID (Runtime property descriptor)
- arena_component_system.arena_equipment_component.InspireArgs — DECLARES_PROPERTY → arena_component_system.arena_equipment_component.InspireArgs.isInactivation (Runtime property descriptor)
- arena_component_system.arena_equipment_component.InspireArgs — DECLARES_PROPERTY → arena_component_system.arena_equipment_component.InspireArgs.isSourceVehicle (Runtime property descriptor)
- arena_component_system.arena_equipment_component.InspireArgs — DECLARES_PROPERTY → arena_component_system.arena_equipment_component.InspireArgs.primary (Runtime property descriptor)
- arena_component_system.arena_equipment_component.InspireArgs — INHERITS → __builtin__.tuple (Runtime class __bases__)
- arena_component_system.arena_equipment_component.RepairAffectComponent — INHERITS → AffectComponent.AffectComponent (Runtime class __bases__)
- arena_component_system.arena_equipment_component.SmokeScreen — DECLARES_METHOD → arena_component_system.arena_equipment_component.SmokeScreen._SmokeScreen__loadSmokeScreen (Runtime class dictionary)
- arena_component_system.arena_equipment_component.SmokeScreen — DECLARES_METHOD → arena_component_system.arena_equipment_component.SmokeScreen._SmokeScreen__stopSmokeScreen (Runtime class dictionary)
- arena_component_system.arena_equipment_component.SmokeScreen — DECLARES_METHOD → arena_component_system.arena_equipment_component.SmokeScreen.enableSmokePostEffect (Runtime class dictionary)
- arena_component_system.arena_equipment_component.SmokeScreen — DECLARES_METHOD → arena_component_system.arena_equipment_component.SmokeScreen.stop (Runtime class dictionary)
- arena_component_system.arena_equipment_component.SmokeScreen — INHERITS → __builtin__.object (Runtime class __bases__)
- arena_component_system.arena_equipment_component.TrapAffectComponent — INHERITS → AffectComponent.AffectComponent (Runtime class __bases__)
- arena_component_system.arena_equipment_component.VEHICLE_VIEW_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- arena_component_system.arena_equipment_component.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- arena_component_system.arena_equipment_component — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- arena_component_system.arena_equipment_component — IMPORTS → BigWorld (Runtime module namespace reference)
- arena_component_system.arena_equipment_component — IMPORTS → CGF (Runtime module namespace reference)
- arena_component_system.arena_equipment_component — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)
- arena_component_system.arena_equipment_component — IMPORTS → helpers.dependency (Runtime module namespace reference)
- arena_component_system.arena_equipment_component — IMPORTS → items.vehicles (Runtime module namespace reference)
- arena_component_system.arena_equipment_component — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:47:22Z | runtime_introspection | Read-only REPL inventory: 141 symbols and 140 relationships.
