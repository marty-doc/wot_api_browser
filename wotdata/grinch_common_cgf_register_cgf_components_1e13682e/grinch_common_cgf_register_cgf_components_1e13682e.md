# grinch_common.cgf.register_cgf_components runtime API

- Module: grinch_common.cgf.register_cgf_components
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:04:57Z
- Symbols: 77
- Resources: 0

## Runtime symbols

### grinch_common.cgf.register_cgf_components

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 56, 
  "attribute_names": [
    "AwaitingFreezingComponent", 
    "BigPresentDeliverableComponent", 
    "DeliveredPresentComponent", 
    "ExplosionAreaTriggerComponent", 
    "GrinchAnnouncementCooldownComponent", 
    "GrinchBaseTurretComponent", 
    "GrinchBaseTurretSpawnTarget", 
    "GrinchBigPresentSpawnTarget", 
    "GrinchBotSpawnTarget", 
    "GrinchCaptureRewardSpawnTarget", 
    "GrinchChainedActivationComponent", 
    "GrinchChainedActivationControllerComponent", 
    "GrinchCommonCGFSystems", 
    "GrinchDefenceTurretEmplacement", 
    "GrinchFreezingConfigComponent", 
    "GrinchFreezingTriggerComponent", 
    "GrinchHealZoneConfigComponent", 
    "GrinchHealZoneTriggerComponent", 
    "GrinchHealingBaseComponent", 
    "GrinchMissileCollisionComponent", 
    "GrinchMissileLauncherComponent", 
    "GrinchMissileLauncherStateComponent", 
    "GrinchNavmeshPositionHolderComponent", 
    "GrinchNavmeshPositionTrackerComponent", 
    "GrinchPointPenalty", 
    "GrinchPresentCenterSpawnTarget", 
    "GrinchPresentCoreSpawnTarget", 
    "GrinchPresentEarlygameSpawnTarget", 
    "GrinchPresentEarlygameSpawnTargetA", 
    "GrinchPresentEarlygameSpawnTargetB", 
    "GrinchPresentEarlygameSpawnTargetC", 
    "GrinchPresentInAbyss", 
    "GrinchPresentIslandSpawnTarget", 
    "GrinchPresentLategameSpawnTarget", 
    "GrinchPresentMidgameSpawnTarget", 
    "GrinchPresentOutskirtSpawnTarget", 
    "GrinchSnowstormTarget", 
    "GrinchSnowstormTriggerComponent", 
    "GrinchSonarComponent", 
    "GrinchSonarTriggerComponent", 
    "GrinchTeamComponent", 
    "GrinchTrackerComponent", 
    "GrinchVulnerabilityConfigComponent", 
    "HomebaseComponent", 
    "IsAtHealBaseComponent", 
    "IsAtHomebaseComponent", 
    "MissilePivotPoint", 
    "OnMissileDisappearComponent", 
    "PresentDeliverableComponent", 
    "PresentDeliveryAreaTriggerComponent", 
    "PresentPickupAreaTriggerComponent", 
    "PresentSunflowerHolder", 
    "PresentSunflowerSeed", 
    "StolenPresentsComponent", 
    "absolute_import", 
    "registerModule"
  ]
}

### grinch_common.cgf.register_cgf_components.AwaitingFreezingComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "addAttacker", 
    "category", 
    "cleanup", 
    "domain", 
    "editorTitle", 
    "extractAttackers", 
    "getAttackersData", 
    "getCreationTime", 
    "getCurrentAttacker", 
    "hasAttackers", 
    "isValid", 
    "iterAttackersData", 
    "removeAttacker"
  ], 
  "bases": [
    "grinch_common.grinch_freezer.IAttacked"
  ]
}

### grinch_common.cgf.register_cgf_components.AwaitingFreezingComponent.addAttacker

- Kind: method
- Signature: (self, attackerId, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.cgf.register_cgf_components.AwaitingFreezingComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "attackerId", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/common/grinch_common/cgf/freezing.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_common.cgf.register_cgf_components.AwaitingFreezingComponent.cleanup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.cgf.register_cgf_components.AwaitingFreezingComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/common/grinch_common/cgf/freezing.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_common.cgf.register_cgf_components.AwaitingFreezingComponent.extractAttackers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.cgf.register_cgf_components.AwaitingFreezingComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/common/grinch_common/cgf/freezing.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_common.cgf.register_cgf_components.AwaitingFreezingComponent.getAttackersData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.cgf.register_cgf_components.AwaitingFreezingComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/common/grinch_common/cgf/freezing.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_common.cgf.register_cgf_components.AwaitingFreezingComponent.getCreationTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.cgf.register_cgf_components.AwaitingFreezingComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/common/grinch_common/cgf/freezing.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_common.cgf.register_cgf_components.AwaitingFreezingComponent.getCurrentAttacker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.cgf.register_cgf_components.AwaitingFreezingComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/common/grinch_common/cgf/freezing.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_common.cgf.register_cgf_components.AwaitingFreezingComponent.hasAttackers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.cgf.register_cgf_components.AwaitingFreezingComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/common/grinch_common/cgf/freezing.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_common.cgf.register_cgf_components.AwaitingFreezingComponent.isValid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.cgf.register_cgf_components.AwaitingFreezingComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/common/grinch_common/cgf/freezing.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_common.cgf.register_cgf_components.AwaitingFreezingComponent.iterAttackersData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.cgf.register_cgf_components.AwaitingFreezingComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "grinch/scripts/common/grinch_common/cgf/freezing.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_common.cgf.register_cgf_components.AwaitingFreezingComponent.removeAttacker

- Kind: method
- Signature: (self, attackerId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.cgf.register_cgf_components.AwaitingFreezingComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attackerId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/common/grinch_common/cgf/freezing.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_common.cgf.register_cgf_components.BigPresentDeliverableComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "amount", 
    "editorTitle"
  ], 
  "bases": [
    "grinch_common.cgf.presents.DeliverableComponent"
  ]
}

### grinch_common.cgf.register_cgf_components.DeliveredPresentComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "amount", 
    "base", 
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.register_cgf_components.ExplosionAreaTriggerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "maxDamage", 
    "maxDamageRange", 
    "minDamage", 
    "ownerID", 
    "trigger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.register_cgf_components.GrinchAnnouncementCooldownComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.register_cgf_components.GrinchBaseTurretComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "category", 
    "domain", 
    "editor", 
    "editorTitle", 
    "pointName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.register_cgf_components.GrinchBaseTurretSpawnTarget

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "category", 
    "domain", 
    "editor", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.register_cgf_components.GrinchBigPresentSpawnTarget

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.register_cgf_components.GrinchBotSpawnTarget

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.register_cgf_components.GrinchCaptureRewardSpawnTarget

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.register_cgf_components.GrinchChainedActivationComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "order"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.register_cgf_components.GrinchChainedActivationControllerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "category", 
    "domain", 
    "duration", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.register_cgf_components.GrinchCommonCGFSystems

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### grinch_common.cgf.register_cgf_components.GrinchDefenceTurretEmplacement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.register_cgf_components.GrinchFreezingConfigComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "category", 
    "debuffDuration", 
    "domain", 
    "editorTitle", 
    "factorNames", 
    "factorOperations", 
    "factorValues", 
    "freezeDamage", 
    "freezingTime", 
    "getFactorFullData", 
    "ownerVehId", 
    "team"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.register_cgf_components.GrinchFreezingConfigComponent.getFactorFullData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.cgf.register_cgf_components.GrinchFreezingConfigComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/common/grinch_common/cgf/freezing.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_common.cgf.register_cgf_components.GrinchFreezingTriggerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "trigger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.register_cgf_components.GrinchHealZoneConfigComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "blockers", 
    "category", 
    "domain", 
    "editorTitle", 
    "factorNames", 
    "factorOperations", 
    "factorValues", 
    "getFactors", 
    "healAmount", 
    "ownerID", 
    "team"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.register_cgf_components.GrinchHealZoneConfigComponent.getFactors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.cgf.register_cgf_components.GrinchHealZoneConfigComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/common/grinch_common/cgf/heal_ability.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_common.cgf.register_cgf_components.GrinchHealZoneTriggerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "addAffectedVehicle", 
    "affectedVehicles", 
    "category", 
    "domain", 
    "editorTitle", 
    "removeAffectedVehicle", 
    "trigger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.register_cgf_components.GrinchHealZoneTriggerComponent.addAffectedVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.cgf.register_cgf_components.GrinchHealZoneTriggerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/common/grinch_common/cgf/heal_ability.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_common.cgf.register_cgf_components.GrinchHealZoneTriggerComponent.affectedVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.cgf.register_cgf_components.GrinchHealZoneTriggerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "grinch/scripts/common/grinch_common/cgf/heal_ability.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_common.cgf.register_cgf_components.GrinchHealZoneTriggerComponent.removeAffectedVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.cgf.register_cgf_components.GrinchHealZoneTriggerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/common/grinch_common/cgf/heal_ability.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_common.cgf.register_cgf_components.GrinchHealingBaseComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "trigger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.register_cgf_components.GrinchMissileCollisionComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.register_cgf_components.GrinchMissileLauncherComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "category", 
    "currentState", 
    "domain", 
    "editorTitle", 
    "setState", 
    "updateVisual"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.register_cgf_components.GrinchMissileLauncherComponent.setState

- Kind: method
- Signature: (self, go, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.cgf.register_cgf_components.GrinchMissileLauncherComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "go", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/common/grinch_common/cgf/missiles.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_common.cgf.register_cgf_components.GrinchMissileLauncherComponent.updateVisual

- Kind: method
- Signature: (self, go, targetingComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.cgf.register_cgf_components.GrinchMissileLauncherComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "go", 
      "targetingComponent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/common/grinch_common/cgf/missiles.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_common.cgf.register_cgf_components.GrinchMissileLauncherStateComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "state"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.register_cgf_components.GrinchNavmeshPositionHolderComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "girth", 
    "holderVehicleID", 
    "lastActualPosition", 
    "lastNavmeshValidPosition"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.register_cgf_components.GrinchNavmeshPositionTrackerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "girth", 
    "lastNavmeshValidPosition"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.register_cgf_components.GrinchPointPenalty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "points"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.register_cgf_components.GrinchPresentCenterSpawnTarget

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.register_cgf_components.GrinchPresentCoreSpawnTarget

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.register_cgf_components.GrinchPresentEarlygameSpawnTarget

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.register_cgf_components.GrinchPresentEarlygameSpawnTargetA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.register_cgf_components.GrinchPresentEarlygameSpawnTargetB

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.register_cgf_components.GrinchPresentEarlygameSpawnTargetC

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.register_cgf_components.GrinchPresentInAbyss

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.register_cgf_components.GrinchPresentIslandSpawnTarget

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.register_cgf_components.GrinchPresentLategameSpawnTarget

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.register_cgf_components.GrinchPresentMidgameSpawnTarget

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.register_cgf_components.GrinchPresentOutskirtSpawnTarget

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.register_cgf_components.GrinchSnowstormTarget

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.register_cgf_components.GrinchSnowstormTriggerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "trigger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.register_cgf_components.GrinchSonarComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.register_cgf_components.GrinchSonarTriggerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "trigger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.register_cgf_components.GrinchTeamComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "team"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.register_cgf_components.GrinchTrackerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.register_cgf_components.GrinchVulnerabilityConfigComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "activationDelay", 
    "blockers", 
    "category", 
    "debuffDuration", 
    "domain", 
    "editorTitle", 
    "ownerId", 
    "receivedDamageFactor", 
    "startingDamage", 
    "team"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.register_cgf_components.HomebaseComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "team"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.register_cgf_components.IsAtHealBaseComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.register_cgf_components.IsAtHomebaseComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "base", 
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.register_cgf_components.MissilePivotPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.register_cgf_components.OnMissileDisappearComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "editorTitle", 
    "linkedComponent", 
    "prefab", 
    "useTransform"
  ], 
  "bases": [
    "grinch_common.cgf.common_components.OnLinkedDisappearPrefabSpawner"
  ]
}

### grinch_common.cgf.register_cgf_components.PresentDeliverableComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "amount", 
    "editorTitle"
  ], 
  "bases": [
    "grinch_common.cgf.presents.DeliverableComponent"
  ]
}

### grinch_common.cgf.register_cgf_components.PresentDeliveryAreaTriggerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "trigger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.register_cgf_components.PresentPickupAreaTriggerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "trigger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.register_cgf_components.PresentSunflowerHolder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "acquire", 
    "category", 
    "count", 
    "domain", 
    "editorTitle", 
    "radius", 
    "release"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.register_cgf_components.PresentSunflowerHolder.acquire

- Kind: method
- Signature: (self, root)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.cgf.register_cgf_components.PresentSunflowerHolder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "root"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/common/grinch_common/cgf/presents.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_common.cgf.register_cgf_components.PresentSunflowerHolder.release

- Kind: method
- Signature: (self, pos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.cgf.register_cgf_components.PresentSunflowerHolder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pos"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/common/grinch_common/cgf/presents.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_common.cgf.register_cgf_components.PresentSunflowerSeed

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.register_cgf_components.StolenPresentsComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "amount", 
    "amountBig", 
    "category", 
    "domain", 
    "editorTitle", 
    "increment", 
    "incrementBig"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.register_cgf_components.StolenPresentsComponent.increment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.cgf.register_cgf_components.StolenPresentsComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/common/grinch_common/cgf/presents.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_common.cgf.register_cgf_components.StolenPresentsComponent.incrementBig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.cgf.register_cgf_components.StolenPresentsComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/common/grinch_common/cgf/presents.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_common.cgf.register_cgf_components.registerModule

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

registerModule(arg0: BW::ScriptType) -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "registerModule(arg0: BW::ScriptType) -> None\n", 
    "kind": "native_callable"
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- grinch_common.cgf.register_cgf_components.AwaitingFreezingComponent — DECLARES_METHOD → grinch_common.cgf.register_cgf_components.AwaitingFreezingComponent.addAttacker (Runtime class dictionary)
- grinch_common.cgf.register_cgf_components.AwaitingFreezingComponent — DECLARES_METHOD → grinch_common.cgf.register_cgf_components.AwaitingFreezingComponent.cleanup (Runtime class dictionary)
- grinch_common.cgf.register_cgf_components.AwaitingFreezingComponent — DECLARES_METHOD → grinch_common.cgf.register_cgf_components.AwaitingFreezingComponent.extractAttackers (Runtime class dictionary)
- grinch_common.cgf.register_cgf_components.AwaitingFreezingComponent — DECLARES_METHOD → grinch_common.cgf.register_cgf_components.AwaitingFreezingComponent.getAttackersData (Runtime class dictionary)
- grinch_common.cgf.register_cgf_components.AwaitingFreezingComponent — DECLARES_METHOD → grinch_common.cgf.register_cgf_components.AwaitingFreezingComponent.getCreationTime (Runtime class dictionary)
- grinch_common.cgf.register_cgf_components.AwaitingFreezingComponent — DECLARES_METHOD → grinch_common.cgf.register_cgf_components.AwaitingFreezingComponent.getCurrentAttacker (Runtime class dictionary)
- grinch_common.cgf.register_cgf_components.AwaitingFreezingComponent — DECLARES_METHOD → grinch_common.cgf.register_cgf_components.AwaitingFreezingComponent.hasAttackers (Runtime class dictionary)
- grinch_common.cgf.register_cgf_components.AwaitingFreezingComponent — DECLARES_METHOD → grinch_common.cgf.register_cgf_components.AwaitingFreezingComponent.isValid (Runtime class dictionary)
- grinch_common.cgf.register_cgf_components.AwaitingFreezingComponent — DECLARES_METHOD → grinch_common.cgf.register_cgf_components.AwaitingFreezingComponent.iterAttackersData (Runtime class dictionary)
- grinch_common.cgf.register_cgf_components.AwaitingFreezingComponent — DECLARES_METHOD → grinch_common.cgf.register_cgf_components.AwaitingFreezingComponent.removeAttacker (Runtime class dictionary)
- grinch_common.cgf.register_cgf_components.AwaitingFreezingComponent — INHERITS → grinch_common.grinch_freezer.IAttacked (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.BigPresentDeliverableComponent — INHERITS → grinch_common.cgf.presents.DeliverableComponent (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.DeliveredPresentComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.ExplosionAreaTriggerComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.GrinchAnnouncementCooldownComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.GrinchBaseTurretComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.GrinchBaseTurretSpawnTarget — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.GrinchBigPresentSpawnTarget — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.GrinchBotSpawnTarget — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.GrinchCaptureRewardSpawnTarget — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.GrinchChainedActivationComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.GrinchChainedActivationControllerComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.GrinchDefenceTurretEmplacement — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.GrinchFreezingConfigComponent — DECLARES_METHOD → grinch_common.cgf.register_cgf_components.GrinchFreezingConfigComponent.getFactorFullData (Runtime class dictionary)
- grinch_common.cgf.register_cgf_components.GrinchFreezingConfigComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.GrinchFreezingTriggerComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.GrinchHealZoneConfigComponent — DECLARES_METHOD → grinch_common.cgf.register_cgf_components.GrinchHealZoneConfigComponent.getFactors (Runtime class dictionary)
- grinch_common.cgf.register_cgf_components.GrinchHealZoneConfigComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.GrinchHealZoneTriggerComponent — DECLARES_METHOD → grinch_common.cgf.register_cgf_components.GrinchHealZoneTriggerComponent.addAffectedVehicle (Runtime class dictionary)
- grinch_common.cgf.register_cgf_components.GrinchHealZoneTriggerComponent — DECLARES_METHOD → grinch_common.cgf.register_cgf_components.GrinchHealZoneTriggerComponent.affectedVehicles (Runtime class dictionary)
- grinch_common.cgf.register_cgf_components.GrinchHealZoneTriggerComponent — DECLARES_METHOD → grinch_common.cgf.register_cgf_components.GrinchHealZoneTriggerComponent.removeAffectedVehicle (Runtime class dictionary)
- grinch_common.cgf.register_cgf_components.GrinchHealZoneTriggerComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.GrinchHealingBaseComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.GrinchMissileCollisionComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.GrinchMissileLauncherComponent — DECLARES_METHOD → grinch_common.cgf.register_cgf_components.GrinchMissileLauncherComponent.setState (Runtime class dictionary)
- grinch_common.cgf.register_cgf_components.GrinchMissileLauncherComponent — DECLARES_METHOD → grinch_common.cgf.register_cgf_components.GrinchMissileLauncherComponent.updateVisual (Runtime class dictionary)
- grinch_common.cgf.register_cgf_components.GrinchMissileLauncherComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.GrinchMissileLauncherStateComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.GrinchNavmeshPositionHolderComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.GrinchNavmeshPositionTrackerComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.GrinchPointPenalty — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.GrinchPresentCenterSpawnTarget — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.GrinchPresentCoreSpawnTarget — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.GrinchPresentEarlygameSpawnTargetA — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.GrinchPresentEarlygameSpawnTargetB — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.GrinchPresentEarlygameSpawnTargetC — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.GrinchPresentEarlygameSpawnTarget — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.GrinchPresentInAbyss — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.GrinchPresentIslandSpawnTarget — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.GrinchPresentLategameSpawnTarget — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.GrinchPresentMidgameSpawnTarget — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.GrinchPresentOutskirtSpawnTarget — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.GrinchSnowstormTarget — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.GrinchSnowstormTriggerComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.GrinchSonarComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.GrinchSonarTriggerComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.GrinchTeamComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.GrinchTrackerComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.GrinchVulnerabilityConfigComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.HomebaseComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.IsAtHealBaseComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.IsAtHomebaseComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.MissilePivotPoint — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.OnMissileDisappearComponent — INHERITS → grinch_common.cgf.common_components.OnLinkedDisappearPrefabSpawner (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.PresentDeliverableComponent — INHERITS → grinch_common.cgf.presents.DeliverableComponent (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.PresentDeliveryAreaTriggerComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.PresentPickupAreaTriggerComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.PresentSunflowerHolder — DECLARES_METHOD → grinch_common.cgf.register_cgf_components.PresentSunflowerHolder.acquire (Runtime class dictionary)
- grinch_common.cgf.register_cgf_components.PresentSunflowerHolder — DECLARES_METHOD → grinch_common.cgf.register_cgf_components.PresentSunflowerHolder.release (Runtime class dictionary)
- grinch_common.cgf.register_cgf_components.PresentSunflowerHolder — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.PresentSunflowerSeed — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.StolenPresentsComponent — DECLARES_METHOD → grinch_common.cgf.register_cgf_components.StolenPresentsComponent.increment (Runtime class dictionary)
- grinch_common.cgf.register_cgf_components.StolenPresentsComponent — DECLARES_METHOD → grinch_common.cgf.register_cgf_components.StolenPresentsComponent.incrementBig (Runtime class dictionary)
- grinch_common.cgf.register_cgf_components.StolenPresentsComponent — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:04:57Z | runtime_introspection | Read-only REPL inventory: 77 symbols and 74 relationships.
