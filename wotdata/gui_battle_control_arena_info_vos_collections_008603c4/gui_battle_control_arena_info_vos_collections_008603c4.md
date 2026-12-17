# gui.battle_control.arena_info.vos_collections runtime API

- Module: gui.battle_control.arena_info.vos_collections
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:05:52Z
- Symbols: 51
- Resources: 0

## Runtime symbols

### gui.battle_control.arena_info.vos_collections

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "ActiveVehiclesItemsCollection", 
    "AliveItemsCollection", 
    "AllyItemsCollection", 
    "EPIC_BATTLE_KEYS", 
    "EPIC_RANDOM_KEYS", 
    "EnemyItemsCollection", 
    "EpicRankSortKey", 
    "FragCorrelationSortKey", 
    "RankSortKey", 
    "RankedVehicleInfoSortKey", 
    "RespawnSortKey", 
    "SortKey", 
    "SpawnGroupVehicleInfoSortKey", 
    "SquadmanSpawnGroupVehicleInfoSortKey", 
    "SquadmanVehicleInfoSortKey", 
    "TeamVehiclesInfoCollection", 
    "VehicleInfoSortKey", 
    "VehiclesInfoCollection", 
    "VehiclesItemsCollection", 
    "_Collection", 
    "absolute_import", 
    "cmp", 
    "lmap"
  ]
}

### gui.battle_control.arena_info.vos_collections.ActiveVehiclesItemsCollection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_buildSeq"
  ], 
  "bases": [
    "gui.battle_control.arena_info.vos_collections.VehiclesItemsCollection"
  ]
}

### gui.battle_control.arena_info.vos_collections.ActiveVehiclesItemsCollection._buildSeq

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.vos_collections.ActiveVehiclesItemsCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/vos_collections.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.vos_collections.AliveItemsCollection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_buildSeq", 
    "_collection"
  ], 
  "bases": [
    "gui.battle_control.arena_info.vos_collections.VehiclesItemsCollection"
  ]
}

### gui.battle_control.arena_info.vos_collections.AliveItemsCollection._buildSeq

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.vos_collections.AliveItemsCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/vos_collections.py", 
    "first_line": 322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.vos_collections.AllyItemsCollection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_buildSeq"
  ], 
  "bases": [
    "gui.battle_control.arena_info.vos_collections.VehiclesItemsCollection"
  ]
}

### gui.battle_control.arena_info.vos_collections.AllyItemsCollection._buildSeq

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.vos_collections.AllyItemsCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/vos_collections.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.vos_collections.EPIC_BATTLE_KEYS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "HAS_RESPAWNS", 
    "PHYSICAL_SECTOR", 
    "PLAYER_GROUP", 
    "RANK", 
    "getKeys", 
    "getSortingKeys"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.arena_info.vos_collections.EPIC_BATTLE_KEYS.getKeys

- Kind: method
- Signature: (static=True)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.vos_collections.EPIC_BATTLE_KEYS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "static"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.vos_collections.EPIC_BATTLE_KEYS.getSortingKeys

- Kind: method
- Signature: (static=True)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.vos_collections.EPIC_BATTLE_KEYS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "static"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.vos_collections.EPIC_RANDOM_KEYS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "PLAYER_GROUP", 
    "getKeys", 
    "getSortingKeys"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.arena_info.vos_collections.EPIC_RANDOM_KEYS.getKeys

- Kind: method
- Signature: (static=True)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.vos_collections.EPIC_RANDOM_KEYS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "static"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.vos_collections.EPIC_RANDOM_KEYS.getSortingKeys

- Kind: method
- Signature: (static=True)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.vos_collections.EPIC_RANDOM_KEYS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "static"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.vos_collections.EnemyItemsCollection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_buildSeq"
  ], 
  "bases": [
    "gui.battle_control.arena_info.vos_collections.VehiclesItemsCollection"
  ]
}

### gui.battle_control.arena_info.vos_collections.EnemyItemsCollection._buildSeq

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.vos_collections.EnemyItemsCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/vos_collections.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.vos_collections.EpicRankSortKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_cmp"
  ], 
  "bases": [
    "gui.battle_control.arena_info.vos_collections.VehicleInfoSortKey"
  ]
}

### gui.battle_control.arena_info.vos_collections.EpicRankSortKey._cmp

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.vos_collections.EpicRankSortKey", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/vos_collections.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.vos_collections.FragCorrelationSortKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_cmp"
  ], 
  "bases": [
    "gui.battle_control.arena_info.vos_collections.VehicleInfoSortKey"
  ]
}

### gui.battle_control.arena_info.vos_collections.FragCorrelationSortKey._cmp

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.vos_collections.FragCorrelationSortKey", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/vos_collections.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.vos_collections.RankSortKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_cmp"
  ], 
  "bases": [
    "gui.battle_control.arena_info.vos_collections.VehicleInfoSortKey"
  ]
}

### gui.battle_control.arena_info.vos_collections.RankSortKey._cmp

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.vos_collections.RankSortKey", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/vos_collections.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.vos_collections.RankedVehicleInfoSortKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_cmp"
  ], 
  "bases": [
    "gui.battle_control.arena_info.vos_collections.VehicleInfoSortKey"
  ]
}

### gui.battle_control.arena_info.vos_collections.RankedVehicleInfoSortKey._cmp

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.vos_collections.RankedVehicleInfoSortKey", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/vos_collections.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.vos_collections.RespawnSortKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_cmp"
  ], 
  "bases": [
    "gui.battle_control.arena_info.vos_collections.VehicleInfoSortKey"
  ]
}

### gui.battle_control.arena_info.vos_collections.RespawnSortKey._cmp

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.vos_collections.RespawnSortKey", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/vos_collections.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.vos_collections.SortKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_cmp"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.arena_info.vos_collections.SortKey._cmp

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.vos_collections.SortKey", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/sort_key.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.vos_collections.SpawnGroupVehicleInfoSortKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_cmp"
  ], 
  "bases": [
    "gui.battle_control.arena_info.vos_collections.VehicleInfoSortKey"
  ]
}

### gui.battle_control.arena_info.vos_collections.SpawnGroupVehicleInfoSortKey._cmp

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.vos_collections.SpawnGroupVehicleInfoSortKey", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/vos_collections.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.vos_collections.SquadmanSpawnGroupVehicleInfoSortKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_cmp", 
    "prebattleID"
  ], 
  "bases": [
    "gui.battle_control.arena_info.vos_collections.SpawnGroupVehicleInfoSortKey"
  ]
}

### gui.battle_control.arena_info.vos_collections.SquadmanSpawnGroupVehicleInfoSortKey._cmp

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.vos_collections.SquadmanSpawnGroupVehicleInfoSortKey", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/vos_collections.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.vos_collections.SquadmanVehicleInfoSortKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_cmp", 
    "prebattleID"
  ], 
  "bases": [
    "gui.battle_control.arena_info.vos_collections.VehicleInfoSortKey"
  ]
}

### gui.battle_control.arena_info.vos_collections.SquadmanVehicleInfoSortKey._cmp

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.vos_collections.SquadmanVehicleInfoSortKey", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/vos_collections.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.vos_collections.TeamVehiclesInfoCollection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_buildSeq", 
    "_team"
  ], 
  "bases": [
    "gui.battle_control.arena_info.vos_collections._Collection"
  ]
}

### gui.battle_control.arena_info.vos_collections.TeamVehiclesInfoCollection._buildSeq

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.vos_collections.TeamVehiclesInfoCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/vos_collections.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.vos_collections.VehicleInfoSortKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_cmp", 
    "vInfoVO", 
    "vStatsVO"
  ], 
  "bases": [
    "gui.shared.sort_key.SortKey"
  ]
}

### gui.battle_control.arena_info.vos_collections.VehicleInfoSortKey._cmp

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.vos_collections.VehicleInfoSortKey", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/vos_collections.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.vos_collections.VehiclesInfoCollection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_buildSeq"
  ], 
  "bases": [
    "gui.battle_control.arena_info.vos_collections._Collection"
  ]
}

### gui.battle_control.arena_info.vos_collections.VehiclesInfoCollection._buildSeq

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.vos_collections.VehiclesInfoCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/vos_collections.py", 
    "first_line": 261, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.vos_collections.VehiclesItemsCollection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_buildSeq", 
    "_getID"
  ], 
  "bases": [
    "gui.battle_control.arena_info.vos_collections._Collection"
  ]
}

### gui.battle_control.arena_info.vos_collections.VehiclesItemsCollection._buildSeq

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.vos_collections.VehiclesItemsCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/vos_collections.py", 
    "first_line": 279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.vos_collections.VehiclesItemsCollection._getID

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.vos_collections.VehiclesItemsCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/vos_collections.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.vos_collections._Collection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_buildSeq", 
    "_getID", 
    "_sortIfNeed", 
    "_sortKey", 
    "count", 
    "ids", 
    "iterator"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.arena_info.vos_collections._Collection._buildSeq

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.vos_collections._Collection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/vos_collections.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.vos_collections._Collection._getID

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.vos_collections._Collection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/vos_collections.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.vos_collections._Collection._sortIfNeed

- Kind: method
- Signature: (self, seq)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.vos_collections._Collection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seq"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/vos_collections.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.vos_collections._Collection.count

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.vos_collections._Collection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/vos_collections.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.vos_collections._Collection.ids

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.vos_collections._Collection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/vos_collections.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.vos_collections._Collection.iterator

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.vos_collections._Collection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaDP"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/vos_collections.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.vos_collections.cmp

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

cmp(x, y) -> integer

Return negative if x<y, zero if x==y, positive if x>y.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "cmp(x, y) -> integer\n\nReturn negative if x<y, zero if x==y, positive if x>y.", 
    "kind": "native_callable"
  }
}

### gui.battle_control.arena_info.vos_collections.lmap

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

map(function, sequence[, sequence, ...]) -> list

Return a list of the results of applying the function to the items of
the argument sequence(s).  If more than one sequence is given, the
function is called with an argument list consisting of the corresponding
item of each sequence, substituting None for missing values when not all
sequences have the same length.  If the function is None, return a list of
the items of the sequence (or a list of tuples if more than one sequence).

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "map(function, sequence[, sequence, ...]) -> list\n\nReturn a list of the results of applying the function to the items of\nthe argument sequence(s).  If more than one sequence is given, the\nfunction is called with an argument list consisting of the corresponding\nitem of each sequence, substituting None for missing values when not all\nsequences have the same length.  If the function is None, return a list of\nthe items of the sequence (or a list of tuples if more than one sequence).", 
    "kind": "native_callable"
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.battle_control.arena_info.vos_collections.ActiveVehiclesItemsCollection — DECLARES_METHOD → gui.battle_control.arena_info.vos_collections.ActiveVehiclesItemsCollection._buildSeq (Runtime class dictionary)
- gui.battle_control.arena_info.vos_collections.ActiveVehiclesItemsCollection — INHERITS → gui.battle_control.arena_info.vos_collections.VehiclesItemsCollection (Runtime class __bases__)
- gui.battle_control.arena_info.vos_collections.AliveItemsCollection — DECLARES_METHOD → gui.battle_control.arena_info.vos_collections.AliveItemsCollection._buildSeq (Runtime class dictionary)
- gui.battle_control.arena_info.vos_collections.AliveItemsCollection — INHERITS → gui.battle_control.arena_info.vos_collections.VehiclesItemsCollection (Runtime class __bases__)
- gui.battle_control.arena_info.vos_collections.AllyItemsCollection — DECLARES_METHOD → gui.battle_control.arena_info.vos_collections.AllyItemsCollection._buildSeq (Runtime class dictionary)
- gui.battle_control.arena_info.vos_collections.AllyItemsCollection — INHERITS → gui.battle_control.arena_info.vos_collections.VehiclesItemsCollection (Runtime class __bases__)
- gui.battle_control.arena_info.vos_collections.EPIC_BATTLE_KEYS — DECLARES_METHOD → gui.battle_control.arena_info.vos_collections.EPIC_BATTLE_KEYS.getKeys (Runtime class dictionary)
- gui.battle_control.arena_info.vos_collections.EPIC_BATTLE_KEYS — DECLARES_METHOD → gui.battle_control.arena_info.vos_collections.EPIC_BATTLE_KEYS.getSortingKeys (Runtime class dictionary)
- gui.battle_control.arena_info.vos_collections.EPIC_BATTLE_KEYS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.vos_collections.EPIC_RANDOM_KEYS — DECLARES_METHOD → gui.battle_control.arena_info.vos_collections.EPIC_RANDOM_KEYS.getKeys (Runtime class dictionary)
- gui.battle_control.arena_info.vos_collections.EPIC_RANDOM_KEYS — DECLARES_METHOD → gui.battle_control.arena_info.vos_collections.EPIC_RANDOM_KEYS.getSortingKeys (Runtime class dictionary)
- gui.battle_control.arena_info.vos_collections.EPIC_RANDOM_KEYS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.vos_collections.EnemyItemsCollection — DECLARES_METHOD → gui.battle_control.arena_info.vos_collections.EnemyItemsCollection._buildSeq (Runtime class dictionary)
- gui.battle_control.arena_info.vos_collections.EnemyItemsCollection — INHERITS → gui.battle_control.arena_info.vos_collections.VehiclesItemsCollection (Runtime class __bases__)
- gui.battle_control.arena_info.vos_collections.EpicRankSortKey — DECLARES_METHOD → gui.battle_control.arena_info.vos_collections.EpicRankSortKey._cmp (Runtime class dictionary)
- gui.battle_control.arena_info.vos_collections.EpicRankSortKey — INHERITS → gui.battle_control.arena_info.vos_collections.VehicleInfoSortKey (Runtime class __bases__)
- gui.battle_control.arena_info.vos_collections.FragCorrelationSortKey — DECLARES_METHOD → gui.battle_control.arena_info.vos_collections.FragCorrelationSortKey._cmp (Runtime class dictionary)
- gui.battle_control.arena_info.vos_collections.FragCorrelationSortKey — INHERITS → gui.battle_control.arena_info.vos_collections.VehicleInfoSortKey (Runtime class __bases__)
- gui.battle_control.arena_info.vos_collections.RankSortKey — DECLARES_METHOD → gui.battle_control.arena_info.vos_collections.RankSortKey._cmp (Runtime class dictionary)
- gui.battle_control.arena_info.vos_collections.RankSortKey — INHERITS → gui.battle_control.arena_info.vos_collections.VehicleInfoSortKey (Runtime class __bases__)
- gui.battle_control.arena_info.vos_collections.RankedVehicleInfoSortKey — DECLARES_METHOD → gui.battle_control.arena_info.vos_collections.RankedVehicleInfoSortKey._cmp (Runtime class dictionary)
- gui.battle_control.arena_info.vos_collections.RankedVehicleInfoSortKey — INHERITS → gui.battle_control.arena_info.vos_collections.VehicleInfoSortKey (Runtime class __bases__)
- gui.battle_control.arena_info.vos_collections.RespawnSortKey — DECLARES_METHOD → gui.battle_control.arena_info.vos_collections.RespawnSortKey._cmp (Runtime class dictionary)
- gui.battle_control.arena_info.vos_collections.RespawnSortKey — INHERITS → gui.battle_control.arena_info.vos_collections.VehicleInfoSortKey (Runtime class __bases__)
- gui.battle_control.arena_info.vos_collections.SortKey — DECLARES_METHOD → gui.battle_control.arena_info.vos_collections.SortKey._cmp (Runtime class dictionary)
- gui.battle_control.arena_info.vos_collections.SortKey — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.vos_collections.SpawnGroupVehicleInfoSortKey — DECLARES_METHOD → gui.battle_control.arena_info.vos_collections.SpawnGroupVehicleInfoSortKey._cmp (Runtime class dictionary)
- gui.battle_control.arena_info.vos_collections.SpawnGroupVehicleInfoSortKey — INHERITS → gui.battle_control.arena_info.vos_collections.VehicleInfoSortKey (Runtime class __bases__)
- gui.battle_control.arena_info.vos_collections.SquadmanSpawnGroupVehicleInfoSortKey — DECLARES_METHOD → gui.battle_control.arena_info.vos_collections.SquadmanSpawnGroupVehicleInfoSortKey._cmp (Runtime class dictionary)
- gui.battle_control.arena_info.vos_collections.SquadmanSpawnGroupVehicleInfoSortKey — INHERITS → gui.battle_control.arena_info.vos_collections.SpawnGroupVehicleInfoSortKey (Runtime class __bases__)
- gui.battle_control.arena_info.vos_collections.SquadmanVehicleInfoSortKey — DECLARES_METHOD → gui.battle_control.arena_info.vos_collections.SquadmanVehicleInfoSortKey._cmp (Runtime class dictionary)
- gui.battle_control.arena_info.vos_collections.SquadmanVehicleInfoSortKey — INHERITS → gui.battle_control.arena_info.vos_collections.VehicleInfoSortKey (Runtime class __bases__)
- gui.battle_control.arena_info.vos_collections.TeamVehiclesInfoCollection — DECLARES_METHOD → gui.battle_control.arena_info.vos_collections.TeamVehiclesInfoCollection._buildSeq (Runtime class dictionary)
- gui.battle_control.arena_info.vos_collections.TeamVehiclesInfoCollection — INHERITS → gui.battle_control.arena_info.vos_collections._Collection (Runtime class __bases__)
- gui.battle_control.arena_info.vos_collections.VehicleInfoSortKey — DECLARES_METHOD → gui.battle_control.arena_info.vos_collections.VehicleInfoSortKey._cmp (Runtime class dictionary)
- gui.battle_control.arena_info.vos_collections.VehicleInfoSortKey — INHERITS → gui.shared.sort_key.SortKey (Runtime class __bases__)
- gui.battle_control.arena_info.vos_collections.VehiclesInfoCollection — DECLARES_METHOD → gui.battle_control.arena_info.vos_collections.VehiclesInfoCollection._buildSeq (Runtime class dictionary)
- gui.battle_control.arena_info.vos_collections.VehiclesInfoCollection — INHERITS → gui.battle_control.arena_info.vos_collections._Collection (Runtime class __bases__)
- gui.battle_control.arena_info.vos_collections.VehiclesItemsCollection — DECLARES_METHOD → gui.battle_control.arena_info.vos_collections.VehiclesItemsCollection._buildSeq (Runtime class dictionary)
- gui.battle_control.arena_info.vos_collections.VehiclesItemsCollection — DECLARES_METHOD → gui.battle_control.arena_info.vos_collections.VehiclesItemsCollection._getID (Runtime class dictionary)
- gui.battle_control.arena_info.vos_collections.VehiclesItemsCollection — INHERITS → gui.battle_control.arena_info.vos_collections._Collection (Runtime class __bases__)
- gui.battle_control.arena_info.vos_collections._Collection — DECLARES_METHOD → gui.battle_control.arena_info.vos_collections._Collection._buildSeq (Runtime class dictionary)
- gui.battle_control.arena_info.vos_collections._Collection — DECLARES_METHOD → gui.battle_control.arena_info.vos_collections._Collection._getID (Runtime class dictionary)
- gui.battle_control.arena_info.vos_collections._Collection — DECLARES_METHOD → gui.battle_control.arena_info.vos_collections._Collection._sortIfNeed (Runtime class dictionary)
- gui.battle_control.arena_info.vos_collections._Collection — DECLARES_METHOD → gui.battle_control.arena_info.vos_collections._Collection.count (Runtime class dictionary)
- gui.battle_control.arena_info.vos_collections._Collection — DECLARES_METHOD → gui.battle_control.arena_info.vos_collections._Collection.ids (Runtime class dictionary)
- gui.battle_control.arena_info.vos_collections._Collection — DECLARES_METHOD → gui.battle_control.arena_info.vos_collections._Collection.iterator (Runtime class dictionary)
- gui.battle_control.arena_info.vos_collections._Collection — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:05:52Z | runtime_introspection | Read-only REPL inventory: 51 symbols and 48 relationships.
