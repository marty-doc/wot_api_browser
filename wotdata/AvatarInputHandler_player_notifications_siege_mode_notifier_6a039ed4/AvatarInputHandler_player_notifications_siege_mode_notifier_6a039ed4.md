# AvatarInputHandler.player_notifications.siege_mode.notifier runtime API

- Module: AvatarInputHandler.player_notifications.siege_mode.notifier
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:14:23Z
- Symbols: 38
- Resources: 0

## Runtime symbols

### AvatarInputHandler.player_notifications.siege_mode.notifier

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "Event", 
    "PillboxSiegeSoundNotifications", 
    "SiegeModeCameraShaker", 
    "SiegeModeNotifier", 
    "SiegeModeSoundNotifications", 
    "TurboshaftModeSoundNotifications", 
    "TwinGunModeSoundNotifications", 
    "VehicleMechanicKeys", 
    "absolute_import", 
    "hasVehicleDescrMechanic"
  ]
}

### AvatarInputHandler.player_notifications.siege_mode.notifier.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### AvatarInputHandler.player_notifications.siege_mode.notifier.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.notifier.Event"
}

### AvatarInputHandler.player_notifications.siege_mode.notifier.PillboxSiegeSoundNotifications

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_PILLBOX_COMPONENT_NAME", 
    "onSiegeStateChanged"
  ], 
  "bases": [
    "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeSoundNotifications"
  ]
}

### AvatarInputHandler.player_notifications.siege_mode.notifier.PillboxSiegeSoundNotifications.onSiegeStateChanged

- Kind: method
- Signature: (self, vehicleID, newState, timeToNextMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.notifier.PillboxSiegeSoundNotifications"
}

### AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeCameraShaker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "SIEGE_CAMERA_IMPULSE", 
    "shake"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeCameraShaker.shake

- Kind: method
- Signature: (_, newState, __)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeCameraShaker"
}

### AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeNotifier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_getSoundNotifications", 
    "construct", 
    "destroy", 
    "notifySiegeModeChanged", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeNotifier._getSoundNotifications

- Kind: method
- Signature: (typeDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeNotifier"
}

### AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeNotifier.construct

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeNotifier"
}

### AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeNotifier.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeNotifier"
}

### AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeNotifier.notifySiegeModeChanged

- Kind: method
- Signature: (self, vehicleID, newState, timeToNextMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeNotifier"
}

### AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeNotifier.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeNotifier"
}

### AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeNotifier.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeNotifier"
}

### AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeSoundNotifications

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_MODE_TYPE", 
    "_SiegeModeSoundNotifications__clear", 
    "_SiegeModeSoundNotifications__onSiegeTimer", 
    "destroy", 
    "onSiegeStateChanged", 
    "stop"
  ], 
  "bases": [
    "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeNotificationsBase"
  ]
}

### AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeSoundNotifications._SiegeModeSoundNotifications__clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeSoundNotifications"
}

### AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeSoundNotifications._SiegeModeSoundNotifications__onSiegeTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeSoundNotifications"
}

### AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeSoundNotifications.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeSoundNotifications"
}

### AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeSoundNotifications.onSiegeStateChanged

- Kind: method
- Signature: (self, vehicleID, newState, timeToNextMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeSoundNotifications"
}

### AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeSoundNotifications.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeSoundNotifications"
}

### AvatarInputHandler.player_notifications.siege_mode.notifier.TurboshaftModeSoundNotifications

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_MODE_TYPE", 
    "destroy", 
    "onSiegeStateChanged"
  ], 
  "bases": [
    "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeNotificationsBase"
  ]
}

### AvatarInputHandler.player_notifications.siege_mode.notifier.TurboshaftModeSoundNotifications.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.notifier.TurboshaftModeSoundNotifications"
}

### AvatarInputHandler.player_notifications.siege_mode.notifier.TurboshaftModeSoundNotifications.onSiegeStateChanged

- Kind: method
- Signature: (self, vehicleID, newState, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.notifier.TurboshaftModeSoundNotifications"
}

### AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_MODE_TYPE", 
    "_TwinGunModeSoundNotifications__DEVICE", 
    "_TwinGunModeSoundNotifications__clear", 
    "_TwinGunModeSoundNotifications__isSwitchingStarted", 
    "_TwinGunModeSoundNotifications__isValidDevice", 
    "_TwinGunModeSoundNotifications__onVehicleStateUpdated", 
    "_TwinGunModeSoundNotifications__playGunDestroyedSound", 
    "_TwinGunModeSoundNotifications__sessionProvider", 
    "_TwinGunModeSoundNotifications__stopSound", 
    "_TwinGunModeSoundNotifications__updateDeviceState", 
    "_TwinGunModeSoundNotifications__updateRepairingDevice", 
    "destroy", 
    "onSiegeStateChanged", 
    "start", 
    "stop"
  ], 
  "bases": [
    "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeNotificationsBase"
  ]
}

### AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications._TwinGunModeSoundNotifications__clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications"
}

### AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications._TwinGunModeSoundNotifications__isSwitchingStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications"
}

### AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications._TwinGunModeSoundNotifications__isValidDevice

- Kind: method
- Signature: (self, device)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications"
}

### AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications._TwinGunModeSoundNotifications__onVehicleStateUpdated

- Kind: method
- Signature: (self, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications"
}

### AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications._TwinGunModeSoundNotifications__playGunDestroyedSound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications"
}

### AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications._TwinGunModeSoundNotifications__stopSound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications"
}

### AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications._TwinGunModeSoundNotifications__updateDeviceState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications"
}

### AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications._TwinGunModeSoundNotifications__updateRepairingDevice

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications"
}

### AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications"
}

### AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications.onSiegeStateChanged

- Kind: method
- Signature: (self, vehicleID, newState, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications"
}

### AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications"
}

### AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications"
}

### AvatarInputHandler.player_notifications.siege_mode.notifier.VehicleMechanicKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 49, 
  "attribute_names": [
    "ACCURACY_STACKS", 
    "AUTORELOADER_SURGE", 
    "AUTO_LOADER_GUN", 
    "AUTO_LOADER_GUN_BOOST", 
    "AUTO_SHOOT_GUN", 
    "AUXILIARY_ROCKET_LAUNCHER", 
    "BATTLE_FURY", 
    "BUSTLE_FEED", 
    "CHARGEABLE_BURST", 
    "CHARGE_SHOT", 
    "COMBAT_THROTTLE", 
    "CONCENTRATION_MODE", 
    "CREST_MOVING", 
    "DAMAGE_MUTABLE", 
    "DUAL_ACCURACY", 
    "DUAL_GUN", 
    "EXTRA_SHOT_CLIP", 
    "HEATING_ZONES_GUN", 
    "HYDRAULIC_CHASSIS", 
    "HYDRAULIC_WHEELED_CHASSIS", 
    "IMPROVED_RAMMING", 
    "LOW_CHARGE_SHOT", 
    "MAGAZINE_GUN", 
    "OVERHEAT_GUN", 
    "OVERHEAT_STACKS", 
    "PILLBOX_SIEGE_MODE", 
    "POWER_MODE", 
    "PROPELLANT_GUN", 
    "RECHARGEABLE_NITRO", 
    "ROCKET_ACCELERATION", 
    "SHELL_CALIBRATION", 
    "SHELL_PARAMS_SWITCHER", 
    "SIEGE_MODE", 
    "SIGHT_POINTER", 
    "STAGED_JET_BOOSTERS", 
    "STANCE_DANCE", 
    "STATIONARY_RELOAD", 
    "STUN", 
    "SUPPORT_WEAPON", 
    "TARGET_DESIGNATOR", 
    "TEMPERATURE_GUN", 
    "TRACK_WITHIN_TRACK", 
    "TURBOSHAFT_ENGINE", 
    "TWIN_GUN", 
    "WHEELED_DASH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.player_notifications.siege_mode.notifier.hasVehicleDescrMechanic

- Kind: function
- Signature: (vehicleDescriptor, mechanicKey)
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

- AvatarInputHandler.player_notifications.siege_mode.notifier.Event — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.notifier.Event.clear (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.notifier.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- AvatarInputHandler.player_notifications.siege_mode.notifier.PillboxSiegeSoundNotifications — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.notifier.PillboxSiegeSoundNotifications.onSiegeStateChanged (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.notifier.PillboxSiegeSoundNotifications — INHERITS → AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeSoundNotifications (Runtime class __bases__)
- AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeCameraShaker — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeCameraShaker.shake (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeCameraShaker — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeNotifier — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeNotifier._getSoundNotifications (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeNotifier — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeNotifier.construct (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeNotifier — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeNotifier.destroy (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeNotifier — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeNotifier.notifySiegeModeChanged (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeNotifier — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeNotifier.start (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeNotifier — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeNotifier.stop (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeNotifier — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeSoundNotifications — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeSoundNotifications._SiegeModeSoundNotifications__clear (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeSoundNotifications — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeSoundNotifications._SiegeModeSoundNotifications__onSiegeTimer (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeSoundNotifications — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeSoundNotifications.destroy (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeSoundNotifications — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeSoundNotifications.onSiegeStateChanged (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeSoundNotifications — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeSoundNotifications.stop (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.notifier.SiegeModeSoundNotifications — INHERITS → AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeNotificationsBase (Runtime class __bases__)
- AvatarInputHandler.player_notifications.siege_mode.notifier.TurboshaftModeSoundNotifications — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.notifier.TurboshaftModeSoundNotifications.destroy (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.notifier.TurboshaftModeSoundNotifications — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.notifier.TurboshaftModeSoundNotifications.onSiegeStateChanged (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.notifier.TurboshaftModeSoundNotifications — INHERITS → AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeNotificationsBase (Runtime class __bases__)
- AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications._TwinGunModeSoundNotifications__clear (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications._TwinGunModeSoundNotifications__isSwitchingStarted (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications._TwinGunModeSoundNotifications__isValidDevice (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications._TwinGunModeSoundNotifications__onVehicleStateUpdated (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications._TwinGunModeSoundNotifications__playGunDestroyedSound (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications._TwinGunModeSoundNotifications__stopSound (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications._TwinGunModeSoundNotifications__updateDeviceState (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications._TwinGunModeSoundNotifications__updateRepairingDevice (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications.destroy (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications.onSiegeStateChanged (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications.start (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications.stop (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.notifier.TwinGunModeSoundNotifications — INHERITS → AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeNotificationsBase (Runtime class __bases__)
- AvatarInputHandler.player_notifications.siege_mode.notifier.VehicleMechanicKeys — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:39Z | runtime_introspection | Read-only REPL inventory: 38 symbols and 36 relationships.
