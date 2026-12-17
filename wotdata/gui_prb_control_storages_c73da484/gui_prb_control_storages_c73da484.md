# gui.prb_control.storages runtime API

- Module: gui.prb_control.storages
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:28:07Z
- Symbols: 62
- Resources: 0

## Runtime symbols

### gui.prb_control.storages

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "EventBattlesStorage", 
    "LocalStorage", 
    "MapboxStorage", 
    "MapsTrainingStorage", 
    "PrbStorageDecorator", 
    "RECENT_PRB_STORAGE", 
    "RankedStorage", 
    "RecentPrbStorage", 
    "SoftException", 
    "StrongholdStorage", 
    "TournamentStorage", 
    "TrainingStorage", 
    "WinbackStorage", 
    "_C_NAMES", 
    "_C_TYPE", 
    "_P_NAMES", 
    "_P_TYPE", 
    "_Q_NAMES", 
    "_Q_TYPE", 
    "_makeLegacyName", 
    "_makeUniqueName", 
    "collectAllStorages", 
    "collectPrbStorage", 
    "event_battles_storage", 
    "legacy_storage_getter", 
    "local_storage", 
    "makeQueueName", 
    "mapbox_storage", 
    "maps_training_storage", 
    "prb_storage", 
    "prequeue_storage_getter", 
    "ranked_storage", 
    "registerPrbStorage", 
    "storage_getter", 
    "stronghold_storage", 
    "tournament_storage", 
    "winback_storage"
  ]
}

### gui.prb_control.storages.EventBattlesStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_GUI_TYPE"
  ], 
  "bases": [
    "gui.prb_control.storages.local_storage.SessionStorage"
  ]
}

### gui.prb_control.storages.LocalStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "clear", 
    "fini", 
    "init", 
    "isModeSelected", 
    "onAvatarBecomePlayer", 
    "release", 
    "suspend", 
    "swap"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.storages.LocalStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.storages.LocalStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/storages/local_storage.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.storages.LocalStorage.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.storages.LocalStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/storages/local_storage.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.storages.LocalStorage.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.storages.LocalStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/storages/local_storage.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.storages.LocalStorage.isModeSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.storages.LocalStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/storages/local_storage.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.storages.LocalStorage.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.storages.LocalStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/storages/local_storage.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.storages.LocalStorage.release

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.storages.LocalStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/storages/local_storage.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.prb_control.storages.LocalStorage.suspend

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.storages.LocalStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/storages/local_storage.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.storages.LocalStorage.swap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.storages.LocalStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/storages/local_storage.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.storages.MapboxStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_MapboxStorage__mapboxCtrl", 
    "_determineSelection", 
    "isModeSelected"
  ], 
  "bases": [
    "gui.prb_control.storages.local_storage.SessionStorage"
  ]
}

### gui.prb_control.storages.MapboxStorage._determineSelection

- Kind: method
- Signature: (self, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.storages.MapboxStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaVisitor"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/storages/mapbox_storage.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.storages.MapboxStorage.isModeSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.storages.MapboxStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/storages/mapbox_storage.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.storages.MapsTrainingStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_determineSelection", 
    "isModeSelected", 
    "mapsTrainingController"
  ], 
  "bases": [
    "gui.prb_control.storages.local_storage.SessionStorage"
  ]
}

### gui.prb_control.storages.MapsTrainingStorage._determineSelection

- Kind: method
- Signature: (self, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.storages.MapsTrainingStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaVisitor"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/storages/maps_training_storage.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.storages.MapsTrainingStorage.isModeSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.storages.MapsTrainingStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/storages/maps_training_storage.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.storages.PrbStorageDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "clear", 
    "fini", 
    "init", 
    "onAvatarBecomePlayer", 
    "swap"
  ], 
  "bases": [
    "gui.prb_control.storages.local_storage.LocalStorage"
  ]
}

### gui.prb_control.storages.PrbStorageDecorator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.storages.PrbStorageDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/storages/__init__.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.storages.PrbStorageDecorator.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.storages.PrbStorageDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/storages/__init__.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.storages.PrbStorageDecorator.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.storages.PrbStorageDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/storages/__init__.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.storages.PrbStorageDecorator.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.storages.PrbStorageDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/storages/__init__.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.storages.PrbStorageDecorator.swap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.storages.PrbStorageDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/storages/__init__.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.storages.RECENT_PRB_STORAGE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.prb_control.storages.RankedStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_GUI_TYPE"
  ], 
  "bases": [
    "gui.prb_control.storages.local_storage.SessionStorage"
  ]
}

### gui.prb_control.storages.RecentPrbStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_queueType", 
    "clear", 
    "isModeSelected", 
    "onAvatarBecomePlayer", 
    "queueType"
  ], 
  "bases": [
    "gui.prb_control.storages.local_storage.LocalStorage"
  ]
}

### gui.prb_control.storages.RecentPrbStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.storages.RecentPrbStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/storages/local_storage.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.storages.RecentPrbStorage.isModeSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.storages.RecentPrbStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/storages/local_storage.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.storages.RecentPrbStorage.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.storages.RecentPrbStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/storages/local_storage.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.storages.RecentPrbStorage.queueType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.storages.RecentPrbStorage"
}

### gui.prb_control.storages.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### gui.prb_control.storages.StrongholdStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_animationIdx", 
    "clear", 
    "fini", 
    "getActiveAnimationIdx", 
    "setActiveAnimationIdx", 
    "suspend"
  ], 
  "bases": [
    "gui.prb_control.storages.local_storage.LocalStorage"
  ]
}

### gui.prb_control.storages.StrongholdStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.storages.StrongholdStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/storages/stronghold_storage.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.storages.StrongholdStorage.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.storages.StrongholdStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/storages/stronghold_storage.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.storages.StrongholdStorage.getActiveAnimationIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.storages.StrongholdStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/storages/stronghold_storage.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.storages.StrongholdStorage.setActiveAnimationIdx

- Kind: method
- Signature: (self, animIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.storages.StrongholdStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "animIdx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/storages/stronghold_storage.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.storages.StrongholdStorage.suspend

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.storages.StrongholdStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/storages/stronghold_storage.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.storages.TournamentStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_animationIdx", 
    "clear", 
    "fini", 
    "getActiveAnimationIdx", 
    "setActiveAnimationIdx", 
    "suspend"
  ], 
  "bases": [
    "gui.prb_control.storages.local_storage.LocalStorage"
  ]
}

### gui.prb_control.storages.TournamentStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.storages.TournamentStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/storages/tournament_storage.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.storages.TournamentStorage.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.storages.TournamentStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/storages/tournament_storage.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.storages.TournamentStorage.getActiveAnimationIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.storages.TournamentStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/storages/tournament_storage.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.storages.TournamentStorage.setActiveAnimationIdx

- Kind: method
- Signature: (self, animIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.storages.TournamentStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "animIdx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/storages/tournament_storage.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.storages.TournamentStorage.suspend

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.storages.TournamentStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/storages/tournament_storage.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.storages.TrainingStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "arenaGuiType", 
    "clear", 
    "isObserver", 
    "suspend"
  ], 
  "bases": [
    "gui.prb_control.storages.local_storage.LocalStorage"
  ]
}

### gui.prb_control.storages.TrainingStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.storages.TrainingStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/storages/prb_storage.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.storages.TrainingStorage.suspend

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.storages.TrainingStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/storages/prb_storage.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.storages.WinbackStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_WinbackStorage__winbackController", 
    "_determineSelection", 
    "isModeAvailable", 
    "isModeSelected"
  ], 
  "bases": [
    "gui.prb_control.storages.local_storage.SessionStorage"
  ]
}

### gui.prb_control.storages.WinbackStorage._determineSelection

- Kind: method
- Signature: (self, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.storages.WinbackStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaVisitor"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/storages/winback_storage.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.storages.WinbackStorage.isModeAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.storages.WinbackStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/storages/winback_storage.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.storages.WinbackStorage.isModeSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.storages.WinbackStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/storages/winback_storage.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.storages._C_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "LEGACY", 
    "PREQUEUE", 
    "UNIT", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.storages._P_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "CLUBS", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANY", 
    "CREATE_EX_FROM_SERVER", 
    "CREATE_EX_FROM_WEB", 
    "CREATE_FROM_CLIENT", 
    "CREATE_FROM_WEB", 
    "EPIC", 
    "EPIC_PREBATTLES", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXTERNAL_PREBATTLES", 
    "E_SPORT_COMMON", 
    "FALLOUT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "JOIN_EX", 
    "LAST_STAND", 
    "LEGACY_PREBATTLES", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NONE", 
    "RANGE", 
    "REMOVED", 
    "RTS", 
    "RTS_PREBATTLES", 
    "RTS_TRAINING", 
    "SQUAD", 
    "SQUAD_PREBATTLES", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "TOURNAMENT", 
    "TRAINING", 
    "TRAININGS", 
    "TRAINING_COMP7", 
    "TRANSFER_PREBATTLES", 
    "UNIT", 
    "UNIT_MGR_PREBATTLES"
  ], 
  "bases": []
}

### gui.prb_control.storages._Q_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "ALL", 
    "BASE_ON_DEQUEUE", 
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANIES", 
    "EPIC", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOMS", 
    "RANDOM_NP2", 
    "RANKED", 
    "REMOVED", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BOOTCAMP", 
    "SPEC_BATTLE", 
    "STORY_MODE", 
    "STRONGHOLD_UNITS", 
    "TOURNAMENT_UNITS", 
    "UNITS", 
    "UNIT_ASSEMBLER", 
    "UNKNOWN", 
    "VOLUNTEERS", 
    "WINBACK"
  ], 
  "bases": []
}

### gui.prb_control.storages._makeLegacyName

- Kind: function
- Signature: (legacyType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "legacyType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/storages/__init__.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.storages._makeUniqueName

- Kind: function
- Signature: (ctrlName, entityName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "ctrlName", 
      "entityName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/storages/__init__.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.storages.collectAllStorages

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 375, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.storages.collectPrbStorage

- Kind: function
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.storages.legacy_storage_getter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.storages.storage_getter"
  ]
}

### gui.prb_control.storages.makeQueueName

- Kind: function
- Signature: (queueType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "queueType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/storages/__init__.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.storages.prequeue_storage_getter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.storages.storage_getter"
  ]
}

### gui.prb_control.storages.registerPrbStorage

- Kind: function
- Signature: (name, storage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "name", 
      "storage"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.storages.storage_getter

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.prb_control.storages.EventBattlesStorage — INHERITS → gui.prb_control.storages.local_storage.SessionStorage (Runtime class __bases__)
- gui.prb_control.storages.LocalStorage — DECLARES_METHOD → gui.prb_control.storages.LocalStorage.clear (Runtime class dictionary)
- gui.prb_control.storages.LocalStorage — DECLARES_METHOD → gui.prb_control.storages.LocalStorage.fini (Runtime class dictionary)
- gui.prb_control.storages.LocalStorage — DECLARES_METHOD → gui.prb_control.storages.LocalStorage.init (Runtime class dictionary)
- gui.prb_control.storages.LocalStorage — DECLARES_METHOD → gui.prb_control.storages.LocalStorage.isModeSelected (Runtime class dictionary)
- gui.prb_control.storages.LocalStorage — DECLARES_METHOD → gui.prb_control.storages.LocalStorage.onAvatarBecomePlayer (Runtime class dictionary)
- gui.prb_control.storages.LocalStorage — DECLARES_METHOD → gui.prb_control.storages.LocalStorage.release (Runtime class dictionary)
- gui.prb_control.storages.LocalStorage — DECLARES_METHOD → gui.prb_control.storages.LocalStorage.suspend (Runtime class dictionary)
- gui.prb_control.storages.LocalStorage — DECLARES_METHOD → gui.prb_control.storages.LocalStorage.swap (Runtime class dictionary)
- gui.prb_control.storages.LocalStorage — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.storages.MapboxStorage — DECLARES_METHOD → gui.prb_control.storages.MapboxStorage._determineSelection (Runtime class dictionary)
- gui.prb_control.storages.MapboxStorage — DECLARES_METHOD → gui.prb_control.storages.MapboxStorage.isModeSelected (Runtime class dictionary)
- gui.prb_control.storages.MapboxStorage — INHERITS → gui.prb_control.storages.local_storage.SessionStorage (Runtime class __bases__)
- gui.prb_control.storages.MapsTrainingStorage — DECLARES_METHOD → gui.prb_control.storages.MapsTrainingStorage._determineSelection (Runtime class dictionary)
- gui.prb_control.storages.MapsTrainingStorage — DECLARES_METHOD → gui.prb_control.storages.MapsTrainingStorage.isModeSelected (Runtime class dictionary)
- gui.prb_control.storages.MapsTrainingStorage — INHERITS → gui.prb_control.storages.local_storage.SessionStorage (Runtime class __bases__)
- gui.prb_control.storages.PrbStorageDecorator — DECLARES_METHOD → gui.prb_control.storages.PrbStorageDecorator.clear (Runtime class dictionary)
- gui.prb_control.storages.PrbStorageDecorator — DECLARES_METHOD → gui.prb_control.storages.PrbStorageDecorator.fini (Runtime class dictionary)
- gui.prb_control.storages.PrbStorageDecorator — DECLARES_METHOD → gui.prb_control.storages.PrbStorageDecorator.init (Runtime class dictionary)
- gui.prb_control.storages.PrbStorageDecorator — DECLARES_METHOD → gui.prb_control.storages.PrbStorageDecorator.onAvatarBecomePlayer (Runtime class dictionary)
- gui.prb_control.storages.PrbStorageDecorator — DECLARES_METHOD → gui.prb_control.storages.PrbStorageDecorator.swap (Runtime class dictionary)
- gui.prb_control.storages.PrbStorageDecorator — INHERITS → gui.prb_control.storages.local_storage.LocalStorage (Runtime class __bases__)
- gui.prb_control.storages.RankedStorage — INHERITS → gui.prb_control.storages.local_storage.SessionStorage (Runtime class __bases__)
- gui.prb_control.storages.RecentPrbStorage — DECLARES_METHOD → gui.prb_control.storages.RecentPrbStorage.clear (Runtime class dictionary)
- gui.prb_control.storages.RecentPrbStorage — DECLARES_METHOD → gui.prb_control.storages.RecentPrbStorage.isModeSelected (Runtime class dictionary)
- gui.prb_control.storages.RecentPrbStorage — DECLARES_METHOD → gui.prb_control.storages.RecentPrbStorage.onAvatarBecomePlayer (Runtime class dictionary)
- gui.prb_control.storages.RecentPrbStorage — DECLARES_PROPERTY → gui.prb_control.storages.RecentPrbStorage.queueType (Runtime property descriptor)
- gui.prb_control.storages.RecentPrbStorage — INHERITS → gui.prb_control.storages.local_storage.LocalStorage (Runtime class __bases__)
- gui.prb_control.storages.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.prb_control.storages.StrongholdStorage — DECLARES_METHOD → gui.prb_control.storages.StrongholdStorage.clear (Runtime class dictionary)
- gui.prb_control.storages.StrongholdStorage — DECLARES_METHOD → gui.prb_control.storages.StrongholdStorage.fini (Runtime class dictionary)
- gui.prb_control.storages.StrongholdStorage — DECLARES_METHOD → gui.prb_control.storages.StrongholdStorage.getActiveAnimationIdx (Runtime class dictionary)
- gui.prb_control.storages.StrongholdStorage — DECLARES_METHOD → gui.prb_control.storages.StrongholdStorage.setActiveAnimationIdx (Runtime class dictionary)
- gui.prb_control.storages.StrongholdStorage — DECLARES_METHOD → gui.prb_control.storages.StrongholdStorage.suspend (Runtime class dictionary)
- gui.prb_control.storages.StrongholdStorage — INHERITS → gui.prb_control.storages.local_storage.LocalStorage (Runtime class __bases__)
- gui.prb_control.storages.TournamentStorage — DECLARES_METHOD → gui.prb_control.storages.TournamentStorage.clear (Runtime class dictionary)
- gui.prb_control.storages.TournamentStorage — DECLARES_METHOD → gui.prb_control.storages.TournamentStorage.fini (Runtime class dictionary)
- gui.prb_control.storages.TournamentStorage — DECLARES_METHOD → gui.prb_control.storages.TournamentStorage.getActiveAnimationIdx (Runtime class dictionary)
- gui.prb_control.storages.TournamentStorage — DECLARES_METHOD → gui.prb_control.storages.TournamentStorage.setActiveAnimationIdx (Runtime class dictionary)
- gui.prb_control.storages.TournamentStorage — DECLARES_METHOD → gui.prb_control.storages.TournamentStorage.suspend (Runtime class dictionary)
- gui.prb_control.storages.TournamentStorage — INHERITS → gui.prb_control.storages.local_storage.LocalStorage (Runtime class __bases__)
- gui.prb_control.storages.TrainingStorage — DECLARES_METHOD → gui.prb_control.storages.TrainingStorage.clear (Runtime class dictionary)
- gui.prb_control.storages.TrainingStorage — DECLARES_METHOD → gui.prb_control.storages.TrainingStorage.suspend (Runtime class dictionary)
- gui.prb_control.storages.TrainingStorage — INHERITS → gui.prb_control.storages.local_storage.LocalStorage (Runtime class __bases__)
- gui.prb_control.storages.WinbackStorage — DECLARES_METHOD → gui.prb_control.storages.WinbackStorage._determineSelection (Runtime class dictionary)
- gui.prb_control.storages.WinbackStorage — DECLARES_METHOD → gui.prb_control.storages.WinbackStorage.isModeAvailable (Runtime class dictionary)
- gui.prb_control.storages.WinbackStorage — DECLARES_METHOD → gui.prb_control.storages.WinbackStorage.isModeSelected (Runtime class dictionary)
- gui.prb_control.storages.WinbackStorage — INHERITS → gui.prb_control.storages.local_storage.SessionStorage (Runtime class __bases__)
- gui.prb_control.storages._C_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.storages.legacy_storage_getter — INHERITS → gui.prb_control.storages.storage_getter (Runtime class __bases__)
- gui.prb_control.storages.prequeue_storage_getter — INHERITS → gui.prb_control.storages.storage_getter (Runtime class __bases__)
- gui.prb_control.storages.storage_getter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.storages — IMPORTS → gui.prb_control.storages.event_battles_storage (Runtime module namespace reference)
- gui.prb_control.storages — IMPORTS → gui.prb_control.storages.local_storage (Runtime module namespace reference)
- gui.prb_control.storages — IMPORTS → gui.prb_control.storages.mapbox_storage (Runtime module namespace reference)
- gui.prb_control.storages — IMPORTS → gui.prb_control.storages.maps_training_storage (Runtime module namespace reference)
- gui.prb_control.storages — IMPORTS → gui.prb_control.storages.prb_storage (Runtime module namespace reference)
- gui.prb_control.storages — IMPORTS → gui.prb_control.storages.ranked_storage (Runtime module namespace reference)
- gui.prb_control.storages — IMPORTS → gui.prb_control.storages.stronghold_storage (Runtime module namespace reference)
- gui.prb_control.storages — IMPORTS → gui.prb_control.storages.tournament_storage (Runtime module namespace reference)
- gui.prb_control.storages — IMPORTS → gui.prb_control.storages.winback_storage (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:28:07Z | runtime_introspection | Read-only REPL inventory: 62 symbols and 61 relationships.
