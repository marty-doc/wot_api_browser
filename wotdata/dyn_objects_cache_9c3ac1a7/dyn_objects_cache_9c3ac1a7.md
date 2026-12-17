# dyn_objects_cache runtime API

- Module: dyn_objects_cache
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:24Z
- Symbols: 170
- Resources: 0

## Runtime symbols

### dyn_objects_cache

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 65, 
  "attribute_names": [
    "ARENA_GUI_TYPE", 
    "BattleDynamicObjectsCache", 
    "BigWorld", 
    "CGF", 
    "DynObjectsBase", 
    "IBattleDynamicObjectsCache", 
    "MIN_OVER_TERRAIN_HEIGHT", 
    "MIN_UPDATE_INTERVAL", 
    "ZERO_FLOAT", 
    "_AirDrop", 
    "_BattleRoyaleBotClingDeliveryEffect", 
    "_BattleRoyaleBotDeliveryEffect", 
    "_BattleRoyaleBotDeliveryMarkerArea", 
    "_BattleRoyaleDynObjects", 
    "_BattleRoyaleRepairPointEffect", 
    "_BattleRoyaleTrapPointEffect", 
    "_BerserkerEffects", 
    "_BerserkerHullEffect", 
    "_BerserkerTurretEffect", 
    "_COMMON_FEATURES_CONF_STORAGES", 
    "_CONFIG_PATH", 
    "_CommonForBattleRoyaleAndEpicBattleDynObjects", 
    "_DropPlane", 
    "_EpicBattleDynObjects", 
    "_EpicMinesIdleEffect", 
    "_FeatureDynObjects", 
    "_FireCircleEffects", 
    "_KamikazeActivatedEffect", 
    "_KillCamEffectDynObjects", 
    "_Loot", 
    "_MinesDestroyEffect", 
    "_MinesEffects", 
    "_MinesIdleEffect", 
    "_MinesPlantEffect", 
    "_PointsOfInterestConfig", 
    "_PrefabsReader", 
    "_ScenariosEffect", 
    "_SimpleEffect", 
    "_SpawnPointsConfig", 
    "_StPatrickLootEffect", 
    "_StrongholdDynObjects", 
    "_TeamRelatedEffect", 
    "_TerrainCircleSettings", 
    "_VehicleRespawnEffects", 
    "_VehicleUpgradeEffect", 
    "_addPrecacheCandidate", 
    "_createAirDrop", 
    "_createDropPlane", 
    "_createLoots", 
    "_createScenarioEffect", 
    "_logger", 
    "_parseEffectSubsection", 
    "absolute_import", 
    "collectDynObjCache", 
    "createTerrainCircleSettings", 
    "first", 
    "isRendererPipelineDeferred", 
    "logging", 
    "makeCallbackWeak", 
    "namedtuple", 
    "registerDynObjCache", 
    "resource_helper", 
    "typing", 
    "viewitems", 
    "viewvalues"
  ]
}

### dyn_objects_cache.ARENA_GUI_TYPE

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

### dyn_objects_cache.BattleDynamicObjectsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "destroy", 
    "getConfig", 
    "getFeaturesConfig", 
    "load", 
    "unload"
  ], 
  "bases": [
    "skeletons.dynamic_objects_cache.IBattleDynamicObjectsCache"
  ]
}

### dyn_objects_cache.BattleDynamicObjectsCache.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dyn_objects_cache.BattleDynamicObjectsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/dyn_objects_cache.py", 
    "first_line": 691, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dyn_objects_cache.BattleDynamicObjectsCache.getConfig

- Kind: method
- Signature: (self, arenaType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dyn_objects_cache.BattleDynamicObjectsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/dyn_objects_cache.py", 
    "first_line": 651, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dyn_objects_cache.BattleDynamicObjectsCache.getFeaturesConfig

- Kind: method
- Signature: (self, feature)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dyn_objects_cache.BattleDynamicObjectsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "feature"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/dyn_objects_cache.py", 
    "first_line": 658, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dyn_objects_cache.BattleDynamicObjectsCache.load

- Kind: method
- Signature: (self, arenaType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dyn_objects_cache.BattleDynamicObjectsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/dyn_objects_cache.py", 
    "first_line": 665, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dyn_objects_cache.BattleDynamicObjectsCache.unload

- Kind: method
- Signature: (self, arenaType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dyn_objects_cache.BattleDynamicObjectsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/dyn_objects_cache.py", 
    "first_line": 687, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dyn_objects_cache.DynObjectsBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "clear", 
    "destroy", 
    "getAimingCircleRestrictionEffect", 
    "getHealPointEffect", 
    "getInspiringEffect", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### dyn_objects_cache.DynObjectsBase.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dyn_objects_cache.DynObjectsBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/dyn_objects_cache.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dyn_objects_cache.DynObjectsBase.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dyn_objects_cache.DynObjectsBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/dyn_objects_cache.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dyn_objects_cache.DynObjectsBase.getAimingCircleRestrictionEffect

- Kind: method
- Signature: (self, equipment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dyn_objects_cache.DynObjectsBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "equipment"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/dyn_objects_cache.py", 
    "first_line": 271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dyn_objects_cache.DynObjectsBase.getHealPointEffect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dyn_objects_cache.DynObjectsBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/dyn_objects_cache.py", 
    "first_line": 268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dyn_objects_cache.DynObjectsBase.getInspiringEffect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dyn_objects_cache.DynObjectsBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/dyn_objects_cache.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dyn_objects_cache.DynObjectsBase.init

- Kind: method
- Signature: (self, dataSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dyn_objects_cache.DynObjectsBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dataSection"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/dyn_objects_cache.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dyn_objects_cache.IBattleDynamicObjectsCache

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

### dyn_objects_cache.IBattleDynamicObjectsCache.getConfig

- Kind: method
- Signature: (self, arenaType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dyn_objects_cache.IBattleDynamicObjectsCache", 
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

### dyn_objects_cache.IBattleDynamicObjectsCache.getFeaturesConfig

- Kind: method
- Signature: (self, feature)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dyn_objects_cache.IBattleDynamicObjectsCache", 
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

### dyn_objects_cache.IBattleDynamicObjectsCache.load

- Kind: method
- Signature: (self, arenaType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dyn_objects_cache.IBattleDynamicObjectsCache", 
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

### dyn_objects_cache.IBattleDynamicObjectsCache.unload

- Kind: method
- Signature: (self, arenaType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dyn_objects_cache.IBattleDynamicObjectsCache", 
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

### dyn_objects_cache.MIN_OVER_TERRAIN_HEIGHT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### dyn_objects_cache.MIN_UPDATE_INTERVAL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### dyn_objects_cache.ZERO_FLOAT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### dyn_objects_cache._AirDrop

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_AirDrop(model, dropAnimation)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "dropAnimation", 
    "model"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### dyn_objects_cache._AirDrop._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dyn_objects_cache._AirDrop", 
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

### dyn_objects_cache._AirDrop._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _AirDrop object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "dyn_objects_cache._AirDrop", 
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

### dyn_objects_cache._AirDrop._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _AirDrop object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "dyn_objects_cache._AirDrop", 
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

### dyn_objects_cache._AirDrop.dropAnimation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dyn_objects_cache._AirDrop"
}

### dyn_objects_cache._AirDrop.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dyn_objects_cache._AirDrop"
}

### dyn_objects_cache._BattleRoyaleBotClingDeliveryEffect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_SECTION_NAME"
  ], 
  "bases": [
    "dyn_objects_cache._TeamRelatedEffect"
  ]
}

### dyn_objects_cache._BattleRoyaleBotDeliveryEffect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_SECTION_NAME"
  ], 
  "bases": [
    "dyn_objects_cache._TeamRelatedEffect"
  ]
}

### dyn_objects_cache._BattleRoyaleBotDeliveryMarkerArea

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_SECTION_NAME"
  ], 
  "bases": [
    "dyn_objects_cache._TeamRelatedEffect"
  ]
}

### dyn_objects_cache._BattleRoyaleDynObjects

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_BattleRoyaleDynObjects__onResourcesLoaded", 
    "_healPointKey", 
    "clear", 
    "destroy", 
    "getAirDrop", 
    "getBerserkerEffects", 
    "getBotClingDeliveryEffect", 
    "getBotDeliveryEffect", 
    "getBotDeliveryMarker", 
    "getDropPlane", 
    "getKamikazeActivatedEffect", 
    "getLoots", 
    "getMinesEffect", 
    "getRepairPointEffect", 
    "getStPatrickLootEffect", 
    "getTrapPointEffect", 
    "getVehicleRespawnEffect", 
    "getVehicleUpgradeEffect", 
    "init"
  ], 
  "bases": [
    "dyn_objects_cache._CommonForBattleRoyaleAndEpicBattleDynObjects"
  ]
}

### dyn_objects_cache._BattleRoyaleDynObjects._BattleRoyaleDynObjects__onResourcesLoaded

- Kind: method
- Signature: (self, resourceRefs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dyn_objects_cache._BattleRoyaleDynObjects", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resourceRefs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/dyn_objects_cache.py", 
    "first_line": 487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dyn_objects_cache._BattleRoyaleDynObjects._healPointKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dyn_objects_cache._BattleRoyaleDynObjects"
}

### dyn_objects_cache._BattleRoyaleDynObjects.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dyn_objects_cache._BattleRoyaleDynObjects", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/dyn_objects_cache.py", 
    "first_line": 470, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dyn_objects_cache._BattleRoyaleDynObjects.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dyn_objects_cache._BattleRoyaleDynObjects", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/dyn_objects_cache.py", 
    "first_line": 475, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dyn_objects_cache._BattleRoyaleDynObjects.getAirDrop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dyn_objects_cache._BattleRoyaleDynObjects", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/dyn_objects_cache.py", 
    "first_line": 443, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dyn_objects_cache._BattleRoyaleDynObjects.getBerserkerEffects

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dyn_objects_cache._BattleRoyaleDynObjects", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/dyn_objects_cache.py", 
    "first_line": 455, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dyn_objects_cache._BattleRoyaleDynObjects.getBotClingDeliveryEffect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dyn_objects_cache._BattleRoyaleDynObjects", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/dyn_objects_cache.py", 
    "first_line": 431, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dyn_objects_cache._BattleRoyaleDynObjects.getBotDeliveryEffect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dyn_objects_cache._BattleRoyaleDynObjects", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/dyn_objects_cache.py", 
    "first_line": 427, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dyn_objects_cache._BattleRoyaleDynObjects.getBotDeliveryMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dyn_objects_cache._BattleRoyaleDynObjects", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/dyn_objects_cache.py", 
    "first_line": 435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dyn_objects_cache._BattleRoyaleDynObjects.getDropPlane

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dyn_objects_cache._BattleRoyaleDynObjects", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/dyn_objects_cache.py", 
    "first_line": 439, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dyn_objects_cache._BattleRoyaleDynObjects.getKamikazeActivatedEffect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dyn_objects_cache._BattleRoyaleDynObjects", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/dyn_objects_cache.py", 
    "first_line": 415, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dyn_objects_cache._BattleRoyaleDynObjects.getLoots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dyn_objects_cache._BattleRoyaleDynObjects", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/dyn_objects_cache.py", 
    "first_line": 447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dyn_objects_cache._BattleRoyaleDynObjects.getMinesEffect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dyn_objects_cache._BattleRoyaleDynObjects", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/dyn_objects_cache.py", 
    "first_line": 451, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dyn_objects_cache._BattleRoyaleDynObjects.getRepairPointEffect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dyn_objects_cache._BattleRoyaleDynObjects", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/dyn_objects_cache.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dyn_objects_cache._BattleRoyaleDynObjects.getStPatrickLootEffect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dyn_objects_cache._BattleRoyaleDynObjects", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/dyn_objects_cache.py", 
    "first_line": 466, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dyn_objects_cache._BattleRoyaleDynObjects.getTrapPointEffect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dyn_objects_cache._BattleRoyaleDynObjects", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/dyn_objects_cache.py", 
    "first_line": 419, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dyn_objects_cache._BattleRoyaleDynObjects.getVehicleRespawnEffect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dyn_objects_cache._BattleRoyaleDynObjects", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/dyn_objects_cache.py", 
    "first_line": 459, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dyn_objects_cache._BattleRoyaleDynObjects.getVehicleUpgradeEffect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dyn_objects_cache._BattleRoyaleDynObjects", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/dyn_objects_cache.py", 
    "first_line": 411, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dyn_objects_cache._BattleRoyaleDynObjects.init

- Kind: method
- Signature: (self, dataSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dyn_objects_cache._BattleRoyaleDynObjects", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dataSection"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/dyn_objects_cache.py", 
    "first_line": 366, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dyn_objects_cache._BattleRoyaleRepairPointEffect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_SECTION_NAME"
  ], 
  "bases": [
    "dyn_objects_cache._TeamRelatedEffect"
  ]
}

### dyn_objects_cache._BattleRoyaleTrapPointEffect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_SECTION_NAME"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### dyn_objects_cache._BerserkerEffects

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_BerserkerEffects(turretEffect, hullEffect, transformPath)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "hullEffect", 
    "transformPath", 
    "turretEffect"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### dyn_objects_cache._BerserkerEffects._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dyn_objects_cache._BerserkerEffects", 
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

### dyn_objects_cache._BerserkerEffects._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _BerserkerEffects object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "dyn_objects_cache._BerserkerEffects", 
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

### dyn_objects_cache._BerserkerEffects._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _BerserkerEffects object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "dyn_objects_cache._BerserkerEffects", 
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

### dyn_objects_cache._BerserkerEffects.hullEffect

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dyn_objects_cache._BerserkerEffects"
}

### dyn_objects_cache._BerserkerEffects.transformPath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dyn_objects_cache._BerserkerEffects"
}

### dyn_objects_cache._BerserkerEffects.turretEffect

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dyn_objects_cache._BerserkerEffects"
}

### dyn_objects_cache._BerserkerHullEffect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_SECTION_NAME"
  ], 
  "bases": [
    "dyn_objects_cache._SimpleEffect"
  ]
}

### dyn_objects_cache._BerserkerTurretEffect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_SECTION_NAME"
  ], 
  "bases": [
    "dyn_objects_cache._SimpleEffect"
  ]
}

### dyn_objects_cache._CONFIG_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### dyn_objects_cache._CommonForBattleRoyaleAndEpicBattleDynObjects

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_healPointKey", 
    "clear", 
    "destroy", 
    "getHealPointEffect", 
    "getInspiringEffect", 
    "init"
  ], 
  "bases": [
    "dyn_objects_cache.DynObjectsBase"
  ]
}

### dyn_objects_cache._CommonForBattleRoyaleAndEpicBattleDynObjects._healPointKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dyn_objects_cache._CommonForBattleRoyaleAndEpicBattleDynObjects"
}

### dyn_objects_cache._CommonForBattleRoyaleAndEpicBattleDynObjects.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dyn_objects_cache._CommonForBattleRoyaleAndEpicBattleDynObjects", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/dyn_objects_cache.py", 
    "first_line": 300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dyn_objects_cache._CommonForBattleRoyaleAndEpicBattleDynObjects.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dyn_objects_cache._CommonForBattleRoyaleAndEpicBattleDynObjects", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/dyn_objects_cache.py", 
    "first_line": 303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dyn_objects_cache._CommonForBattleRoyaleAndEpicBattleDynObjects.getHealPointEffect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dyn_objects_cache._CommonForBattleRoyaleAndEpicBattleDynObjects", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/dyn_objects_cache.py", 
    "first_line": 292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dyn_objects_cache._CommonForBattleRoyaleAndEpicBattleDynObjects.getInspiringEffect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dyn_objects_cache._CommonForBattleRoyaleAndEpicBattleDynObjects", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/dyn_objects_cache.py", 
    "first_line": 288, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dyn_objects_cache._CommonForBattleRoyaleAndEpicBattleDynObjects.init

- Kind: method
- Signature: (self, dataSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dyn_objects_cache._CommonForBattleRoyaleAndEpicBattleDynObjects", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dataSection"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/dyn_objects_cache.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dyn_objects_cache._DropPlane

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_DropPlane(model, flyAnimation, sound)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "flyAnimation", 
    "model", 
    "sound"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### dyn_objects_cache._DropPlane._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dyn_objects_cache._DropPlane", 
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

### dyn_objects_cache._DropPlane._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _DropPlane object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "dyn_objects_cache._DropPlane", 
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

### dyn_objects_cache._DropPlane._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _DropPlane object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "dyn_objects_cache._DropPlane", 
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

### dyn_objects_cache._DropPlane.flyAnimation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dyn_objects_cache._DropPlane"
}

### dyn_objects_cache._DropPlane.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dyn_objects_cache._DropPlane"
}

### dyn_objects_cache._DropPlane.sound

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dyn_objects_cache._DropPlane"
}

### dyn_objects_cache._EpicBattleDynObjects

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getMinesEffect", 
    "init"
  ], 
  "bases": [
    "dyn_objects_cache._CommonForBattleRoyaleAndEpicBattleDynObjects"
  ]
}

### dyn_objects_cache._EpicBattleDynObjects.getMinesEffect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dyn_objects_cache._EpicBattleDynObjects", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/dyn_objects_cache.py", 
    "first_line": 340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dyn_objects_cache._EpicBattleDynObjects.init

- Kind: method
- Signature: (self, dataSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dyn_objects_cache._EpicBattleDynObjects", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dataSection"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/dyn_objects_cache.py", 
    "first_line": 328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dyn_objects_cache._EpicMinesIdleEffect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_SECTION_NAME"
  ], 
  "bases": [
    "dyn_objects_cache._TeamRelatedEffect"
  ]
}

### dyn_objects_cache._FeatureDynObjects

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_ROOT_SECTION_NAME", 
    "_init", 
    "clear", 
    "destroy", 
    "init"
  ], 
  "bases": [
    "dyn_objects_cache.DynObjectsBase"
  ]
}

### dyn_objects_cache._FeatureDynObjects._init

- Kind: method
- Signature: (self, dataSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dyn_objects_cache._FeatureDynObjects", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dataSection"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/dyn_objects_cache.py", 
    "first_line": 590, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dyn_objects_cache._FeatureDynObjects.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dyn_objects_cache._FeatureDynObjects", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/dyn_objects_cache.py", 
    "first_line": 593, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dyn_objects_cache._FeatureDynObjects.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dyn_objects_cache._FeatureDynObjects", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/dyn_objects_cache.py", 
    "first_line": 598, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dyn_objects_cache._FeatureDynObjects.init

- Kind: method
- Signature: (self, dataSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dyn_objects_cache._FeatureDynObjects", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dataSection"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/dyn_objects_cache.py", 
    "first_line": 577, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dyn_objects_cache._FireCircleEffects

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_SECTION_NAME"
  ], 
  "bases": [
    "dyn_objects_cache._PrefabsReader"
  ]
}

### dyn_objects_cache._KamikazeActivatedEffect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_SECTION_NAME"
  ], 
  "bases": [
    "dyn_objects_cache._SimpleEffect"
  ]
}

### dyn_objects_cache._KillCamEffectDynObjects

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "CONFIG_NAME", 
    "_ROOT_SECTION_NAME", 
    "_init"
  ], 
  "bases": [
    "dyn_objects_cache._FeatureDynObjects"
  ]
}

### dyn_objects_cache._KillCamEffectDynObjects._init

- Kind: method
- Signature: (self, dataSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dyn_objects_cache._KillCamEffectDynObjects", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dataSection"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/dyn_objects_cache.py", 
    "first_line": 618, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dyn_objects_cache._Loot

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_Loot(prefab, prefabPickup)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "prefab", 
    "prefabPickup"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### dyn_objects_cache._Loot._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dyn_objects_cache._Loot", 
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

### dyn_objects_cache._Loot._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _Loot object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "dyn_objects_cache._Loot", 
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

### dyn_objects_cache._Loot._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _Loot object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "dyn_objects_cache._Loot", 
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

### dyn_objects_cache._Loot.prefab

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dyn_objects_cache._Loot"
}

### dyn_objects_cache._Loot.prefabPickup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dyn_objects_cache._Loot"
}

### dyn_objects_cache._MinesDestroyEffect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_SECTION_NAME"
  ], 
  "bases": [
    "dyn_objects_cache._SimpleEffect"
  ]
}

### dyn_objects_cache._MinesEffects

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_MinesEffects(plantEffect, idleEffect, destroyEffect, placeMinesEffect, blowUpEffectName, activationEffect)

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "activationEffect", 
    "blowUpEffectName", 
    "destroyEffect", 
    "idleEffect", 
    "placeMinesEffect", 
    "plantEffect"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### dyn_objects_cache._MinesEffects._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dyn_objects_cache._MinesEffects", 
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

### dyn_objects_cache._MinesEffects._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _MinesEffects object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "dyn_objects_cache._MinesEffects", 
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

### dyn_objects_cache._MinesEffects._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _MinesEffects object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "dyn_objects_cache._MinesEffects", 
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

### dyn_objects_cache._MinesEffects.activationEffect

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dyn_objects_cache._MinesEffects"
}

### dyn_objects_cache._MinesEffects.blowUpEffectName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dyn_objects_cache._MinesEffects"
}

### dyn_objects_cache._MinesEffects.destroyEffect

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dyn_objects_cache._MinesEffects"
}

### dyn_objects_cache._MinesEffects.idleEffect

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dyn_objects_cache._MinesEffects"
}

### dyn_objects_cache._MinesEffects.placeMinesEffect

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dyn_objects_cache._MinesEffects"
}

### dyn_objects_cache._MinesEffects.plantEffect

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dyn_objects_cache._MinesEffects"
}

### dyn_objects_cache._MinesIdleEffect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_SECTION_NAME"
  ], 
  "bases": [
    "dyn_objects_cache._TeamRelatedEffect"
  ]
}

### dyn_objects_cache._MinesPlantEffect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_SECTION_NAME"
  ], 
  "bases": [
    "dyn_objects_cache._SimpleEffect"
  ]
}

### dyn_objects_cache._PointsOfInterestConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "createFromXML", 
    "getPointOfInterestPrefab", 
    "getPrefabs"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### dyn_objects_cache._PointsOfInterestConfig.createFromXML

- Kind: method
- Signature: (cls, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dyn_objects_cache._PointsOfInterestConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/dyn_objects_cache.py", 
    "first_line": 556, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dyn_objects_cache._PointsOfInterestConfig.getPointOfInterestPrefab

- Kind: method
- Signature: (self, radius)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dyn_objects_cache._PointsOfInterestConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "radius"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/dyn_objects_cache.py", 
    "first_line": 544, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dyn_objects_cache._PointsOfInterestConfig.getPrefabs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dyn_objects_cache._PointsOfInterestConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/dyn_objects_cache.py", 
    "first_line": 553, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dyn_objects_cache._PrefabsReader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_SECTION_NAME", 
    "prefabs"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### dyn_objects_cache._PrefabsReader.prefabs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dyn_objects_cache._PrefabsReader"
}

### dyn_objects_cache._ScenariosEffect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_ScenariosEffect(path, rate, offset, scaleRatio)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "offset", 
    "path", 
    "rate", 
    "scaleRatio"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### dyn_objects_cache._ScenariosEffect._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dyn_objects_cache._ScenariosEffect", 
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

### dyn_objects_cache._ScenariosEffect._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _ScenariosEffect object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "dyn_objects_cache._ScenariosEffect", 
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

### dyn_objects_cache._ScenariosEffect._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _ScenariosEffect object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "dyn_objects_cache._ScenariosEffect", 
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

### dyn_objects_cache._ScenariosEffect.offset

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dyn_objects_cache._ScenariosEffect"
}

### dyn_objects_cache._ScenariosEffect.path

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dyn_objects_cache._ScenariosEffect"
}

### dyn_objects_cache._ScenariosEffect.rate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dyn_objects_cache._ScenariosEffect"
}

### dyn_objects_cache._ScenariosEffect.scaleRatio

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dyn_objects_cache._ScenariosEffect"
}

### dyn_objects_cache._SimpleEffect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_SECTION_NAME"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### dyn_objects_cache._SpawnPointsConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_SpawnPointsConfig__readColors", 
    "_SpawnPointsConfig__readVisualsPath", 
    "createFromXML", 
    "getColor", 
    "getVisualPath", 
    "overTerrainHeight", 
    "size"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### dyn_objects_cache._SpawnPointsConfig._SpawnPointsConfig__readColors

- Kind: method
- Signature: (section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dyn_objects_cache._SpawnPointsConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/dyn_objects_cache.py", 
    "first_line": 528, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dyn_objects_cache._SpawnPointsConfig._SpawnPointsConfig__readVisualsPath

- Kind: method
- Signature: (section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dyn_objects_cache._SpawnPointsConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "section"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/dyn_objects_cache.py", 
    "first_line": 524, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dyn_objects_cache._SpawnPointsConfig.createFromXML

- Kind: method
- Signature: (cls, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dyn_objects_cache._SpawnPointsConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/dyn_objects_cache.py", 
    "first_line": 515, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dyn_objects_cache._SpawnPointsConfig.getColor

- Kind: method
- Signature: (self, isMyOwn, isConfirmed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dyn_objects_cache._SpawnPointsConfig", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isMyOwn", 
      "isConfirmed"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/dyn_objects_cache.py", 
    "first_line": 506, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dyn_objects_cache._SpawnPointsConfig.getVisualPath

- Kind: method
- Signature: (self, positionNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dyn_objects_cache._SpawnPointsConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "positionNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/dyn_objects_cache.py", 
    "first_line": 511, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dyn_objects_cache._SpawnPointsConfig.overTerrainHeight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dyn_objects_cache._SpawnPointsConfig"
}

### dyn_objects_cache._SpawnPointsConfig.size

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dyn_objects_cache._SpawnPointsConfig"
}

### dyn_objects_cache._StPatrickLootEffect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_SECTION_NAME"
  ], 
  "bases": [
    "dyn_objects_cache._PrefabsReader"
  ]
}

### dyn_objects_cache._StrongholdDynObjects

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getInspiringEffect", 
    "init"
  ], 
  "bases": [
    "dyn_objects_cache.DynObjectsBase"
  ]
}

### dyn_objects_cache._StrongholdDynObjects.getInspiringEffect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dyn_objects_cache._StrongholdDynObjects", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/dyn_objects_cache.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dyn_objects_cache._StrongholdDynObjects.init

- Kind: method
- Signature: (self, dataSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dyn_objects_cache._StrongholdDynObjects", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dataSection"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/dyn_objects_cache.py", 
    "first_line": 313, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dyn_objects_cache._TeamRelatedEffect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_ALLY_SUB_NAME", 
    "_ENEMY_SUB_NAME", 
    "_SECTION_NAME"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### dyn_objects_cache._TerrainCircleSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_TerrainCircleSettings(modelPath, color, enableAccurateCollision, enableWaterCollision, maxUpdateInterval, overTerrainHeight, cutOffDistance, cutOffAngle, minHeight, maxHeight)

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "color", 
    "cutOffAngle", 
    "cutOffDistance", 
    "enableAccurateCollision", 
    "enableWaterCollision", 
    "maxHeight", 
    "maxUpdateInterval", 
    "minHeight", 
    "modelPath", 
    "overTerrainHeight"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### dyn_objects_cache._TerrainCircleSettings._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dyn_objects_cache._TerrainCircleSettings", 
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

### dyn_objects_cache._TerrainCircleSettings._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _TerrainCircleSettings object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "dyn_objects_cache._TerrainCircleSettings", 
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

### dyn_objects_cache._TerrainCircleSettings._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _TerrainCircleSettings object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "dyn_objects_cache._TerrainCircleSettings", 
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

### dyn_objects_cache._TerrainCircleSettings.color

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dyn_objects_cache._TerrainCircleSettings"
}

### dyn_objects_cache._TerrainCircleSettings.cutOffAngle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dyn_objects_cache._TerrainCircleSettings"
}

### dyn_objects_cache._TerrainCircleSettings.cutOffDistance

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dyn_objects_cache._TerrainCircleSettings"
}

### dyn_objects_cache._TerrainCircleSettings.enableAccurateCollision

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dyn_objects_cache._TerrainCircleSettings"
}

### dyn_objects_cache._TerrainCircleSettings.enableWaterCollision

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dyn_objects_cache._TerrainCircleSettings"
}

### dyn_objects_cache._TerrainCircleSettings.maxHeight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 9

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dyn_objects_cache._TerrainCircleSettings"
}

### dyn_objects_cache._TerrainCircleSettings.maxUpdateInterval

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dyn_objects_cache._TerrainCircleSettings"
}

### dyn_objects_cache._TerrainCircleSettings.minHeight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dyn_objects_cache._TerrainCircleSettings"
}

### dyn_objects_cache._TerrainCircleSettings.modelPath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dyn_objects_cache._TerrainCircleSettings"
}

### dyn_objects_cache._TerrainCircleSettings.overTerrainHeight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dyn_objects_cache._TerrainCircleSettings"
}

### dyn_objects_cache._VehicleRespawnEffects

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_SECTION_NAME"
  ], 
  "bases": [
    "dyn_objects_cache._PrefabsReader"
  ]
}

### dyn_objects_cache._VehicleUpgradeEffect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_SECTION_NAME"
  ], 
  "bases": [
    "dyn_objects_cache._SimpleEffect"
  ]
}

### dyn_objects_cache._addPrecacheCandidate

- Kind: function
- Signature: (prerequisites, modelName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "prerequisites", 
      "modelName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/dyn_objects_cache.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dyn_objects_cache._createAirDrop

- Kind: function
- Signature: (section, prerequisites)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "section", 
      "prerequisites"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/dyn_objects_cache.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dyn_objects_cache._createDropPlane

- Kind: function
- Signature: (section, prerequisites)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "section", 
      "prerequisites"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/dyn_objects_cache.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dyn_objects_cache._createLoots

- Kind: function
- Signature: (dataSection, typeSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "dataSection", 
      "typeSection"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/dyn_objects_cache.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dyn_objects_cache._createScenarioEffect

- Kind: function
- Signature: (section, path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "section", 
      "path"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/dyn_objects_cache.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dyn_objects_cache._logger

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

### dyn_objects_cache._parseEffectSubsection

- Kind: function
- Signature: (dataSection, sectionKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "dataSection", 
      "sectionKey"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/dyn_objects_cache.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dyn_objects_cache.collectDynObjCache

- Kind: function
- Signature: (arenaGuiType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "arenaGuiType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 869, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dyn_objects_cache.createTerrainCircleSettings

- Kind: function
- Signature: (section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/dyn_objects_cache.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dyn_objects_cache.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dyn_objects_cache.isRendererPipelineDeferred

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/graphics.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dyn_objects_cache.makeCallbackWeak

- Kind: function
- Signature: (callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "callback"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/stricted_loading.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### dyn_objects_cache.namedtuple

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

### dyn_objects_cache.registerDynObjCache

- Kind: function
- Signature: (arenaGuiType, dynCache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "arenaGuiType", 
      "dynCache"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 861, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dyn_objects_cache.viewitems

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

### dyn_objects_cache.viewvalues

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

- dyn_objects_cache.BattleDynamicObjectsCache — DECLARES_METHOD → dyn_objects_cache.BattleDynamicObjectsCache.destroy (Runtime class dictionary)
- dyn_objects_cache.BattleDynamicObjectsCache — DECLARES_METHOD → dyn_objects_cache.BattleDynamicObjectsCache.getConfig (Runtime class dictionary)
- dyn_objects_cache.BattleDynamicObjectsCache — DECLARES_METHOD → dyn_objects_cache.BattleDynamicObjectsCache.getFeaturesConfig (Runtime class dictionary)
- dyn_objects_cache.BattleDynamicObjectsCache — DECLARES_METHOD → dyn_objects_cache.BattleDynamicObjectsCache.load (Runtime class dictionary)
- dyn_objects_cache.BattleDynamicObjectsCache — DECLARES_METHOD → dyn_objects_cache.BattleDynamicObjectsCache.unload (Runtime class dictionary)
- dyn_objects_cache.BattleDynamicObjectsCache — INHERITS → skeletons.dynamic_objects_cache.IBattleDynamicObjectsCache (Runtime class __bases__)
- dyn_objects_cache.DynObjectsBase — DECLARES_METHOD → dyn_objects_cache.DynObjectsBase.clear (Runtime class dictionary)
- dyn_objects_cache.DynObjectsBase — DECLARES_METHOD → dyn_objects_cache.DynObjectsBase.destroy (Runtime class dictionary)
- dyn_objects_cache.DynObjectsBase — DECLARES_METHOD → dyn_objects_cache.DynObjectsBase.getAimingCircleRestrictionEffect (Runtime class dictionary)
- dyn_objects_cache.DynObjectsBase — DECLARES_METHOD → dyn_objects_cache.DynObjectsBase.getHealPointEffect (Runtime class dictionary)
- dyn_objects_cache.DynObjectsBase — DECLARES_METHOD → dyn_objects_cache.DynObjectsBase.getInspiringEffect (Runtime class dictionary)
- dyn_objects_cache.DynObjectsBase — DECLARES_METHOD → dyn_objects_cache.DynObjectsBase.init (Runtime class dictionary)
- dyn_objects_cache.DynObjectsBase — INHERITS → __builtin__.object (Runtime class __bases__)
- dyn_objects_cache.IBattleDynamicObjectsCache — DECLARES_METHOD → dyn_objects_cache.IBattleDynamicObjectsCache.getConfig (Runtime class dictionary)
- dyn_objects_cache.IBattleDynamicObjectsCache — DECLARES_METHOD → dyn_objects_cache.IBattleDynamicObjectsCache.getFeaturesConfig (Runtime class dictionary)
- dyn_objects_cache.IBattleDynamicObjectsCache — DECLARES_METHOD → dyn_objects_cache.IBattleDynamicObjectsCache.load (Runtime class dictionary)
- dyn_objects_cache.IBattleDynamicObjectsCache — DECLARES_METHOD → dyn_objects_cache.IBattleDynamicObjectsCache.unload (Runtime class dictionary)
- dyn_objects_cache.IBattleDynamicObjectsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- dyn_objects_cache._AirDrop — DECLARES_METHOD → dyn_objects_cache._AirDrop._asdict (Runtime class dictionary)
- dyn_objects_cache._AirDrop — DECLARES_METHOD → dyn_objects_cache._AirDrop._make (Runtime class dictionary)
- dyn_objects_cache._AirDrop — DECLARES_METHOD → dyn_objects_cache._AirDrop._replace (Runtime class dictionary)
- dyn_objects_cache._AirDrop — DECLARES_PROPERTY → dyn_objects_cache._AirDrop.dropAnimation (Runtime property descriptor)
- dyn_objects_cache._AirDrop — DECLARES_PROPERTY → dyn_objects_cache._AirDrop.model (Runtime property descriptor)
- dyn_objects_cache._AirDrop — INHERITS → __builtin__.tuple (Runtime class __bases__)
- dyn_objects_cache._BattleRoyaleBotClingDeliveryEffect — INHERITS → dyn_objects_cache._TeamRelatedEffect (Runtime class __bases__)
- dyn_objects_cache._BattleRoyaleBotDeliveryEffect — INHERITS → dyn_objects_cache._TeamRelatedEffect (Runtime class __bases__)
- dyn_objects_cache._BattleRoyaleBotDeliveryMarkerArea — INHERITS → dyn_objects_cache._TeamRelatedEffect (Runtime class __bases__)
- dyn_objects_cache._BattleRoyaleDynObjects — DECLARES_METHOD → dyn_objects_cache._BattleRoyaleDynObjects._BattleRoyaleDynObjects__onResourcesLoaded (Runtime class dictionary)
- dyn_objects_cache._BattleRoyaleDynObjects — DECLARES_METHOD → dyn_objects_cache._BattleRoyaleDynObjects.clear (Runtime class dictionary)
- dyn_objects_cache._BattleRoyaleDynObjects — DECLARES_METHOD → dyn_objects_cache._BattleRoyaleDynObjects.destroy (Runtime class dictionary)
- dyn_objects_cache._BattleRoyaleDynObjects — DECLARES_METHOD → dyn_objects_cache._BattleRoyaleDynObjects.getAirDrop (Runtime class dictionary)
- dyn_objects_cache._BattleRoyaleDynObjects — DECLARES_METHOD → dyn_objects_cache._BattleRoyaleDynObjects.getBerserkerEffects (Runtime class dictionary)
- dyn_objects_cache._BattleRoyaleDynObjects — DECLARES_METHOD → dyn_objects_cache._BattleRoyaleDynObjects.getBotClingDeliveryEffect (Runtime class dictionary)
- dyn_objects_cache._BattleRoyaleDynObjects — DECLARES_METHOD → dyn_objects_cache._BattleRoyaleDynObjects.getBotDeliveryEffect (Runtime class dictionary)
- dyn_objects_cache._BattleRoyaleDynObjects — DECLARES_METHOD → dyn_objects_cache._BattleRoyaleDynObjects.getBotDeliveryMarker (Runtime class dictionary)
- dyn_objects_cache._BattleRoyaleDynObjects — DECLARES_METHOD → dyn_objects_cache._BattleRoyaleDynObjects.getDropPlane (Runtime class dictionary)
- dyn_objects_cache._BattleRoyaleDynObjects — DECLARES_METHOD → dyn_objects_cache._BattleRoyaleDynObjects.getKamikazeActivatedEffect (Runtime class dictionary)
- dyn_objects_cache._BattleRoyaleDynObjects — DECLARES_METHOD → dyn_objects_cache._BattleRoyaleDynObjects.getLoots (Runtime class dictionary)
- dyn_objects_cache._BattleRoyaleDynObjects — DECLARES_METHOD → dyn_objects_cache._BattleRoyaleDynObjects.getMinesEffect (Runtime class dictionary)
- dyn_objects_cache._BattleRoyaleDynObjects — DECLARES_METHOD → dyn_objects_cache._BattleRoyaleDynObjects.getRepairPointEffect (Runtime class dictionary)
- dyn_objects_cache._BattleRoyaleDynObjects — DECLARES_METHOD → dyn_objects_cache._BattleRoyaleDynObjects.getStPatrickLootEffect (Runtime class dictionary)
- dyn_objects_cache._BattleRoyaleDynObjects — DECLARES_METHOD → dyn_objects_cache._BattleRoyaleDynObjects.getTrapPointEffect (Runtime class dictionary)
- dyn_objects_cache._BattleRoyaleDynObjects — DECLARES_METHOD → dyn_objects_cache._BattleRoyaleDynObjects.getVehicleRespawnEffect (Runtime class dictionary)
- dyn_objects_cache._BattleRoyaleDynObjects — DECLARES_METHOD → dyn_objects_cache._BattleRoyaleDynObjects.getVehicleUpgradeEffect (Runtime class dictionary)
- dyn_objects_cache._BattleRoyaleDynObjects — DECLARES_METHOD → dyn_objects_cache._BattleRoyaleDynObjects.init (Runtime class dictionary)
- dyn_objects_cache._BattleRoyaleDynObjects — DECLARES_PROPERTY → dyn_objects_cache._BattleRoyaleDynObjects._healPointKey (Runtime property descriptor)
- dyn_objects_cache._BattleRoyaleDynObjects — INHERITS → dyn_objects_cache._CommonForBattleRoyaleAndEpicBattleDynObjects (Runtime class __bases__)
- dyn_objects_cache._BattleRoyaleRepairPointEffect — INHERITS → dyn_objects_cache._TeamRelatedEffect (Runtime class __bases__)
- dyn_objects_cache._BattleRoyaleTrapPointEffect — INHERITS → __builtin__.object (Runtime class __bases__)
- dyn_objects_cache._BerserkerEffects — DECLARES_METHOD → dyn_objects_cache._BerserkerEffects._asdict (Runtime class dictionary)
- dyn_objects_cache._BerserkerEffects — DECLARES_METHOD → dyn_objects_cache._BerserkerEffects._make (Runtime class dictionary)
- dyn_objects_cache._BerserkerEffects — DECLARES_METHOD → dyn_objects_cache._BerserkerEffects._replace (Runtime class dictionary)
- dyn_objects_cache._BerserkerEffects — DECLARES_PROPERTY → dyn_objects_cache._BerserkerEffects.hullEffect (Runtime property descriptor)
- dyn_objects_cache._BerserkerEffects — DECLARES_PROPERTY → dyn_objects_cache._BerserkerEffects.transformPath (Runtime property descriptor)
- dyn_objects_cache._BerserkerEffects — DECLARES_PROPERTY → dyn_objects_cache._BerserkerEffects.turretEffect (Runtime property descriptor)
- dyn_objects_cache._BerserkerEffects — INHERITS → __builtin__.tuple (Runtime class __bases__)
- dyn_objects_cache._BerserkerHullEffect — INHERITS → dyn_objects_cache._SimpleEffect (Runtime class __bases__)
- dyn_objects_cache._BerserkerTurretEffect — INHERITS → dyn_objects_cache._SimpleEffect (Runtime class __bases__)
- dyn_objects_cache._CommonForBattleRoyaleAndEpicBattleDynObjects — DECLARES_METHOD → dyn_objects_cache._CommonForBattleRoyaleAndEpicBattleDynObjects.clear (Runtime class dictionary)
- dyn_objects_cache._CommonForBattleRoyaleAndEpicBattleDynObjects — DECLARES_METHOD → dyn_objects_cache._CommonForBattleRoyaleAndEpicBattleDynObjects.destroy (Runtime class dictionary)
- dyn_objects_cache._CommonForBattleRoyaleAndEpicBattleDynObjects — DECLARES_METHOD → dyn_objects_cache._CommonForBattleRoyaleAndEpicBattleDynObjects.getHealPointEffect (Runtime class dictionary)
- dyn_objects_cache._CommonForBattleRoyaleAndEpicBattleDynObjects — DECLARES_METHOD → dyn_objects_cache._CommonForBattleRoyaleAndEpicBattleDynObjects.getInspiringEffect (Runtime class dictionary)
- dyn_objects_cache._CommonForBattleRoyaleAndEpicBattleDynObjects — DECLARES_METHOD → dyn_objects_cache._CommonForBattleRoyaleAndEpicBattleDynObjects.init (Runtime class dictionary)
- dyn_objects_cache._CommonForBattleRoyaleAndEpicBattleDynObjects — DECLARES_PROPERTY → dyn_objects_cache._CommonForBattleRoyaleAndEpicBattleDynObjects._healPointKey (Runtime property descriptor)
- dyn_objects_cache._CommonForBattleRoyaleAndEpicBattleDynObjects — INHERITS → dyn_objects_cache.DynObjectsBase (Runtime class __bases__)
- dyn_objects_cache._DropPlane — DECLARES_METHOD → dyn_objects_cache._DropPlane._asdict (Runtime class dictionary)
- dyn_objects_cache._DropPlane — DECLARES_METHOD → dyn_objects_cache._DropPlane._make (Runtime class dictionary)
- dyn_objects_cache._DropPlane — DECLARES_METHOD → dyn_objects_cache._DropPlane._replace (Runtime class dictionary)
- dyn_objects_cache._DropPlane — DECLARES_PROPERTY → dyn_objects_cache._DropPlane.flyAnimation (Runtime property descriptor)
- dyn_objects_cache._DropPlane — DECLARES_PROPERTY → dyn_objects_cache._DropPlane.model (Runtime property descriptor)
- dyn_objects_cache._DropPlane — DECLARES_PROPERTY → dyn_objects_cache._DropPlane.sound (Runtime property descriptor)
- dyn_objects_cache._DropPlane — INHERITS → __builtin__.tuple (Runtime class __bases__)
- dyn_objects_cache._EpicBattleDynObjects — DECLARES_METHOD → dyn_objects_cache._EpicBattleDynObjects.getMinesEffect (Runtime class dictionary)
- dyn_objects_cache._EpicBattleDynObjects — DECLARES_METHOD → dyn_objects_cache._EpicBattleDynObjects.init (Runtime class dictionary)
- dyn_objects_cache._EpicBattleDynObjects — INHERITS → dyn_objects_cache._CommonForBattleRoyaleAndEpicBattleDynObjects (Runtime class __bases__)
- dyn_objects_cache._EpicMinesIdleEffect — INHERITS → dyn_objects_cache._TeamRelatedEffect (Runtime class __bases__)
- dyn_objects_cache._FeatureDynObjects — DECLARES_METHOD → dyn_objects_cache._FeatureDynObjects._init (Runtime class dictionary)
- dyn_objects_cache._FeatureDynObjects — DECLARES_METHOD → dyn_objects_cache._FeatureDynObjects.clear (Runtime class dictionary)
- dyn_objects_cache._FeatureDynObjects — DECLARES_METHOD → dyn_objects_cache._FeatureDynObjects.destroy (Runtime class dictionary)
- dyn_objects_cache._FeatureDynObjects — DECLARES_METHOD → dyn_objects_cache._FeatureDynObjects.init (Runtime class dictionary)
- dyn_objects_cache._FeatureDynObjects — INHERITS → dyn_objects_cache.DynObjectsBase (Runtime class __bases__)
- dyn_objects_cache._FireCircleEffects — INHERITS → dyn_objects_cache._PrefabsReader (Runtime class __bases__)
- dyn_objects_cache._KamikazeActivatedEffect — INHERITS → dyn_objects_cache._SimpleEffect (Runtime class __bases__)
- dyn_objects_cache._KillCamEffectDynObjects — DECLARES_METHOD → dyn_objects_cache._KillCamEffectDynObjects._init (Runtime class dictionary)
- dyn_objects_cache._KillCamEffectDynObjects — INHERITS → dyn_objects_cache._FeatureDynObjects (Runtime class __bases__)
- dyn_objects_cache._Loot — DECLARES_METHOD → dyn_objects_cache._Loot._asdict (Runtime class dictionary)
- dyn_objects_cache._Loot — DECLARES_METHOD → dyn_objects_cache._Loot._make (Runtime class dictionary)
- dyn_objects_cache._Loot — DECLARES_METHOD → dyn_objects_cache._Loot._replace (Runtime class dictionary)
- dyn_objects_cache._Loot — DECLARES_PROPERTY → dyn_objects_cache._Loot.prefab (Runtime property descriptor)
- dyn_objects_cache._Loot — DECLARES_PROPERTY → dyn_objects_cache._Loot.prefabPickup (Runtime property descriptor)
- dyn_objects_cache._Loot — INHERITS → __builtin__.tuple (Runtime class __bases__)
- dyn_objects_cache._MinesDestroyEffect — INHERITS → dyn_objects_cache._SimpleEffect (Runtime class __bases__)
- dyn_objects_cache._MinesEffects — DECLARES_METHOD → dyn_objects_cache._MinesEffects._asdict (Runtime class dictionary)
- dyn_objects_cache._MinesEffects — DECLARES_METHOD → dyn_objects_cache._MinesEffects._make (Runtime class dictionary)
- dyn_objects_cache._MinesEffects — DECLARES_METHOD → dyn_objects_cache._MinesEffects._replace (Runtime class dictionary)
- dyn_objects_cache._MinesEffects — DECLARES_PROPERTY → dyn_objects_cache._MinesEffects.activationEffect (Runtime property descriptor)
- dyn_objects_cache._MinesEffects — DECLARES_PROPERTY → dyn_objects_cache._MinesEffects.blowUpEffectName (Runtime property descriptor)
- dyn_objects_cache._MinesEffects — DECLARES_PROPERTY → dyn_objects_cache._MinesEffects.destroyEffect (Runtime property descriptor)
- dyn_objects_cache._MinesEffects — DECLARES_PROPERTY → dyn_objects_cache._MinesEffects.idleEffect (Runtime property descriptor)
- dyn_objects_cache._MinesEffects — DECLARES_PROPERTY → dyn_objects_cache._MinesEffects.placeMinesEffect (Runtime property descriptor)
- dyn_objects_cache._MinesEffects — DECLARES_PROPERTY → dyn_objects_cache._MinesEffects.plantEffect (Runtime property descriptor)
- dyn_objects_cache._MinesEffects — INHERITS → __builtin__.tuple (Runtime class __bases__)
- dyn_objects_cache._MinesIdleEffect — INHERITS → dyn_objects_cache._TeamRelatedEffect (Runtime class __bases__)
- dyn_objects_cache._MinesPlantEffect — INHERITS → dyn_objects_cache._SimpleEffect (Runtime class __bases__)
- dyn_objects_cache._PointsOfInterestConfig — DECLARES_METHOD → dyn_objects_cache._PointsOfInterestConfig.createFromXML (Runtime class dictionary)
- dyn_objects_cache._PointsOfInterestConfig — DECLARES_METHOD → dyn_objects_cache._PointsOfInterestConfig.getPointOfInterestPrefab (Runtime class dictionary)
- dyn_objects_cache._PointsOfInterestConfig — DECLARES_METHOD → dyn_objects_cache._PointsOfInterestConfig.getPrefabs (Runtime class dictionary)
- dyn_objects_cache._PointsOfInterestConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- dyn_objects_cache._PrefabsReader — DECLARES_PROPERTY → dyn_objects_cache._PrefabsReader.prefabs (Runtime property descriptor)
- dyn_objects_cache._PrefabsReader — INHERITS → __builtin__.object (Runtime class __bases__)
- dyn_objects_cache._ScenariosEffect — DECLARES_METHOD → dyn_objects_cache._ScenariosEffect._asdict (Runtime class dictionary)
- dyn_objects_cache._ScenariosEffect — DECLARES_METHOD → dyn_objects_cache._ScenariosEffect._make (Runtime class dictionary)
- dyn_objects_cache._ScenariosEffect — DECLARES_METHOD → dyn_objects_cache._ScenariosEffect._replace (Runtime class dictionary)
- dyn_objects_cache._ScenariosEffect — DECLARES_PROPERTY → dyn_objects_cache._ScenariosEffect.offset (Runtime property descriptor)
- dyn_objects_cache._ScenariosEffect — DECLARES_PROPERTY → dyn_objects_cache._ScenariosEffect.path (Runtime property descriptor)
- dyn_objects_cache._ScenariosEffect — DECLARES_PROPERTY → dyn_objects_cache._ScenariosEffect.rate (Runtime property descriptor)
- dyn_objects_cache._ScenariosEffect — DECLARES_PROPERTY → dyn_objects_cache._ScenariosEffect.scaleRatio (Runtime property descriptor)
- dyn_objects_cache._ScenariosEffect — INHERITS → __builtin__.tuple (Runtime class __bases__)
- dyn_objects_cache._SimpleEffect — INHERITS → __builtin__.object (Runtime class __bases__)
- dyn_objects_cache._SpawnPointsConfig — DECLARES_METHOD → dyn_objects_cache._SpawnPointsConfig._SpawnPointsConfig__readColors (Runtime class dictionary)
- dyn_objects_cache._SpawnPointsConfig — DECLARES_METHOD → dyn_objects_cache._SpawnPointsConfig._SpawnPointsConfig__readVisualsPath (Runtime class dictionary)
- dyn_objects_cache._SpawnPointsConfig — DECLARES_METHOD → dyn_objects_cache._SpawnPointsConfig.createFromXML (Runtime class dictionary)
- dyn_objects_cache._SpawnPointsConfig — DECLARES_METHOD → dyn_objects_cache._SpawnPointsConfig.getColor (Runtime class dictionary)
- dyn_objects_cache._SpawnPointsConfig — DECLARES_METHOD → dyn_objects_cache._SpawnPointsConfig.getVisualPath (Runtime class dictionary)
- dyn_objects_cache._SpawnPointsConfig — DECLARES_PROPERTY → dyn_objects_cache._SpawnPointsConfig.overTerrainHeight (Runtime property descriptor)
- dyn_objects_cache._SpawnPointsConfig — DECLARES_PROPERTY → dyn_objects_cache._SpawnPointsConfig.size (Runtime property descriptor)
- dyn_objects_cache._SpawnPointsConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- dyn_objects_cache._StPatrickLootEffect — INHERITS → dyn_objects_cache._PrefabsReader (Runtime class __bases__)
- dyn_objects_cache._StrongholdDynObjects — DECLARES_METHOD → dyn_objects_cache._StrongholdDynObjects.getInspiringEffect (Runtime class dictionary)
- dyn_objects_cache._StrongholdDynObjects — DECLARES_METHOD → dyn_objects_cache._StrongholdDynObjects.init (Runtime class dictionary)
- dyn_objects_cache._StrongholdDynObjects — INHERITS → dyn_objects_cache.DynObjectsBase (Runtime class __bases__)
- dyn_objects_cache._TeamRelatedEffect — INHERITS → __builtin__.object (Runtime class __bases__)
- dyn_objects_cache._TerrainCircleSettings — DECLARES_METHOD → dyn_objects_cache._TerrainCircleSettings._asdict (Runtime class dictionary)
- dyn_objects_cache._TerrainCircleSettings — DECLARES_METHOD → dyn_objects_cache._TerrainCircleSettings._make (Runtime class dictionary)
- dyn_objects_cache._TerrainCircleSettings — DECLARES_METHOD → dyn_objects_cache._TerrainCircleSettings._replace (Runtime class dictionary)
- dyn_objects_cache._TerrainCircleSettings — DECLARES_PROPERTY → dyn_objects_cache._TerrainCircleSettings.color (Runtime property descriptor)
- dyn_objects_cache._TerrainCircleSettings — DECLARES_PROPERTY → dyn_objects_cache._TerrainCircleSettings.cutOffAngle (Runtime property descriptor)
- dyn_objects_cache._TerrainCircleSettings — DECLARES_PROPERTY → dyn_objects_cache._TerrainCircleSettings.cutOffDistance (Runtime property descriptor)
- dyn_objects_cache._TerrainCircleSettings — DECLARES_PROPERTY → dyn_objects_cache._TerrainCircleSettings.enableAccurateCollision (Runtime property descriptor)
- dyn_objects_cache._TerrainCircleSettings — DECLARES_PROPERTY → dyn_objects_cache._TerrainCircleSettings.enableWaterCollision (Runtime property descriptor)
- dyn_objects_cache._TerrainCircleSettings — DECLARES_PROPERTY → dyn_objects_cache._TerrainCircleSettings.maxHeight (Runtime property descriptor)
- dyn_objects_cache._TerrainCircleSettings — DECLARES_PROPERTY → dyn_objects_cache._TerrainCircleSettings.maxUpdateInterval (Runtime property descriptor)
- dyn_objects_cache._TerrainCircleSettings — DECLARES_PROPERTY → dyn_objects_cache._TerrainCircleSettings.minHeight (Runtime property descriptor)
- dyn_objects_cache._TerrainCircleSettings — DECLARES_PROPERTY → dyn_objects_cache._TerrainCircleSettings.modelPath (Runtime property descriptor)
- dyn_objects_cache._TerrainCircleSettings — DECLARES_PROPERTY → dyn_objects_cache._TerrainCircleSettings.overTerrainHeight (Runtime property descriptor)
- dyn_objects_cache._TerrainCircleSettings — INHERITS → __builtin__.tuple (Runtime class __bases__)
- dyn_objects_cache._VehicleRespawnEffects — INHERITS → dyn_objects_cache._PrefabsReader (Runtime class __bases__)
- dyn_objects_cache._VehicleUpgradeEffect — INHERITS → dyn_objects_cache._SimpleEffect (Runtime class __bases__)
- dyn_objects_cache — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- dyn_objects_cache — IMPORTS → BigWorld (Runtime module namespace reference)
- dyn_objects_cache — IMPORTS → CGF (Runtime module namespace reference)
- dyn_objects_cache — IMPORTS → logging (Runtime module namespace reference)
- dyn_objects_cache — IMPORTS → resource_helper (Runtime module namespace reference)
- dyn_objects_cache — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:24Z | runtime_introspection | Read-only REPL inventory: 170 symbols and 154 relationships.
