# vehicle_systems.components.vehicle_systems_module runtime API

- Module: vehicle_systems.components.vehicle_systems_module
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:20Z
- Symbols: 59
- Resources: 0

## Runtime symbols

### vehicle_systems.components.vehicle_systems_module

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "CGF", 
    "ClientWorld", 
    "DamageStickerComponent", 
    "DamageStickerSystem", 
    "DebrisCrashedTrackComponent", 
    "DebrisCrashedTrackSystem", 
    "DecalComponentSystem", 
    "GenericComponents", 
    "HangarVehicleStateSwitcherSystem", 
    "InsigniaStickersReceiverComponent", 
    "InsigniaStickersReceiverSystem", 
    "VehicleAssemblySystem", 
    "VehicleCustomEffectsSettings", 
    "VehicleCustomEffectsSystem", 
    "VehiclePickupSystem", 
    "VehicleSystemsModule", 
    "absolute_import", 
    "clientWorldsPredicate", 
    "registerModule"
  ]
}

### vehicle_systems.components.vehicle_systems_module.ClientWorld

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "AllWorlds", 
    "BATTLE", 
    "EDITOR", 
    "HANGAR", 
    "NONE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### vehicle_systems.components.vehicle_systems_module.DamageStickerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "category", 
    "damageSticker", 
    "domain", 
    "editorTitle", 
    "fadeoutTime", 
    "lodDistance", 
    "offset"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_systems.components.vehicle_systems_module.DamageStickerSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "Reactions", 
    "StickerActivated", 
    "StickerDeaactivated", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### vehicle_systems.components.vehicle_systems_module.DamageStickerSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_systems_module.DamageStickerSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/shot_damage_components.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "CURRENT_DEBRIS_COUNT", 
    "MAX_DEBRIS_COUNT", 
    "boundEffects", 
    "createDebrisGameObject", 
    "debrisDesc", 
    "debrisGameObject", 
    "domain", 
    "hitPoint", 
    "isLeft", 
    "isPlayer", 
    "modelsSet", 
    "pairIndex", 
    "removeDebrisGameObject", 
    "shouldCreateDebris", 
    "trackPairDesc", 
    "userVisible", 
    "vehicleDescriptor", 
    "vehicleFilter", 
    "vseVisible", 
    "wheelsGameObject"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent.boundEffects

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent"
}

### vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent.createDebrisGameObject

- Kind: method
- Signature: (self, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "queue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/debris_crashed_track_component.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent.debrisDesc

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent"
}

### vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent.debrisGameObject

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent"
}

### vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent.hitPoint

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent"
}

### vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent.isLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent"
}

### vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent.isPlayer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent"
}

### vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent.modelsSet

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent"
}

### vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent.pairIndex

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent"
}

### vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent.removeDebrisGameObject

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/debris_crashed_track_component.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent.shouldCreateDebris

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent"
}

### vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent.trackPairDesc

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent"
}

### vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent.vehicleDescriptor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent"
}

### vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent.vehicleFilter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent"
}

### vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent.wheelsGameObject

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent"
}

### vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "Activated", 
    "AuditionAccess", 
    "CompositeTrackAccess", 
    "CrashedTracksControllerAccess", 
    "DEBRIS_MAX_LIFETIME", 
    "Deactivated", 
    "EffectActivated", 
    "EffectDeactivated", 
    "NodeAccess", 
    "PickupActivated", 
    "PickupDeactivated", 
    "RTPC_OUTER_TRACK_STATE", 
    "Reactions", 
    "SuspensionAccess", 
    "TrackAccess", 
    "TrackDebrisAccess", 
    "WheelsAccess", 
    "_DebrisCrashedTrackSystem__adjustTrackAudition", 
    "_DebrisCrashedTrackSystem__createDebris", 
    "_DebrisCrashedTrackSystem__forEachValidTrackGameObject", 
    "_DebrisCrashedTrackSystem__generateDestructionEffect", 
    "_DebrisCrashedTrackSystem__recreatePhysicalDestroyedTrack", 
    "_DebrisCrashedTrackSystem__recreatePhysicalDestroyedTracks", 
    "_DebrisCrashedTrackSystem__remapNodes", 
    "_DebrisCrashedTrackSystem__removePhysicalDestroyedTrack", 
    "_DebrisCrashedTrackSystem__removePhysicalDestroyedTracks", 
    "_DebrisCrashedTrackSystem__switchVehicleTrackVisibility", 
    "_DebrisCrashedTrackSystem__unmapNodes", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__adjustTrackAudition

- Kind: method
- Signature: (self, amountOfBrokenTracks, appearanceGo, auditionAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "amountOfBrokenTracks", 
      "appearanceGo", 
      "auditionAccess"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/debris_crashed_track_manager.py", 
    "first_line": 284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__createDebris

- Kind: method
- Signature: (self, track, debrisComponent, queue, tracksAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "track", 
      "debrisComponent", 
      "queue", 
      "tracksAccess"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/debris_crashed_track_manager.py", 
    "first_line": 294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__forEachValidTrackGameObject

- Kind: method
- Signature: (self, appearance, predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "appearance", 
      "predicate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/debris_crashed_track_manager.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__generateDestructionEffect

- Kind: method
- Signature: (self, debris)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "debris"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/debris_crashed_track_manager.py", 
    "first_line": 227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__recreatePhysicalDestroyedTrack

- Kind: method
- Signature: (self, queue, compositeTrackAccess, debrisTrackAccess, tracksAccess, trackGO)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "queue", 
      "compositeTrackAccess", 
      "debrisTrackAccess", 
      "tracksAccess", 
      "trackGO"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/debris_crashed_track_manager.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__recreatePhysicalDestroyedTracks

- Kind: method
- Signature: (self, appearance, queue, compositeTrackAccess, debrisTrackAccess, tracksAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "appearance", 
      "queue", 
      "compositeTrackAccess", 
      "debrisTrackAccess", 
      "tracksAccess"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/debris_crashed_track_manager.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__remapNodes

- Kind: method
- Signature: (self, debris, queue, remapperAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "debris", 
      "queue", 
      "remapperAccess"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/debris_crashed_track_manager.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__removePhysicalDestroyedTrack

- Kind: method
- Signature: (self, debrisTrackAccess, trackGO)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "debrisTrackAccess", 
      "trackGO"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/debris_crashed_track_manager.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__removePhysicalDestroyedTracks

- Kind: method
- Signature: (self, appearance, debrisTrackAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "appearance", 
      "debrisTrackAccess"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/debris_crashed_track_manager.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__switchVehicleTrackVisibility

- Kind: method
- Signature: (self, track, debris, isVisible, wheelsAccess, tracksAccess, compositeTrackAccess, debrisTrackAccess, suspensionAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "track", 
      "debris", 
      "isVisible", 
      "wheelsAccess", 
      "tracksAccess", 
      "compositeTrackAccess", 
      "debrisTrackAccess", 
      "suspensionAccess"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/debris_crashed_track_manager.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__unmapNodes

- Kind: method
- Signature: (self, debris, queue, remapperAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "debris", 
      "queue", 
      "remapperAccess"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/debris_crashed_track_manager.py", 
    "first_line": 264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/debris_crashed_track_manager.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicle_systems_module.DecalComponentSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "DecalActivated", 
    "DecalComponentAccess", 
    "DecalReceiverActivated", 
    "DecalReceiverDeactivated", 
    "DecalReceiverWithSlotActivated", 
    "Reactions", 
    "ReceiverAccess", 
    "_DecalComponentSystem__bindReceiver", 
    "_DecalComponentSystem__isReceiverBinded", 
    "_DecalComponentSystem__unbindReceiver", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### vehicle_systems.components.vehicle_systems_module.DecalComponentSystem._DecalComponentSystem__bindReceiver

- Kind: method
- Signature: (decal, receiver, receiverAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_systems_module.DecalComponentSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "decal", 
      "receiver", 
      "receiverAccess"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/decal_manager.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicle_systems_module.DecalComponentSystem._DecalComponentSystem__isReceiverBinded

- Kind: method
- Signature: (decal)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_systems_module.DecalComponentSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "decal"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/decal_manager.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicle_systems_module.DecalComponentSystem._DecalComponentSystem__unbindReceiver

- Kind: method
- Signature: (decal)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_systems_module.DecalComponentSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "decal"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/decal_manager.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicle_systems_module.DecalComponentSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_systems_module.DecalComponentSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/decal_manager.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicle_systems_module.HangarVehicleStateSwitcherSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "Reactions", 
    "SwitcherActivated", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### vehicle_systems.components.vehicle_systems_module.HangarVehicleStateSwitcherSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_systems_module.HangarVehicleStateSwitcherSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_assembly_manager.py", 
    "first_line": 471, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicle_systems_module.InsigniaStickersReceiverComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "vehiclePart"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_systems.components.vehicle_systems_module.InsigniaStickersReceiverSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "InsigniaAcitvated", 
    "InsigniaIterate", 
    "Reactions", 
    "TransformAccess", 
    "attach", 
    "hangarSpace", 
    "onDecalsUpdated", 
    "onMappingLoaded", 
    "onMappingUnloaded", 
    "update", 
    "vehicleChanged"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### vehicle_systems.components.vehicle_systems_module.InsigniaStickersReceiverSystem.attach

- Kind: method
- Signature: (self, gameobject, vehicleStickersReceiver, gpuDecalsReceiver, dynamicModelComponent, transformComponent, transformAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_systems_module.InsigniaStickersReceiverSystem", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "gameobject", 
      "vehicleStickersReceiver", 
      "gpuDecalsReceiver", 
      "dynamicModelComponent", 
      "transformComponent", 
      "transformAccess"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/insignia_stickers_receiver_component.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicle_systems_module.InsigniaStickersReceiverSystem.onDecalsUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_systems_module.InsigniaStickersReceiverSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/insignia_stickers_receiver_component.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicle_systems_module.InsigniaStickersReceiverSystem.onMappingLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_systems_module.InsigniaStickersReceiverSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/insignia_stickers_receiver_component.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicle_systems_module.InsigniaStickersReceiverSystem.onMappingUnloaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_systems_module.InsigniaStickersReceiverSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/insignia_stickers_receiver_component.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicle_systems_module.InsigniaStickersReceiverSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_systems_module.InsigniaStickersReceiverSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/insignia_stickers_receiver_component.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicle_systems_module.InsigniaStickersReceiverSystem.vehicleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_systems_module.InsigniaStickersReceiverSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/insignia_stickers_receiver_component.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicle_systems_module.VehicleAssemblySystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "MarkerActivated", 
    "Reactions", 
    "_assemblerReactions", 
    "_assemblers", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### vehicle_systems.components.vehicle_systems_module.VehicleAssemblySystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_systems_module.VehicleAssemblySystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_assembly_manager.py", 
    "first_line": 455, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicle_systems_module.VehicleCustomEffectsSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "additionalEngineSoundNPC", 
    "additionalEngineSoundPC", 
    "category", 
    "disableDefaultChassis", 
    "disableDefaultHull", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_systems.components.vehicle_systems_module.VehicleCustomEffectsSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "AuditionAccess", 
    "CustomEffectManagerAccess", 
    "Reactions", 
    "VehicleCustomEffectsSettings", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### vehicle_systems.components.vehicle_systems_module.VehicleCustomEffectsSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_systems_module.VehicleCustomEffectsSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_custom_effects_settings.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicle_systems_module.VehiclePickupSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "PickupActivated", 
    "Reactions", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### vehicle_systems.components.vehicle_systems_module.VehiclePickupSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_systems_module.VehiclePickupSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_pickup_manager.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicle_systems_module.VehicleSystemsModule

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "components", 
    "desc", 
    "group", 
    "name", 
    "systems"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_systems.components.vehicle_systems_module.clientWorldsPredicate

- Kind: function
- Signature: (clientWorlds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "clientWorlds"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/client_worlds_helpers.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicle_systems_module.registerModule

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
    "first_line": 144, 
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

- vehicle_systems.components.vehicle_systems_module.ClientWorld — INHERITS → enum.IntEnum (Runtime class __bases__)
- vehicle_systems.components.vehicle_systems_module.DamageStickerComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.vehicle_systems_module.DamageStickerSystem — DECLARES_METHOD → vehicle_systems.components.vehicle_systems_module.DamageStickerSystem.update (Runtime class dictionary)
- vehicle_systems.components.vehicle_systems_module.DamageStickerSystem — INHERITS → CGF.System (Runtime class __bases__)
- vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent — DECLARES_METHOD → vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent.createDebrisGameObject (Runtime class dictionary)
- vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent — DECLARES_METHOD → vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent.removeDebrisGameObject (Runtime class dictionary)
- vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent — DECLARES_PROPERTY → vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent.boundEffects (Runtime property descriptor)
- vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent — DECLARES_PROPERTY → vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent.debrisDesc (Runtime property descriptor)
- vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent — DECLARES_PROPERTY → vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent.debrisGameObject (Runtime property descriptor)
- vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent — DECLARES_PROPERTY → vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent.hitPoint (Runtime property descriptor)
- vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent — DECLARES_PROPERTY → vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent.isLeft (Runtime property descriptor)
- vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent — DECLARES_PROPERTY → vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent.isPlayer (Runtime property descriptor)
- vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent — DECLARES_PROPERTY → vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent.modelsSet (Runtime property descriptor)
- vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent — DECLARES_PROPERTY → vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent.pairIndex (Runtime property descriptor)
- vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent — DECLARES_PROPERTY → vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent.shouldCreateDebris (Runtime property descriptor)
- vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent — DECLARES_PROPERTY → vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent.trackPairDesc (Runtime property descriptor)
- vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent — DECLARES_PROPERTY → vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent.vehicleDescriptor (Runtime property descriptor)
- vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent — DECLARES_PROPERTY → vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent.vehicleFilter (Runtime property descriptor)
- vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent — DECLARES_PROPERTY → vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent.wheelsGameObject (Runtime property descriptor)
- vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem — DECLARES_METHOD → vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__adjustTrackAudition (Runtime class dictionary)
- vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem — DECLARES_METHOD → vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__createDebris (Runtime class dictionary)
- vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem — DECLARES_METHOD → vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__forEachValidTrackGameObject (Runtime class dictionary)
- vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem — DECLARES_METHOD → vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__generateDestructionEffect (Runtime class dictionary)
- vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem — DECLARES_METHOD → vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__recreatePhysicalDestroyedTrack (Runtime class dictionary)
- vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem — DECLARES_METHOD → vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__recreatePhysicalDestroyedTracks (Runtime class dictionary)
- vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem — DECLARES_METHOD → vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__remapNodes (Runtime class dictionary)
- vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem — DECLARES_METHOD → vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__removePhysicalDestroyedTrack (Runtime class dictionary)
- vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem — DECLARES_METHOD → vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__removePhysicalDestroyedTracks (Runtime class dictionary)
- vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem — DECLARES_METHOD → vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__switchVehicleTrackVisibility (Runtime class dictionary)
- vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem — DECLARES_METHOD → vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__unmapNodes (Runtime class dictionary)
- vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem — DECLARES_METHOD → vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem.update (Runtime class dictionary)
- vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem — INHERITS → CGF.System (Runtime class __bases__)
- vehicle_systems.components.vehicle_systems_module.DecalComponentSystem — DECLARES_METHOD → vehicle_systems.components.vehicle_systems_module.DecalComponentSystem._DecalComponentSystem__bindReceiver (Runtime class dictionary)
- vehicle_systems.components.vehicle_systems_module.DecalComponentSystem — DECLARES_METHOD → vehicle_systems.components.vehicle_systems_module.DecalComponentSystem._DecalComponentSystem__isReceiverBinded (Runtime class dictionary)
- vehicle_systems.components.vehicle_systems_module.DecalComponentSystem — DECLARES_METHOD → vehicle_systems.components.vehicle_systems_module.DecalComponentSystem._DecalComponentSystem__unbindReceiver (Runtime class dictionary)
- vehicle_systems.components.vehicle_systems_module.DecalComponentSystem — DECLARES_METHOD → vehicle_systems.components.vehicle_systems_module.DecalComponentSystem.update (Runtime class dictionary)
- vehicle_systems.components.vehicle_systems_module.DecalComponentSystem — INHERITS → CGF.System (Runtime class __bases__)
- vehicle_systems.components.vehicle_systems_module.HangarVehicleStateSwitcherSystem — DECLARES_METHOD → vehicle_systems.components.vehicle_systems_module.HangarVehicleStateSwitcherSystem.update (Runtime class dictionary)
- vehicle_systems.components.vehicle_systems_module.HangarVehicleStateSwitcherSystem — INHERITS → CGF.System (Runtime class __bases__)
- vehicle_systems.components.vehicle_systems_module.InsigniaStickersReceiverComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.vehicle_systems_module.InsigniaStickersReceiverSystem — DECLARES_METHOD → vehicle_systems.components.vehicle_systems_module.InsigniaStickersReceiverSystem.attach (Runtime class dictionary)
- vehicle_systems.components.vehicle_systems_module.InsigniaStickersReceiverSystem — DECLARES_METHOD → vehicle_systems.components.vehicle_systems_module.InsigniaStickersReceiverSystem.onDecalsUpdated (Runtime class dictionary)
- vehicle_systems.components.vehicle_systems_module.InsigniaStickersReceiverSystem — DECLARES_METHOD → vehicle_systems.components.vehicle_systems_module.InsigniaStickersReceiverSystem.onMappingLoaded (Runtime class dictionary)
- vehicle_systems.components.vehicle_systems_module.InsigniaStickersReceiverSystem — DECLARES_METHOD → vehicle_systems.components.vehicle_systems_module.InsigniaStickersReceiverSystem.onMappingUnloaded (Runtime class dictionary)
- vehicle_systems.components.vehicle_systems_module.InsigniaStickersReceiverSystem — DECLARES_METHOD → vehicle_systems.components.vehicle_systems_module.InsigniaStickersReceiverSystem.update (Runtime class dictionary)
- vehicle_systems.components.vehicle_systems_module.InsigniaStickersReceiverSystem — DECLARES_METHOD → vehicle_systems.components.vehicle_systems_module.InsigniaStickersReceiverSystem.vehicleChanged (Runtime class dictionary)
- vehicle_systems.components.vehicle_systems_module.InsigniaStickersReceiverSystem — INHERITS → CGF.System (Runtime class __bases__)
- vehicle_systems.components.vehicle_systems_module.VehicleAssemblySystem — DECLARES_METHOD → vehicle_systems.components.vehicle_systems_module.VehicleAssemblySystem.update (Runtime class dictionary)
- vehicle_systems.components.vehicle_systems_module.VehicleAssemblySystem — INHERITS → CGF.System (Runtime class __bases__)
- vehicle_systems.components.vehicle_systems_module.VehicleCustomEffectsSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.vehicle_systems_module.VehicleCustomEffectsSystem — DECLARES_METHOD → vehicle_systems.components.vehicle_systems_module.VehicleCustomEffectsSystem.update (Runtime class dictionary)
- vehicle_systems.components.vehicle_systems_module.VehicleCustomEffectsSystem — INHERITS → CGF.System (Runtime class __bases__)
- vehicle_systems.components.vehicle_systems_module.VehiclePickupSystem — DECLARES_METHOD → vehicle_systems.components.vehicle_systems_module.VehiclePickupSystem.update (Runtime class dictionary)
- vehicle_systems.components.vehicle_systems_module.VehiclePickupSystem — INHERITS → CGF.System (Runtime class __bases__)
- vehicle_systems.components.vehicle_systems_module.VehicleSystemsModule — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.vehicle_systems_module — IMPORTS → CGF (Runtime module namespace reference)
- vehicle_systems.components.vehicle_systems_module — IMPORTS → GenericComponents (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:20Z | runtime_introspection | Read-only REPL inventory: 59 symbols and 58 relationships.
