# gui.Scaleform.daapi.view.battle.shared.minimap.common runtime API

- Module: gui.Scaleform.daapi.view.battle.shared.minimap.common
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:26:26Z
- Symbols: 215
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.battle.shared.minimap.common

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "AvatarInputHandler", 
    "BaseAreaMarkerEntriesPlugin", 
    "BigWorld", 
    "CTRL_MODE_NAME", 
    "EntriesPlugin", 
    "IBattleSessionProvider", 
    "IPlugin", 
    "ISettingsCore", 
    "IntervalPlugin", 
    "MinimapPluginsCollection", 
    "PluginsCollection", 
    "SimplePlugin", 
    "absolute_import", 
    "avatar_getter", 
    "dependency", 
    "entries", 
    "partial", 
    "settings", 
    "typing"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 88, 
  "attribute_names": [
    "DEFAULT_AIH_WORLD_ID", 
    "_AvatarInputHandler__adjustImpulse", 
    "_AvatarInputHandler__aimOffset", 
    "_AvatarInputHandler__canReceiveServerGunMarker", 
    "_AvatarInputHandler__checkSections", 
    "_AvatarInputHandler__constructComponents", 
    "_AvatarInputHandler__ctrlModeName", 
    "_AvatarInputHandler__identifyVehicleType", 
    "_AvatarInputHandler__isModeSwitchInPrebattlePossible", 
    "_AvatarInputHandler__onArenaStarted", 
    "_AvatarInputHandler__onRecreateDevice", 
    "_AvatarInputHandler__onSettingsChanged", 
    "_AvatarInputHandler__onVehicleMatrixBindingChanged", 
    "_AvatarInputHandler__setInitialControlMode", 
    "_AvatarInputHandler__setupCtrls", 
    "_DYNAMIC_CAMERAS_ENABLED_KEY", 
    "_readCfg", 
    "activatePostmortem", 
    "appLoader", 
    "ctrl", 
    "ctrlModeName", 
    "ctrls", 
    "deactivatePostmortem", 
    "dualGunControl", 
    "enableDynamicCamera", 
    "enableHullLock", 
    "getAimingMode", 
    "getAutorotation", 
    "getDeathReason", 
    "getDesiredShotPoint", 
    "getKillerVehicleID", 
    "getMarkerPoint", 
    "getTargeting", 
    "handleAxisEvent", 
    "handleKeyEvent", 
    "handleMouseEvent", 
    "isATSPG", 
    "isAllowToSwitchPositionOrFPV", 
    "isCameraDynamic", 
    "isControlModeChangeAllowed", 
    "isDetached", 
    "isDualGun", 
    "isFlashBangAllowed", 
    "isGuiVisible", 
    "isHullLockEnabled", 
    "isMagneticAimEnabled", 
    "isObserverFPV", 
    "isSPG", 
    "isSniperStabilized", 
    "isStarted", 
    "isToControlModeSwitchEnabled", 
    "isTwinGun", 
    "movingToRespawnBase", 
    "notifyCameraChanged", 
    "onControlModeChanged", 
    "onExplosionImpulse", 
    "onMinimapClicked", 
    "onObserverControlModeChanged", 
    "onProjectileHit", 
    "onSpecificImpulse", 
    "onVehicleCollision", 
    "onVehicleDeath", 
    "onVehicleShaken", 
    "prerequisites", 
    "reloadDynamicSettings", 
    "remoteCameraSender", 
    "selectPlayer", 
    "setAimingMode", 
    "setAutorotation", 
    "setForcedGuiControlMode", 
    "setGUIVisible", 
    "setKillerVehicleID", 
    "setObservedVehicle", 
    "settingsCore", 
    "showClientGunMarkers", 
    "showServerGunMarker", 
    "siegeModeControl", 
    "siegeModeNotifier", 
    "start", 
    "stop", 
    "switchAutorotation", 
    "updateClientGunMarker", 
    "updateDualAccGunMarker", 
    "updateServerGunMarker", 
    "updateShootingStatus"
  ], 
  "bases": [
    "helpers.CallbackDelayer.CallbackDelayer", 
    "components_base.component_controller.ComponentController"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler._AvatarInputHandler__adjustImpulse

- Kind: method
- Signature: (self, impulseDir, impulseValue, camera, impulsePosition, vehicleSensitivity, impulseReason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler._AvatarInputHandler__canReceiveServerGunMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler._AvatarInputHandler__checkSections

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler._AvatarInputHandler__constructComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler._AvatarInputHandler__identifyVehicleType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler._AvatarInputHandler__isModeSwitchInPrebattlePossible

- Kind: method
- Signature: (self, eMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler._AvatarInputHandler__onArenaStarted

- Kind: method
- Signature: (self, period, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler._AvatarInputHandler__onRecreateDevice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler._AvatarInputHandler__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler._AvatarInputHandler__onVehicleMatrixBindingChanged

- Kind: method
- Signature: (self, isStatic)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler._AvatarInputHandler__setInitialControlMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler._AvatarInputHandler__setupCtrls

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler._readCfg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.activatePostmortem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.ctrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.ctrlModeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.ctrls

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.deactivatePostmortem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.enableDynamicCamera

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.enableHullLock

- Kind: method
- Signature: (enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.getAimingMode

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.getAutorotation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.getDeathReason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.getDesiredShotPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.getKillerVehicleID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.getMarkerPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.getTargeting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.handleAxisEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.handleKeyEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.handleMouseEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.isATSPG

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.isAllowToSwitchPositionOrFPV

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.isCameraDynamic

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.isControlModeChangeAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.isDetached

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.isDualGun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.isFlashBangAllowed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.isGuiVisible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.isHullLockEnabled

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.isMagneticAimEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.isObserverFPV

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.isSPG

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.isSniperStabilized

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.isToControlModeSwitchEnabled

- Kind: method
- Signature: (cls, eMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.isTwinGun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.movingToRespawnBase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.notifyCameraChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.onControlModeChanged

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.onExplosionImpulse

- Kind: method
- Signature: (self, position, impulseValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.onMinimapClicked

- Kind: method
- Signature: (self, worldPos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.onObserverControlModeChanged

- Kind: method
- Signature: (self, eMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.onProjectileHit

- Kind: method
- Signature: (self, position, caliber, sensitivity, isOwnShot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.onSpecificImpulse

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.onVehicleCollision

- Kind: method
- Signature: (self, vehicle, impactVelocity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.onVehicleDeath

- Kind: method
- Signature: (self, vehicle, exploded)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.onVehicleShaken

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.prerequisites

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.reloadDynamicSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.remoteCameraSender

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.selectPlayer

- Kind: method
- Signature: (self, vehId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.setAimingMode

- Kind: method
- Signature: (self, enable, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.setAutorotation

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.setForcedGuiControlMode

- Kind: method
- Signature: (self, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.setGUIVisible

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.setKillerVehicleID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.setObservedVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.showClientGunMarkers

- Kind: method
- Signature: (self, isShown)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.showServerGunMarker

- Kind: method
- Signature: (self, isShown)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.switchAutorotation

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.updateClientGunMarker

- Kind: method
- Signature: (self, gunMarkerInfo, supportMarkersInfo, relaxTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.updateDualAccGunMarker

- Kind: method
- Signature: (self, gunMarkerInfo, supportMarkersInfo, relaxTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.updateServerGunMarker

- Kind: method
- Signature: (self, gunMarkerInfo, supportMarkersInfo, relaxTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.updateShootingStatus

- Kind: method
- Signature: (self, canShoot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.BaseAreaMarkerEntriesPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "createMarker", 
    "deleteMarker", 
    "invoke", 
    "setActive", 
    "setMatrix", 
    "update"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.BaseAreaMarkerEntriesPlugin.createMarker

- Kind: method
- Signature: (self, uniqueID, symbol, container, matrix, active)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.BaseAreaMarkerEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.BaseAreaMarkerEntriesPlugin.deleteMarker

- Kind: method
- Signature: (self, uniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.BaseAreaMarkerEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.BaseAreaMarkerEntriesPlugin.invoke

- Kind: method
- Signature: (self, uniqueID, name, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.BaseAreaMarkerEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.BaseAreaMarkerEntriesPlugin.setActive

- Kind: method
- Signature: (self, uniqueID, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.BaseAreaMarkerEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.BaseAreaMarkerEntriesPlugin.setMatrix

- Kind: method
- Signature: (self, uniqueID, matrix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.BaseAreaMarkerEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.BaseAreaMarkerEntriesPlugin.update

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.BaseAreaMarkerEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.CTRL_MODE_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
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

### gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_addEntryEx", 
    "_clazz", 
    "_delEntryEx", 
    "_entries", 
    "_invokeEx", 
    "_setActiveEx", 
    "_setMatrixEx", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin._addEntryEx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin._delEntryEx

- Kind: method
- Signature: (self, uniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin._invokeEx

- Kind: method
- Signature: (self, uniqueID, name, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin._setActiveEx

- Kind: method
- Signature: (self, uniqueID, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin._setMatrixEx

- Kind: method
- Signature: (self, uniqueID, matrix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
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

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_parentObj", 
    "fini", 
    "init", 
    "parentObj", 
    "reset", 
    "setAllMarkersActive", 
    "start", 
    "stop", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IPlugin.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IPlugin.init

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IPlugin.parentObj

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IPlugin.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IPlugin.setAllMarkersActive

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IPlugin.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IPlugin.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IntervalPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_IntervalPlugin__callbackIDs", 
    "_clearAllCallbacks", 
    "_clearCallback", 
    "_handleCallback", 
    "_isCallbackExisting", 
    "_killOtherCallbacks", 
    "_setCallback", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IntervalPlugin._clearAllCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IntervalPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IntervalPlugin._clearCallback

- Kind: method
- Signature: (self, uniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IntervalPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IntervalPlugin._handleCallback

- Kind: method
- Signature: (self, uniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IntervalPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IntervalPlugin._isCallbackExisting

- Kind: method
- Signature: (self, uniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IntervalPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IntervalPlugin._killOtherCallbacks

- Kind: method
- Signature: (self, uniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IntervalPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IntervalPlugin._setCallback

- Kind: method
- Signature: (self, uniqueID, interval)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IntervalPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IntervalPlugin.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IntervalPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.MinimapPluginsCollection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_MinimapPluginsCollection__onCameraChanged", 
    "_MinimapPluginsCollection__onSettingsChanged", 
    "applyNewSize", 
    "initControlMode", 
    "onMinimapClicked", 
    "setSettings", 
    "settingsCore", 
    "start", 
    "stop", 
    "updateControlMode", 
    "updateSettings"
  ], 
  "bases": [
    "gui.shared.utils.plugins.PluginsCollection"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.MinimapPluginsCollection._MinimapPluginsCollection__onCameraChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.MinimapPluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.MinimapPluginsCollection._MinimapPluginsCollection__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.MinimapPluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.MinimapPluginsCollection.applyNewSize

- Kind: method
- Signature: (self, sizeIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.MinimapPluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.MinimapPluginsCollection.initControlMode

- Kind: method
- Signature: (self, mode, available)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.MinimapPluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.MinimapPluginsCollection.onMinimapClicked

- Kind: method
- Signature: (self, x, y, buttonIdx, minimapScaleIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.MinimapPluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.MinimapPluginsCollection.setSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.MinimapPluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.MinimapPluginsCollection.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.MinimapPluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.MinimapPluginsCollection.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.MinimapPluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.MinimapPluginsCollection.updateControlMode

- Kind: method
- Signature: (self, mode, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.MinimapPluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.MinimapPluginsCollection.updateSettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.MinimapPluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.PluginsCollection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_PluginsCollection__initArgs", 
    "_PluginsCollection__parentObjRef", 
    "_PluginsCollection__plugins", 
    "_invoke", 
    "addPlugins", 
    "fini", 
    "getPlugin", 
    "init", 
    "removePlugins", 
    "reset", 
    "start", 
    "stop", 
    "update"
  ], 
  "bases": [
    "gui.shared.utils.plugins.IPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.PluginsCollection._invoke

- Kind: method
- Signature: (self, method, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.PluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.PluginsCollection.addPlugins

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.PluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.PluginsCollection.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.PluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.PluginsCollection.getPlugin

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.PluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.PluginsCollection.init

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.PluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.PluginsCollection.removePlugins

- Kind: method
- Signature: (self, *names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.PluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.PluginsCollection.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.PluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.PluginsCollection.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.PluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.PluginsCollection.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.PluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.PluginsCollection.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.PluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "_addEntry", 
    "_arenaDP", 
    "_arenaVisitor", 
    "_ctrlMode", 
    "_ctrlVehicleID", 
    "_delEntry", 
    "_invoke", 
    "_isInArcadeMode", 
    "_isInArtyMode", 
    "_isInFreeCamMode", 
    "_isInPostmortemMode", 
    "_isInRespawnDeath", 
    "_isInStrategicMode", 
    "_isInVideoMode", 
    "_isVehicleSelection", 
    "_move", 
    "_playSound2D", 
    "_setActive", 
    "_setMatrix", 
    "applyNewSize", 
    "fini", 
    "init", 
    "initControlMode", 
    "onMinimapClicked", 
    "sessionProvider", 
    "setSettings", 
    "settingsCore", 
    "updateControlMode", 
    "updateSettings"
  ], 
  "bases": [
    "gui.shared.utils.plugins.IPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin._addEntry

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin._delEntry

- Kind: method
- Signature: (self, entryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin._invoke

- Kind: method
- Signature: (self, entryID, name, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin._isInArcadeMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin._isInArtyMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin._isInFreeCamMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin._isInPostmortemMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin._isInRespawnDeath

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin._isInStrategicMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin._isInVideoMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin._isVehicleSelection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin._move

- Kind: method
- Signature: (self, entryID, container)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin._playSound2D

- Kind: method
- Signature: (self, soundID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin._setActive

- Kind: method
- Signature: (self, entryID, active)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin._setMatrix

- Kind: method
- Signature: (self, entryID, matrix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin.applyNewSize

- Kind: method
- Signature: (self, sizeIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin.init

- Kind: method
- Signature: (self, arenaVisitor, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin.initControlMode

- Kind: method
- Signature: (self, mode, available)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin.onMinimapClicked

- Kind: method
- Signature: (self, x, y, buttonIdx, minimapScaleIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin.setSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin.updateControlMode

- Kind: method
- Signature: (self, mode, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin.updateSettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler._AvatarInputHandler__adjustImpulse (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler._AvatarInputHandler__canReceiveServerGunMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler._AvatarInputHandler__checkSections (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler._AvatarInputHandler__constructComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler._AvatarInputHandler__identifyVehicleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler._AvatarInputHandler__isModeSwitchInPrebattlePossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler._AvatarInputHandler__onArenaStarted (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler._AvatarInputHandler__onRecreateDevice (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler._AvatarInputHandler__onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler._AvatarInputHandler__onVehicleMatrixBindingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler._AvatarInputHandler__setInitialControlMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler._AvatarInputHandler__setupCtrls (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler._readCfg (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.activatePostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.deactivatePostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.enableDynamicCamera (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.enableHullLock (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.getAimingMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.getAutorotation (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.getDeathReason (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.getDesiredShotPoint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.getKillerVehicleID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.getMarkerPoint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.getTargeting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.handleAxisEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.handleKeyEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.handleMouseEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.isAllowToSwitchPositionOrFPV (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.isCameraDynamic (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.isControlModeChangeAllowed (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.isHullLockEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.isSniperStabilized (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.isToControlModeSwitchEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.movingToRespawnBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.notifyCameraChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.onControlModeChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.onExplosionImpulse (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.onMinimapClicked (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.onObserverControlModeChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.onProjectileHit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.onSpecificImpulse (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.onVehicleCollision (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.onVehicleDeath (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.onVehicleShaken (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.prerequisites (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.reloadDynamicSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.selectPlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.setAimingMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.setAutorotation (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.setForcedGuiControlMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.setGUIVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.setKillerVehicleID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.setObservedVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.showClientGunMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.showServerGunMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.switchAutorotation (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.updateClientGunMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.updateDualAccGunMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.updateServerGunMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.updateShootingStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.ctrl (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.ctrlModeName (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.ctrls (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.isATSPG (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.isDetached (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.isDualGun (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.isFlashBangAllowed (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.isGuiVisible (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.isMagneticAimEnabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.isObserverFPV (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.isSPG (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.isStarted (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.isTwinGun (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.remoteCameraSender (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler — INHERITS → components_base.component_controller.ComponentController (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.BaseAreaMarkerEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.BaseAreaMarkerEntriesPlugin.createMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.BaseAreaMarkerEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.BaseAreaMarkerEntriesPlugin.deleteMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.BaseAreaMarkerEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.BaseAreaMarkerEntriesPlugin.invoke (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.BaseAreaMarkerEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.BaseAreaMarkerEntriesPlugin.setActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.BaseAreaMarkerEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.BaseAreaMarkerEntriesPlugin.setMatrix (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.BaseAreaMarkerEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.BaseAreaMarkerEntriesPlugin.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.BaseAreaMarkerEntriesPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.CTRL_MODE_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin._addEntryEx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin._delEntryEx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin._invokeEx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin._setActiveEx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin._setMatrixEx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.IPlugin.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.IPlugin.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.IPlugin.reset (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.IPlugin.setAllMarkersActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.IPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.IPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.IPlugin.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IPlugin — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.minimap.common.IPlugin.parentObj (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IPlugin — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore.applySetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore.applySettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore.getSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore.packSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore.isReady (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore.options (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore.storages (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IntervalPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.IntervalPlugin._clearAllCallbacks (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IntervalPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.IntervalPlugin._clearCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IntervalPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.IntervalPlugin._handleCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IntervalPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.IntervalPlugin._isCallbackExisting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IntervalPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.IntervalPlugin._killOtherCallbacks (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IntervalPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.IntervalPlugin._setCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IntervalPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.IntervalPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IntervalPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.MinimapPluginsCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.MinimapPluginsCollection._MinimapPluginsCollection__onCameraChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.MinimapPluginsCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.MinimapPluginsCollection._MinimapPluginsCollection__onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.MinimapPluginsCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.MinimapPluginsCollection.applyNewSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.MinimapPluginsCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.MinimapPluginsCollection.initControlMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.MinimapPluginsCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.MinimapPluginsCollection.onMinimapClicked (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.MinimapPluginsCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.MinimapPluginsCollection.setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.MinimapPluginsCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.MinimapPluginsCollection.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.MinimapPluginsCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.MinimapPluginsCollection.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.MinimapPluginsCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.MinimapPluginsCollection.updateControlMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.MinimapPluginsCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.MinimapPluginsCollection.updateSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.MinimapPluginsCollection — INHERITS → gui.shared.utils.plugins.PluginsCollection (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.PluginsCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.PluginsCollection._invoke (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.PluginsCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.PluginsCollection.addPlugins (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.PluginsCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.PluginsCollection.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.PluginsCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.PluginsCollection.getPlugin (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.PluginsCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.PluginsCollection.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.PluginsCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.PluginsCollection.removePlugins (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.PluginsCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.PluginsCollection.reset (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.PluginsCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.PluginsCollection.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.PluginsCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.PluginsCollection.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.PluginsCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.PluginsCollection.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.PluginsCollection — INHERITS → gui.shared.utils.plugins.IPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin._addEntry (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin._delEntry (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin._invoke (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin._isInArcadeMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin._isInArtyMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin._isInFreeCamMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin._isInPostmortemMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin._isInRespawnDeath (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin._isInStrategicMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin._isInVideoMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin._isVehicleSelection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin._move (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin._playSound2D (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin._setActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin._setMatrix (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin.applyNewSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin.initControlMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin.onMinimapClicked (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin.setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin.updateControlMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin.updateSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin — INHERITS → gui.shared.utils.plugins.IPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.minimap.common — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.minimap.common — IMPORTS → gui.Scaleform.daapi.view.battle.shared.minimap.entries (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.minimap.common — IMPORTS → gui.Scaleform.daapi.view.battle.shared.minimap.settings (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.minimap.common — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.minimap.common — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.minimap.common — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:26:26Z | runtime_introspection | Read-only REPL inventory: 215 symbols and 221 relationships.
