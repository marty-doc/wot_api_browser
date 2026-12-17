# visual_script runtime API

- Module: visual_script
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:58Z
- Symbols: 83
- Resources: 0

## Runtime symbols

### visual_script

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "ASPECT", 
    "CGFGameObjectContext", 
    "CrewContext", 
    "PerkContext", 
    "PerkNotifyState", 
    "VSBlockRegistrar", 
    "ability_common", 
    "absolute_import", 
    "arena_blocks", 
    "balance", 
    "battle_hints_common", 
    "bitmask_blocks_common", 
    "block", 
    "cgf_blocks", 
    "command_flow", 
    "commendations_common", 
    "context", 
    "contexts", 
    "debug_manager_blocks", 
    "debug_manager_blocks_base", 
    "dependency", 
    "dictionary_blocks", 
    "entity_blocks", 
    "example", 
    "g_blockRegistrar", 
    "general", 
    "misc", 
    "multi_plan_provider", 
    "plan_holder", 
    "plan_tags", 
    "pve_battle_hud_blocks", 
    "qa_blocks", 
    "qa_education_blocks", 
    "registrar", 
    "slot_types", 
    "tunable_event_block", 
    "type", 
    "vehicle_blocks", 
    "vehicle_blocks_bases", 
    "vehicle_mechanics_blocks"
  ]
}

### visual_script.ASPECT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ALL", 
    "CLIENT", 
    "HANGAR", 
    "SERVER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script.CGFGameObjectContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getArena", 
    "getSelf", 
    "onGameObjectClick", 
    "onGameObjectHoverIn", 
    "onGameObjectHoverOut", 
    "onTriggerEvent"
  ], 
  "bases": [
    "visual_script.context.VScriptContext"
  ]
}

### visual_script.CGFGameObjectContext.getArena

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.CGFGameObjectContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script.CGFGameObjectContext.getSelf

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.CGFGameObjectContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script.CGFGameObjectContext.onGameObjectClick

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.CGFGameObjectContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script.CGFGameObjectContext.onGameObjectHoverIn

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.CGFGameObjectContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script.CGFGameObjectContext.onGameObjectHoverOut

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.CGFGameObjectContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script.CGFGameObjectContext.onTriggerEvent

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.CGFGameObjectContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script.CrewContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getIsActive", 
    "needTankmanUpdate", 
    "setAmmoChangeFactorForVehicle", 
    "tankmanStatusChangedEffect"
  ], 
  "bases": [
    "visual_script.contexts.perks_context.PerkContext"
  ]
}

### visual_script.CrewContext.getIsActive

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.CrewContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script.CrewContext.needTankmanUpdate

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.CrewContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script.CrewContext.setAmmoChangeFactorForVehicle

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.CrewContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script.CrewContext.tankmanStatusChangedEffect

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

tankmanStatusChangedEffect

Attributes JSON:
{
  "owner_class": "visual_script.CrewContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### visual_script.PerkContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 52, 
  "attribute_names": [
    "OnArenaOnBattleStart", 
    "OnEnemyDetected", 
    "OnInnerDeviceWasCrit", 
    "OnNoDamageShot", 
    "OnPerkRestarted", 
    "OnVehicleAssistIncrease", 
    "OnVehicleBlockDamage", 
    "OnVehicleChangeHealth", 
    "OnVehicleChangeShellsByClient", 
    "OnVehicleClipReload", 
    "OnVehicleDamageByEnemy", 
    "OnVehicleDeviceHealed", 
    "OnVehicleDeviceWasCrit", 
    "OnVehicleEquipmentActivated", 
    "OnVehicleEquipmentSwap", 
    "OnVehicleFireStarted", 
    "OnVehicleFireStopped", 
    "OnVehicleGunReloadFinished", 
    "OnVehicleInRange", 
    "OnVehicleOnTargetCrit", 
    "OnVehicleOnTargetKilled", 
    "OnVehicleRadioDistanceChange", 
    "OnVehicleShoot", 
    "OnVehicleShotDamagedEnemyVehicle", 
    "OnVehicleSixthSenseActivate", 
    "OnVehicleStartFwdMoving", 
    "OnVehicleStartMoving", 
    "OnVehicleStopFwdMoving", 
    "OnVehicleStopMoving", 
    "OnVehicleStun", 
    "OnVehicleStunOff", 
    "OnVehicleTankmanHealed", 
    "OnVehicleTankmanWasCrit", 
    "OnVehicleTotalDamageDealtIncrease", 
    "OnWitnessEnemyDamaged", 
    "addFactorModifier", 
    "dropAllPerkModifiers", 
    "getArena", 
    "getLevel", 
    "getPerkID", 
    "getSelf", 
    "getVehicle", 
    "getVehicleID", 
    "notifyOnClient", 
    "notifyOnClientRibbon", 
    "onVehicleDamageReceived", 
    "perkID", 
    "perkLevel", 
    "removeFactorModifiers", 
    "scopeID", 
    "setPerkLevel", 
    "vehicleID"
  ], 
  "bases": [
    "visual_script.context.VScriptContext"
  ]
}

### visual_script.PerkContext.OnArenaOnBattleStart

- Kind: method
- Signature: (self, *args_)
- Evidence: RUNTIME_INTROSPECTION

OnArenaOnBattleStart

Attributes JSON:
{
  "owner_class": "visual_script.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### visual_script.PerkContext.OnEnemyDetected

- Kind: method
- Signature: (self, *args_)
- Evidence: RUNTIME_INTROSPECTION

OnEnemyDetected

Attributes JSON:
{
  "owner_class": "visual_script.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### visual_script.PerkContext.OnInnerDeviceWasCrit

- Kind: method
- Signature: (self, *args_)
- Evidence: RUNTIME_INTROSPECTION

OnInnerDeviceWasCrit

Attributes JSON:
{
  "owner_class": "visual_script.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### visual_script.PerkContext.OnNoDamageShot

- Kind: method
- Signature: (self, *args_)
- Evidence: RUNTIME_INTROSPECTION

OnNoDamageShot

Attributes JSON:
{
  "owner_class": "visual_script.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### visual_script.PerkContext.OnPerkRestarted

- Kind: method
- Signature: (self, *args_)
- Evidence: RUNTIME_INTROSPECTION

OnPerkRestarted

Attributes JSON:
{
  "owner_class": "visual_script.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### visual_script.PerkContext.OnVehicleAssistIncrease

- Kind: method
- Signature: (self, *args_)
- Evidence: RUNTIME_INTROSPECTION

OnVehicleAssistIncrease

Attributes JSON:
{
  "owner_class": "visual_script.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### visual_script.PerkContext.OnVehicleBlockDamage

- Kind: method
- Signature: (self, *args_)
- Evidence: RUNTIME_INTROSPECTION

OnVehicleBlockDamage

Attributes JSON:
{
  "owner_class": "visual_script.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### visual_script.PerkContext.OnVehicleChangeHealth

- Kind: method
- Signature: (self, *args_)
- Evidence: RUNTIME_INTROSPECTION

OnVehicleChangeHealth

Attributes JSON:
{
  "owner_class": "visual_script.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### visual_script.PerkContext.OnVehicleChangeShellsByClient

- Kind: method
- Signature: (self, *args_)
- Evidence: RUNTIME_INTROSPECTION

OnVehicleChangeShellsByClient

Attributes JSON:
{
  "owner_class": "visual_script.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### visual_script.PerkContext.OnVehicleClipReload

- Kind: method
- Signature: (self, *args_)
- Evidence: RUNTIME_INTROSPECTION

OnVehicleClipReload

Attributes JSON:
{
  "owner_class": "visual_script.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### visual_script.PerkContext.OnVehicleDamageByEnemy

- Kind: method
- Signature: (self, *args_)
- Evidence: RUNTIME_INTROSPECTION

OnVehicleDamageByEnemy

Attributes JSON:
{
  "owner_class": "visual_script.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### visual_script.PerkContext.OnVehicleDeviceHealed

- Kind: method
- Signature: (self, *args_)
- Evidence: RUNTIME_INTROSPECTION

OnVehicleDeviceHealed

Attributes JSON:
{
  "owner_class": "visual_script.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### visual_script.PerkContext.OnVehicleDeviceWasCrit

- Kind: method
- Signature: (self, *args_)
- Evidence: RUNTIME_INTROSPECTION

OnVehicleDeviceWasCrit

Attributes JSON:
{
  "owner_class": "visual_script.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### visual_script.PerkContext.OnVehicleEquipmentActivated

- Kind: method
- Signature: (self, *args_)
- Evidence: RUNTIME_INTROSPECTION

OnVehicleEquipmentActivated

Attributes JSON:
{
  "owner_class": "visual_script.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### visual_script.PerkContext.OnVehicleEquipmentSwap

- Kind: method
- Signature: (self, *args_)
- Evidence: RUNTIME_INTROSPECTION

OnVehicleEquipmentSwap

Attributes JSON:
{
  "owner_class": "visual_script.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### visual_script.PerkContext.OnVehicleFireStarted

- Kind: method
- Signature: (self, *args_)
- Evidence: RUNTIME_INTROSPECTION

OnVehicleFireStarted

Attributes JSON:
{
  "owner_class": "visual_script.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### visual_script.PerkContext.OnVehicleFireStopped

- Kind: method
- Signature: (self, *args_)
- Evidence: RUNTIME_INTROSPECTION

OnVehicleFireStopped

Attributes JSON:
{
  "owner_class": "visual_script.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### visual_script.PerkContext.OnVehicleGunReloadFinished

- Kind: method
- Signature: (self, *args_)
- Evidence: RUNTIME_INTROSPECTION

OnVehicleGunReloadFinished

Attributes JSON:
{
  "owner_class": "visual_script.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### visual_script.PerkContext.OnVehicleInRange

- Kind: method
- Signature: (self, *args_)
- Evidence: RUNTIME_INTROSPECTION

OnVehicleInRange

Attributes JSON:
{
  "owner_class": "visual_script.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### visual_script.PerkContext.OnVehicleOnTargetCrit

- Kind: method
- Signature: (self, *args_)
- Evidence: RUNTIME_INTROSPECTION

OnVehicleOnTargetCrit

Attributes JSON:
{
  "owner_class": "visual_script.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### visual_script.PerkContext.OnVehicleOnTargetKilled

- Kind: method
- Signature: (self, *args_)
- Evidence: RUNTIME_INTROSPECTION

OnVehicleOnTargetKilled

Attributes JSON:
{
  "owner_class": "visual_script.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### visual_script.PerkContext.OnVehicleRadioDistanceChange

- Kind: method
- Signature: (self, *args_)
- Evidence: RUNTIME_INTROSPECTION

OnVehicleRadioDistanceChange

Attributes JSON:
{
  "owner_class": "visual_script.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### visual_script.PerkContext.OnVehicleShoot

- Kind: method
- Signature: (self, *args_)
- Evidence: RUNTIME_INTROSPECTION

OnVehicleShoot

Attributes JSON:
{
  "owner_class": "visual_script.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### visual_script.PerkContext.OnVehicleShotDamagedEnemyVehicle

- Kind: method
- Signature: (self, *args_)
- Evidence: RUNTIME_INTROSPECTION

OnVehicleShotDamagedEnemyVehicle

Attributes JSON:
{
  "owner_class": "visual_script.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### visual_script.PerkContext.OnVehicleSixthSenseActivate

- Kind: method
- Signature: (self, *args_)
- Evidence: RUNTIME_INTROSPECTION

OnVehicleSixthSenseActivate

Attributes JSON:
{
  "owner_class": "visual_script.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### visual_script.PerkContext.OnVehicleStartFwdMoving

- Kind: method
- Signature: (self, *args_)
- Evidence: RUNTIME_INTROSPECTION

OnVehicleStartFwdMoving

Attributes JSON:
{
  "owner_class": "visual_script.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### visual_script.PerkContext.OnVehicleStartMoving

- Kind: method
- Signature: (self, *args_)
- Evidence: RUNTIME_INTROSPECTION

OnVehicleStartMoving

Attributes JSON:
{
  "owner_class": "visual_script.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### visual_script.PerkContext.OnVehicleStopFwdMoving

- Kind: method
- Signature: (self, *args_)
- Evidence: RUNTIME_INTROSPECTION

OnVehicleStopFwdMoving

Attributes JSON:
{
  "owner_class": "visual_script.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### visual_script.PerkContext.OnVehicleStopMoving

- Kind: method
- Signature: (self, *args_)
- Evidence: RUNTIME_INTROSPECTION

OnVehicleStopMoving

Attributes JSON:
{
  "owner_class": "visual_script.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### visual_script.PerkContext.OnVehicleStun

- Kind: method
- Signature: (self, *args_)
- Evidence: RUNTIME_INTROSPECTION

OnVehicleStun

Attributes JSON:
{
  "owner_class": "visual_script.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### visual_script.PerkContext.OnVehicleStunOff

- Kind: method
- Signature: (self, *args_)
- Evidence: RUNTIME_INTROSPECTION

OnVehicleStunOff

Attributes JSON:
{
  "owner_class": "visual_script.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### visual_script.PerkContext.OnVehicleTankmanHealed

- Kind: method
- Signature: (self, *args_)
- Evidence: RUNTIME_INTROSPECTION

OnVehicleTankmanHealed

Attributes JSON:
{
  "owner_class": "visual_script.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### visual_script.PerkContext.OnVehicleTankmanWasCrit

- Kind: method
- Signature: (self, *args_)
- Evidence: RUNTIME_INTROSPECTION

OnVehicleTankmanWasCrit

Attributes JSON:
{
  "owner_class": "visual_script.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### visual_script.PerkContext.OnVehicleTotalDamageDealtIncrease

- Kind: method
- Signature: (self, *args_)
- Evidence: RUNTIME_INTROSPECTION

OnVehicleTotalDamageDealtIncrease

Attributes JSON:
{
  "owner_class": "visual_script.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### visual_script.PerkContext.OnWitnessEnemyDamaged

- Kind: method
- Signature: (self, *args_)
- Evidence: RUNTIME_INTROSPECTION

OnWitnessEnemyDamaged

Attributes JSON:
{
  "owner_class": "visual_script.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### visual_script.PerkContext.addFactorModifier

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script.PerkContext.dropAllPerkModifiers

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script.PerkContext.getArena

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script.PerkContext.getLevel

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script.PerkContext.getPerkID

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script.PerkContext.getSelf

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script.PerkContext.getVehicle

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script.PerkContext.getVehicleID

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script.PerkContext.notifyOnClient

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script.PerkContext.notifyOnClientRibbon

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script.PerkContext.onVehicleDamageReceived

- Kind: method
- Signature: (self, *args_)
- Evidence: RUNTIME_INTROSPECTION

onVehicleDamageReceived

Attributes JSON:
{
  "owner_class": "visual_script.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### visual_script.PerkContext.perkID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.PerkContext"
}

### visual_script.PerkContext.perkLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.PerkContext"
}

### visual_script.PerkContext.removeFactorModifiers

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script.PerkContext.scopeID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.PerkContext"
}

### visual_script.PerkContext.setPerkLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.PerkContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/contexts/perks_context.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.PerkContext.vehicleID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.PerkContext"
}

### visual_script.PerkNotifyState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "vs_enum", 
    "vs_name"
  ], 
  "bases": [
    "visual_script.type.VScriptEnum"
  ]
}

### visual_script.PerkNotifyState.vs_enum

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.PerkNotifyState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/contexts/perks_context.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.PerkNotifyState.vs_name

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.PerkNotifyState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/contexts/perks_context.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.VSBlockRegistrar

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "aspects", 
    "getBlocks", 
    "getContexts", 
    "getEnums", 
    "getStructs", 
    "getTypes", 
    "regBlock", 
    "regBlocksFromModule", 
    "regContext", 
    "regType", 
    "regTypesFromModule"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script.VSBlockRegistrar.aspects

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.VSBlockRegistrar"
}

### visual_script.VSBlockRegistrar.getBlocks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.VSBlockRegistrar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/registrar.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.VSBlockRegistrar.getContexts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.VSBlockRegistrar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/registrar.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.VSBlockRegistrar.getEnums

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.VSBlockRegistrar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/registrar.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.VSBlockRegistrar.getStructs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.VSBlockRegistrar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/registrar.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.VSBlockRegistrar.getTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.VSBlockRegistrar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/registrar.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.VSBlockRegistrar.regBlock

- Kind: method
- Signature: (self, block)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.VSBlockRegistrar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "block"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/registrar.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.VSBlockRegistrar.regBlocksFromModule

- Kind: method
- Signature: (self, module)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.VSBlockRegistrar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "module"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/registrar.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.VSBlockRegistrar.regContext

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.VSBlockRegistrar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/registrar.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.VSBlockRegistrar.regType

- Kind: method
- Signature: (self, cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.VSBlockRegistrar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/registrar.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.VSBlockRegistrar.regTypesFromModule

- Kind: method
- Signature: (self, module)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.VSBlockRegistrar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "module"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/registrar.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.g_blockRegistrar

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    {
      "name": "_domainBlocks", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_domainStructs", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_aspects", 
      "type": "__builtin__.set"
    }, 
    {
      "name": "_isEngineLoadContexts", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_isEngineLoadBlocks", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_isEngineLoadTypes", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_domainEnums", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_domainContexts", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_domainTypes", 
      "type": "__builtin__.list"
    }
  ], 
  "class": "visual_script.registrar.VSBlockRegistrar"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- visual_script.ASPECT — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.CGFGameObjectContext — DECLARES_METHOD → visual_script.CGFGameObjectContext.getArena (Runtime class dictionary)
- visual_script.CGFGameObjectContext — DECLARES_METHOD → visual_script.CGFGameObjectContext.getSelf (Runtime class dictionary)
- visual_script.CGFGameObjectContext — DECLARES_METHOD → visual_script.CGFGameObjectContext.onGameObjectClick (Runtime class dictionary)
- visual_script.CGFGameObjectContext — DECLARES_METHOD → visual_script.CGFGameObjectContext.onGameObjectHoverIn (Runtime class dictionary)
- visual_script.CGFGameObjectContext — DECLARES_METHOD → visual_script.CGFGameObjectContext.onGameObjectHoverOut (Runtime class dictionary)
- visual_script.CGFGameObjectContext — DECLARES_METHOD → visual_script.CGFGameObjectContext.onTriggerEvent (Runtime class dictionary)
- visual_script.CGFGameObjectContext — INHERITS → visual_script.context.VScriptContext (Runtime class __bases__)
- visual_script.CrewContext — DECLARES_METHOD → visual_script.CrewContext.getIsActive (Runtime class dictionary)
- visual_script.CrewContext — DECLARES_METHOD → visual_script.CrewContext.needTankmanUpdate (Runtime class dictionary)
- visual_script.CrewContext — DECLARES_METHOD → visual_script.CrewContext.setAmmoChangeFactorForVehicle (Runtime class dictionary)
- visual_script.CrewContext — DECLARES_METHOD → visual_script.CrewContext.tankmanStatusChangedEffect (Runtime class dictionary)
- visual_script.CrewContext — INHERITS → visual_script.contexts.perks_context.PerkContext (Runtime class __bases__)
- visual_script.PerkContext — DECLARES_METHOD → visual_script.PerkContext.OnArenaOnBattleStart (Runtime class dictionary)
- visual_script.PerkContext — DECLARES_METHOD → visual_script.PerkContext.OnEnemyDetected (Runtime class dictionary)
- visual_script.PerkContext — DECLARES_METHOD → visual_script.PerkContext.OnInnerDeviceWasCrit (Runtime class dictionary)
- visual_script.PerkContext — DECLARES_METHOD → visual_script.PerkContext.OnNoDamageShot (Runtime class dictionary)
- visual_script.PerkContext — DECLARES_METHOD → visual_script.PerkContext.OnPerkRestarted (Runtime class dictionary)
- visual_script.PerkContext — DECLARES_METHOD → visual_script.PerkContext.OnVehicleAssistIncrease (Runtime class dictionary)
- visual_script.PerkContext — DECLARES_METHOD → visual_script.PerkContext.OnVehicleBlockDamage (Runtime class dictionary)
- visual_script.PerkContext — DECLARES_METHOD → visual_script.PerkContext.OnVehicleChangeHealth (Runtime class dictionary)
- visual_script.PerkContext — DECLARES_METHOD → visual_script.PerkContext.OnVehicleChangeShellsByClient (Runtime class dictionary)
- visual_script.PerkContext — DECLARES_METHOD → visual_script.PerkContext.OnVehicleClipReload (Runtime class dictionary)
- visual_script.PerkContext — DECLARES_METHOD → visual_script.PerkContext.OnVehicleDamageByEnemy (Runtime class dictionary)
- visual_script.PerkContext — DECLARES_METHOD → visual_script.PerkContext.OnVehicleDeviceHealed (Runtime class dictionary)
- visual_script.PerkContext — DECLARES_METHOD → visual_script.PerkContext.OnVehicleDeviceWasCrit (Runtime class dictionary)
- visual_script.PerkContext — DECLARES_METHOD → visual_script.PerkContext.OnVehicleEquipmentActivated (Runtime class dictionary)
- visual_script.PerkContext — DECLARES_METHOD → visual_script.PerkContext.OnVehicleEquipmentSwap (Runtime class dictionary)
- visual_script.PerkContext — DECLARES_METHOD → visual_script.PerkContext.OnVehicleFireStarted (Runtime class dictionary)
- visual_script.PerkContext — DECLARES_METHOD → visual_script.PerkContext.OnVehicleFireStopped (Runtime class dictionary)
- visual_script.PerkContext — DECLARES_METHOD → visual_script.PerkContext.OnVehicleGunReloadFinished (Runtime class dictionary)
- visual_script.PerkContext — DECLARES_METHOD → visual_script.PerkContext.OnVehicleInRange (Runtime class dictionary)
- visual_script.PerkContext — DECLARES_METHOD → visual_script.PerkContext.OnVehicleOnTargetCrit (Runtime class dictionary)
- visual_script.PerkContext — DECLARES_METHOD → visual_script.PerkContext.OnVehicleOnTargetKilled (Runtime class dictionary)
- visual_script.PerkContext — DECLARES_METHOD → visual_script.PerkContext.OnVehicleRadioDistanceChange (Runtime class dictionary)
- visual_script.PerkContext — DECLARES_METHOD → visual_script.PerkContext.OnVehicleShoot (Runtime class dictionary)
- visual_script.PerkContext — DECLARES_METHOD → visual_script.PerkContext.OnVehicleShotDamagedEnemyVehicle (Runtime class dictionary)
- visual_script.PerkContext — DECLARES_METHOD → visual_script.PerkContext.OnVehicleSixthSenseActivate (Runtime class dictionary)
- visual_script.PerkContext — DECLARES_METHOD → visual_script.PerkContext.OnVehicleStartFwdMoving (Runtime class dictionary)
- visual_script.PerkContext — DECLARES_METHOD → visual_script.PerkContext.OnVehicleStartMoving (Runtime class dictionary)
- visual_script.PerkContext — DECLARES_METHOD → visual_script.PerkContext.OnVehicleStopFwdMoving (Runtime class dictionary)
- visual_script.PerkContext — DECLARES_METHOD → visual_script.PerkContext.OnVehicleStopMoving (Runtime class dictionary)
- visual_script.PerkContext — DECLARES_METHOD → visual_script.PerkContext.OnVehicleStun (Runtime class dictionary)
- visual_script.PerkContext — DECLARES_METHOD → visual_script.PerkContext.OnVehicleStunOff (Runtime class dictionary)
- visual_script.PerkContext — DECLARES_METHOD → visual_script.PerkContext.OnVehicleTankmanHealed (Runtime class dictionary)
- visual_script.PerkContext — DECLARES_METHOD → visual_script.PerkContext.OnVehicleTankmanWasCrit (Runtime class dictionary)
- visual_script.PerkContext — DECLARES_METHOD → visual_script.PerkContext.OnVehicleTotalDamageDealtIncrease (Runtime class dictionary)
- visual_script.PerkContext — DECLARES_METHOD → visual_script.PerkContext.OnWitnessEnemyDamaged (Runtime class dictionary)
- visual_script.PerkContext — DECLARES_METHOD → visual_script.PerkContext.addFactorModifier (Runtime class dictionary)
- visual_script.PerkContext — DECLARES_METHOD → visual_script.PerkContext.dropAllPerkModifiers (Runtime class dictionary)
- visual_script.PerkContext — DECLARES_METHOD → visual_script.PerkContext.getArena (Runtime class dictionary)
- visual_script.PerkContext — DECLARES_METHOD → visual_script.PerkContext.getLevel (Runtime class dictionary)
- visual_script.PerkContext — DECLARES_METHOD → visual_script.PerkContext.getPerkID (Runtime class dictionary)
- visual_script.PerkContext — DECLARES_METHOD → visual_script.PerkContext.getSelf (Runtime class dictionary)
- visual_script.PerkContext — DECLARES_METHOD → visual_script.PerkContext.getVehicle (Runtime class dictionary)
- visual_script.PerkContext — DECLARES_METHOD → visual_script.PerkContext.getVehicleID (Runtime class dictionary)
- visual_script.PerkContext — DECLARES_METHOD → visual_script.PerkContext.notifyOnClient (Runtime class dictionary)
- visual_script.PerkContext — DECLARES_METHOD → visual_script.PerkContext.notifyOnClientRibbon (Runtime class dictionary)
- visual_script.PerkContext — DECLARES_METHOD → visual_script.PerkContext.onVehicleDamageReceived (Runtime class dictionary)
- visual_script.PerkContext — DECLARES_METHOD → visual_script.PerkContext.removeFactorModifiers (Runtime class dictionary)
- visual_script.PerkContext — DECLARES_METHOD → visual_script.PerkContext.setPerkLevel (Runtime class dictionary)
- visual_script.PerkContext — DECLARES_PROPERTY → visual_script.PerkContext.perkID (Runtime property descriptor)
- visual_script.PerkContext — DECLARES_PROPERTY → visual_script.PerkContext.perkLevel (Runtime property descriptor)
- visual_script.PerkContext — DECLARES_PROPERTY → visual_script.PerkContext.scopeID (Runtime property descriptor)
- visual_script.PerkContext — DECLARES_PROPERTY → visual_script.PerkContext.vehicleID (Runtime property descriptor)
- visual_script.PerkContext — INHERITS → visual_script.context.VScriptContext (Runtime class __bases__)
- visual_script.PerkNotifyState — DECLARES_METHOD → visual_script.PerkNotifyState.vs_enum (Runtime class dictionary)
- visual_script.PerkNotifyState — DECLARES_METHOD → visual_script.PerkNotifyState.vs_name (Runtime class dictionary)
- visual_script.PerkNotifyState — INHERITS → visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script.VSBlockRegistrar — DECLARES_METHOD → visual_script.VSBlockRegistrar.getBlocks (Runtime class dictionary)
- visual_script.VSBlockRegistrar — DECLARES_METHOD → visual_script.VSBlockRegistrar.getContexts (Runtime class dictionary)
- visual_script.VSBlockRegistrar — DECLARES_METHOD → visual_script.VSBlockRegistrar.getEnums (Runtime class dictionary)
- visual_script.VSBlockRegistrar — DECLARES_METHOD → visual_script.VSBlockRegistrar.getStructs (Runtime class dictionary)
- visual_script.VSBlockRegistrar — DECLARES_METHOD → visual_script.VSBlockRegistrar.getTypes (Runtime class dictionary)
- visual_script.VSBlockRegistrar — DECLARES_METHOD → visual_script.VSBlockRegistrar.regBlock (Runtime class dictionary)
- visual_script.VSBlockRegistrar — DECLARES_METHOD → visual_script.VSBlockRegistrar.regBlocksFromModule (Runtime class dictionary)
- visual_script.VSBlockRegistrar — DECLARES_METHOD → visual_script.VSBlockRegistrar.regContext (Runtime class dictionary)
- visual_script.VSBlockRegistrar — DECLARES_METHOD → visual_script.VSBlockRegistrar.regType (Runtime class dictionary)
- visual_script.VSBlockRegistrar — DECLARES_METHOD → visual_script.VSBlockRegistrar.regTypesFromModule (Runtime class dictionary)
- visual_script.VSBlockRegistrar — DECLARES_PROPERTY → visual_script.VSBlockRegistrar.aspects (Runtime property descriptor)
- visual_script.VSBlockRegistrar — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script — EXPOSES_RUNTIME_INSTANCE → visual_script.registrar.VSBlockRegistrar (Instance found in module global namespace)
- visual_script — IMPORTS → visual_script.ability_common (Runtime module namespace reference)
- visual_script — IMPORTS → visual_script.arena_blocks (Runtime module namespace reference)
- visual_script — IMPORTS → visual_script.balance (Runtime module namespace reference)
- visual_script — IMPORTS → visual_script.battle_hints_common (Runtime module namespace reference)
- visual_script — IMPORTS → visual_script.bitmask_blocks_common (Runtime module namespace reference)
- visual_script — IMPORTS → visual_script.block (Runtime module namespace reference)
- visual_script — IMPORTS → visual_script.cgf_blocks (Runtime module namespace reference)
- visual_script — IMPORTS → visual_script.command_flow (Runtime module namespace reference)
- visual_script — IMPORTS → visual_script.commendations_common (Runtime module namespace reference)
- visual_script — IMPORTS → visual_script.context (Runtime module namespace reference)
- visual_script — IMPORTS → visual_script.contexts (Runtime module namespace reference)
- visual_script — IMPORTS → visual_script.debug_manager_blocks (Runtime module namespace reference)
- visual_script — IMPORTS → visual_script.debug_manager_blocks_base (Runtime module namespace reference)
- visual_script — IMPORTS → visual_script.dependency (Runtime module namespace reference)
- visual_script — IMPORTS → visual_script.dictionary_blocks (Runtime module namespace reference)
- visual_script — IMPORTS → visual_script.entity_blocks (Runtime module namespace reference)
- visual_script — IMPORTS → visual_script.example (Runtime module namespace reference)
- visual_script — IMPORTS → visual_script.general (Runtime module namespace reference)
- visual_script — IMPORTS → visual_script.misc (Runtime module namespace reference)
- visual_script — IMPORTS → visual_script.multi_plan_provider (Runtime module namespace reference)
- visual_script — IMPORTS → visual_script.plan_holder (Runtime module namespace reference)
- visual_script — IMPORTS → visual_script.plan_tags (Runtime module namespace reference)
- visual_script — IMPORTS → visual_script.pve_battle_hud_blocks (Runtime module namespace reference)
- visual_script — IMPORTS → visual_script.qa_blocks (Runtime module namespace reference)
- visual_script — IMPORTS → visual_script.qa_education_blocks (Runtime module namespace reference)
- visual_script — IMPORTS → visual_script.registrar (Runtime module namespace reference)
- visual_script — IMPORTS → visual_script.slot_types (Runtime module namespace reference)
- visual_script — IMPORTS → visual_script.tunable_event_block (Runtime module namespace reference)
- visual_script — IMPORTS → visual_script.type (Runtime module namespace reference)
- visual_script — IMPORTS → visual_script.vehicle_blocks (Runtime module namespace reference)
- visual_script — IMPORTS → visual_script.vehicle_blocks_bases (Runtime module namespace reference)
- visual_script — IMPORTS → visual_script.vehicle_mechanics_blocks (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:58Z | runtime_introspection | Read-only REPL inventory: 83 symbols and 114 relationships.
