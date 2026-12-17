# cgf_components.vehicle_mechanics_components runtime API

- Module: cgf_components.vehicle_mechanics_components
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:51:57Z
- Symbols: 31
- Resources: 0

## Runtime symbols

### cgf_components.vehicle_mechanics_components

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "AccuracyStacksEffects", 
    "AccuracyStacksRTPCComponent", 
    "AutoreloaderSurgeEffects", 
    "BattleFuryModeEffects", 
    "BustleFeedEffects", 
    "CGF", 
    "ChargeShotEffects", 
    "CombatThrottleEffects", 
    "ComponentProperty", 
    "ConcentrationModeEffects", 
    "HeatingZonesGunEffects", 
    "OverheatGunEffects", 
    "OverheatStacksEffects", 
    "PowerModeEffects", 
    "PropellantGunEffects", 
    "RechargeableNitroEffects", 
    "ShellCalibrationEffects", 
    "ShellParamsSwitcherGunEffects", 
    "SightPointerEffects", 
    "StanceDanceEffects", 
    "StationaryReloadEffects", 
    "SupportWeaponEffects", 
    "TargetDesignatorEffects", 
    "VehicleMechanicSimpleActivationSounds", 
    "_VEHICLE_MECHANICS_CATEGORY", 
    "absolute_import", 
    "registerComponent"
  ]
}

### cgf_components.vehicle_mechanics_components.AccuracyStacksEffects

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "soundGainStack", 
    "soundGainStacksPause", 
    "soundGainStacksResume", 
    "soundGainStacksStart", 
    "soundGainStacksStop", 
    "soundStacksLimitReached", 
    "soundWarningNotification"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.vehicle_mechanics_components.AccuracyStacksRTPCComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "RTPCName", 
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.vehicle_mechanics_components.AutoreloaderSurgeEffects

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "soundActivationStart", 
    "soundChargeAlmostReady"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.vehicle_mechanics_components.BattleFuryModeEffects

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "soundDropStack", 
    "soundGainStack", 
    "soundRefreshStack", 
    "soundStacksLimitReached"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.vehicle_mechanics_components.BustleFeedEffects

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "soundActivation", 
    "soundActive", 
    "soundDeactivation", 
    "soundInactive", 
    "soundNotReady", 
    "soundStopUtility"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.vehicle_mechanics_components.ChargeShotEffects

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "soundActivation", 
    "soundActivationDisabled", 
    "soundChargeLevel1", 
    "soundChargeLevel2", 
    "soundChargeLevelMax", 
    "soundChargeStart", 
    "soundMechanicStop", 
    "soundOverheat", 
    "soundShootLevel0", 
    "soundShootLevel1", 
    "soundShootLevel2", 
    "soundShootLevelMax"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.vehicle_mechanics_components.CombatThrottleEffects

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "soundActivation", 
    "soundActivationDisabled", 
    "soundActivationNPC", 
    "soundActivationPC", 
    "soundDeactivationNPC", 
    "soundDeactivationPC", 
    "soundTransitionBlocked", 
    "soundTransitionReady"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.vehicle_mechanics_components.ComponentProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "applyIndex", 
    "index", 
    "metadata", 
    "name", 
    "ownerName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.vehicle_mechanics_components.ComponentProperty.applyIndex

- Kind: method
- Signature: (self, shift)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.vehicle_mechanics_components.ComponentProperty", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shift"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/cgf_script/registration.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.vehicle_mechanics_components.ComponentProperty.index

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_mechanics_components.ComponentProperty"
}

### cgf_components.vehicle_mechanics_components.ComponentProperty.metadata

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_mechanics_components.ComponentProperty"
}

### cgf_components.vehicle_mechanics_components.ComponentProperty.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.vehicle_mechanics_components.ComponentProperty"
}

### cgf_components.vehicle_mechanics_components.ComponentProperty.ownerName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.vehicle_mechanics_components.ComponentProperty"
}

### cgf_components.vehicle_mechanics_components.ConcentrationModeEffects

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "soundObservationActiveStart", 
    "soundObservationActiveStop", 
    "soundStateConcentration", 
    "soundStateConcentrationOff", 
    "soundStateConcentrationOn", 
    "soundTransitionBrake", 
    "soundTransitionReady", 
    "soundTransitionStart", 
    "soundTransitionStop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.vehicle_mechanics_components.HeatingZonesGunEffects

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "soundHeatingDropMarker", 
    "soundHeatingIdleMarker", 
    "soundHeatingOff", 
    "soundHeatingOn", 
    "soundUtilityStop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.vehicle_mechanics_components.OverheatGunEffects

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "soundCooled", 
    "soundCooling", 
    "soundHeating", 
    "soundIdle", 
    "soundOverheatWarning", 
    "soundOverheated", 
    "soundPreCooled", 
    "soundUtilityStop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.vehicle_mechanics_components.OverheatStacksEffects

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "RTPCChargingProcess", 
    "category", 
    "domain", 
    "editorTitle", 
    "eventChargingOff", 
    "eventChargingOn", 
    "eventChargingSilentInterrupt", 
    "soundChargeMax", 
    "soundDelayTimerDown", 
    "soundDelayTimerUp"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.vehicle_mechanics_components.PowerModeEffects

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "endNodesList", 
    "idleNodesList", 
    "soundPowerModeActivation", 
    "soundPowerModeActivationNPC", 
    "soundPowerModeDeactivation", 
    "soundPowerModeDeactivationNPC", 
    "soundPowerModeLoop", 
    "soundPowerModeLoopNPC", 
    "soundPowerModeStop", 
    "soundPowerModeStopNPC", 
    "startNodesList"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.vehicle_mechanics_components.PropellantGunEffects

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "soundActivationDisabled", 
    "soundChargeMax", 
    "soundChargeMin", 
    "soundDropOvercharge", 
    "soundPreCharge", 
    "soundPreOvercharge", 
    "soundReachCharge", 
    "soundReachOvercharge", 
    "soundShotExitOvercharge", 
    "soundShotFromMinCharge", 
    "soundShotNocharge", 
    "soundStartOvercharge", 
    "soundUtilityStop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.vehicle_mechanics_components.RechargeableNitroEffects

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "end", 
    "endSwitch", 
    "eventRTPCStart", 
    "eventRTPCStop", 
    "idle", 
    "nearEnd", 
    "rtpcHolder", 
    "soundActiveNPC", 
    "soundActivePC", 
    "soundDelayEnded", 
    "soundDisable", 
    "soundExhausted", 
    "soundNodes", 
    "soundReady", 
    "soundStopNPC", 
    "soundStopPC", 
    "start", 
    "startFail"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.vehicle_mechanics_components.ShellCalibrationEffects

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "soundShellCalibrationDamageActivation", 
    "soundShellCalibrationPenetrationActivation"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.vehicle_mechanics_components.ShellParamsSwitcherGunEffects

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "soundActivationDisabled", 
    "soundBroken", 
    "soundCharge2Noncharge", 
    "soundFinish", 
    "soundNoncharge2Charge", 
    "soundTriggered", 
    "soundUtilityStop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.vehicle_mechanics_components.SightPointerEffects

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "soundActivate", 
    "soundActivateButton", 
    "soundActivationFail", 
    "soundConeOff", 
    "soundConeOn", 
    "soundEnemyEnterSector", 
    "soundEnemyLeftSector", 
    "soundRTPCStage", 
    "soundReady", 
    "soundStop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.vehicle_mechanics_components.StanceDanceEffects

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "sound3DTurboActivatedNPC", 
    "sound3DTurboActivatedPC", 
    "sound3DTurboDeactivatedNPC", 
    "sound3DTurboDeactivatedPC", 
    "soundActivation", 
    "soundActivationDisabled", 
    "soundFightActivated", 
    "soundFightDeactivated", 
    "soundFightFullEnergy", 
    "soundFightModeOn", 
    "soundMechanicStopNPC", 
    "soundMechanicStopPC", 
    "soundSwitch", 
    "soundTurboFullEnergy", 
    "soundTurboModeOn"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.vehicle_mechanics_components.StationaryReloadEffects

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "soundDelayStart", 
    "soundDelayStop", 
    "soundTurretBrake", 
    "soundTurretLoadStop", 
    "soundTurretMoveEnd", 
    "soundTurretMoveStart", 
    "soundTurretStopUtility"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.vehicle_mechanics_components.SupportWeaponEffects

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "category", 
    "delayedReloadMaxTime", 
    "delayedReloadMinTime", 
    "domain", 
    "editorTitle", 
    "soundDelayedReload", 
    "soundDelayedReloadCancel", 
    "soundGeneralUtilityStop", 
    "soundTransitionBreak", 
    "soundTransitionReady", 
    "soundTransitionStart", 
    "soundTransitionStop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.vehicle_mechanics_components.TargetDesignatorEffects

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "soundActivation", 
    "soundActivationDisabled", 
    "soundActiveState", 
    "soundCooldownState", 
    "soundMechanicStop", 
    "soundReadyState"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.vehicle_mechanics_components.VehicleMechanicSimpleActivationSounds

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "soundNotReady", 
    "soundTrigger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.vehicle_mechanics_components._VEHICLE_MECHANICS_CATEGORY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### cgf_components.vehicle_mechanics_components.registerComponent

- Kind: function
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/cgf_script/registration.py", 
    "first_line": 127, 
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

- cgf_components.vehicle_mechanics_components.AccuracyStacksEffects — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.vehicle_mechanics_components.AccuracyStacksRTPCComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.vehicle_mechanics_components.AutoreloaderSurgeEffects — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.vehicle_mechanics_components.BattleFuryModeEffects — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.vehicle_mechanics_components.BustleFeedEffects — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.vehicle_mechanics_components.ChargeShotEffects — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.vehicle_mechanics_components.CombatThrottleEffects — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.vehicle_mechanics_components.ComponentProperty — DECLARES_METHOD → cgf_components.vehicle_mechanics_components.ComponentProperty.applyIndex (Runtime class dictionary)
- cgf_components.vehicle_mechanics_components.ComponentProperty — DECLARES_PROPERTY → cgf_components.vehicle_mechanics_components.ComponentProperty.index (Runtime property descriptor)
- cgf_components.vehicle_mechanics_components.ComponentProperty — DECLARES_PROPERTY → cgf_components.vehicle_mechanics_components.ComponentProperty.metadata (Runtime property descriptor)
- cgf_components.vehicle_mechanics_components.ComponentProperty — DECLARES_PROPERTY → cgf_components.vehicle_mechanics_components.ComponentProperty.name (Runtime property descriptor)
- cgf_components.vehicle_mechanics_components.ComponentProperty — DECLARES_PROPERTY → cgf_components.vehicle_mechanics_components.ComponentProperty.ownerName (Runtime property descriptor)
- cgf_components.vehicle_mechanics_components.ComponentProperty — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.vehicle_mechanics_components.ConcentrationModeEffects — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.vehicle_mechanics_components.HeatingZonesGunEffects — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.vehicle_mechanics_components.OverheatGunEffects — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.vehicle_mechanics_components.OverheatStacksEffects — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.vehicle_mechanics_components.PowerModeEffects — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.vehicle_mechanics_components.PropellantGunEffects — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.vehicle_mechanics_components.RechargeableNitroEffects — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.vehicle_mechanics_components.ShellCalibrationEffects — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.vehicle_mechanics_components.ShellParamsSwitcherGunEffects — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.vehicle_mechanics_components.SightPointerEffects — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.vehicle_mechanics_components.StanceDanceEffects — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.vehicle_mechanics_components.StationaryReloadEffects — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.vehicle_mechanics_components.SupportWeaponEffects — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.vehicle_mechanics_components.TargetDesignatorEffects — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.vehicle_mechanics_components.VehicleMechanicSimpleActivationSounds — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.vehicle_mechanics_components — IMPORTS → CGF (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:51:57Z | runtime_introspection | Read-only REPL inventory: 31 symbols and 29 relationships.
