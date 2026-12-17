# gui.battle_control.arena_info.squad_finder runtime API

- Module: gui.battle_control.arena_info.squad_finder
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:05:52Z
- Symbols: 54
- Resources: 0

## Runtime symbols

### gui.battle_control.arena_info.squad_finder

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "ARENA_GUI_TYPE", 
    "BattleRoyaleRoster", 
    "ContinuousNumberingFinder", 
    "EmptySquadFinder", 
    "EpicRoster", 
    "EventRoster", 
    "ISquadFinder", 
    "MapBoxRoster", 
    "SoftException", 
    "SquadRoster", 
    "SquadSizeDescription", 
    "TeamScopeNumberingFinder", 
    "_SquadFinder", 
    "absolute_import", 
    "collectSquadFinder", 
    "createSquadFinder", 
    "defaultdict", 
    "namedtuple", 
    "registerSquadFinder", 
    "settings", 
    "viewitems", 
    "viewvalues"
  ]
}

### gui.battle_control.arena_info.squad_finder.ARENA_GUI_TYPE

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

### gui.battle_control.arena_info.squad_finder.BattleRoyaleRoster

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "DEFAULT_SLOT_PACK", 
    "LIMITS_TYPE", 
    "MAX_EMPTY_SLOTS", 
    "MAX_SLOTS", 
    "SLOT_TYPE"
  ], 
  "bases": [
    "UnitRoster.BaseUnitRoster"
  ]
}

### gui.battle_control.arena_info.squad_finder.ContinuousNumberingFinder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_squadIndices", 
    "clear", 
    "findSquadSizes", 
    "findSquads", 
    "getNumberOfSquads"
  ], 
  "bases": [
    "gui.battle_control.arena_info.squad_finder._SquadFinder"
  ]
}

### gui.battle_control.arena_info.squad_finder.ContinuousNumberingFinder.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.squad_finder.ContinuousNumberingFinder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/squad_finder.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.squad_finder.ContinuousNumberingFinder.findSquadSizes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.squad_finder.ContinuousNumberingFinder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/squad_finder.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.squad_finder.ContinuousNumberingFinder.findSquads

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.squad_finder.ContinuousNumberingFinder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/squad_finder.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.squad_finder.ContinuousNumberingFinder.getNumberOfSquads

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.squad_finder.ContinuousNumberingFinder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/squad_finder.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.squad_finder.EmptySquadFinder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "addVehicleInfo", 
    "clear", 
    "findSquadSizes", 
    "findSquads", 
    "getNumberOfSquadmen", 
    "getNumberOfSquads"
  ], 
  "bases": [
    "gui.battle_control.arena_info.squad_finder.ISquadFinder"
  ]
}

### gui.battle_control.arena_info.squad_finder.EmptySquadFinder.addVehicleInfo

- Kind: method
- Signature: (self, team, prebattleID, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.squad_finder.EmptySquadFinder", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "team", 
      "prebattleID", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/squad_finder.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.squad_finder.EmptySquadFinder.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.squad_finder.EmptySquadFinder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/squad_finder.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.squad_finder.EmptySquadFinder.findSquadSizes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.squad_finder.EmptySquadFinder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/squad_finder.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.squad_finder.EmptySquadFinder.findSquads

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.squad_finder.EmptySquadFinder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/squad_finder.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.squad_finder.EmptySquadFinder.getNumberOfSquadmen

- Kind: method
- Signature: (self, team, prebattleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.squad_finder.EmptySquadFinder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "team", 
      "prebattleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/squad_finder.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.squad_finder.EmptySquadFinder.getNumberOfSquads

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.squad_finder.EmptySquadFinder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/squad_finder.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.squad_finder.EpicRoster

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "DEFAULT_SLOT_PACK", 
    "LIMITS_TYPE", 
    "MAX_EMPTY_SLOTS", 
    "MAX_SLOTS", 
    "MAX_VEHICLES", 
    "MIN_VEHICLES", 
    "SLOT_TYPE"
  ], 
  "bases": [
    "UnitRoster.BaseUnitRoster"
  ]
}

### gui.battle_control.arena_info.squad_finder.EventRoster

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "DEFAULT_SLOT_PACK", 
    "LIMITS_TYPE", 
    "MAX_EMPTY_SLOTS", 
    "MAX_SLOTS", 
    "SLOT_TYPE"
  ], 
  "bases": [
    "UnitRoster.BaseUnitRoster"
  ]
}

### gui.battle_control.arena_info.squad_finder.ISquadFinder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "addVehicleInfo", 
    "clear", 
    "findSquadSizes", 
    "findSquads", 
    "getNumberOfSquadmen", 
    "getNumberOfSquads"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.arena_info.squad_finder.ISquadFinder.addVehicleInfo

- Kind: method
- Signature: (self, team, prebattleID, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.squad_finder.ISquadFinder", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "team", 
      "prebattleID", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/squad_finder.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.squad_finder.ISquadFinder.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.squad_finder.ISquadFinder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/squad_finder.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.squad_finder.ISquadFinder.findSquadSizes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.squad_finder.ISquadFinder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/squad_finder.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.squad_finder.ISquadFinder.findSquads

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.squad_finder.ISquadFinder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/squad_finder.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.squad_finder.ISquadFinder.getNumberOfSquadmen

- Kind: method
- Signature: (self, team, prebattleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.squad_finder.ISquadFinder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "team", 
      "prebattleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/squad_finder.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.squad_finder.ISquadFinder.getNumberOfSquads

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.squad_finder.ISquadFinder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/squad_finder.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.squad_finder.MapBoxRoster

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "DEFAULT_SLOT_PACK", 
    "LIMITS_TYPE", 
    "MAX_EMPTY_SLOTS", 
    "MAX_SLOTS", 
    "SLOT_TYPE"
  ], 
  "bases": [
    "UnitRoster.BaseUnitRoster"
  ]
}

### gui.battle_control.arena_info.squad_finder.SoftException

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

### gui.battle_control.arena_info.squad_finder.SquadRoster

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "DEFAULT_SLOT_PACK", 
    "LIMITS_TYPE", 
    "MAX_EMPTY_SLOTS", 
    "MAX_SLOTS", 
    "SLOT_TYPE"
  ], 
  "bases": [
    "UnitRoster.BaseUnitRoster"
  ]
}

### gui.battle_control.arena_info.squad_finder.SquadSizeDescription

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

SquadSizeDescription(teamID, squadID, squadSize)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "squadID", 
    "squadSize", 
    "teamID"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.battle_control.arena_info.squad_finder.SquadSizeDescription._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.squad_finder.SquadSizeDescription", 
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

### gui.battle_control.arena_info.squad_finder.SquadSizeDescription._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new SquadSizeDescription object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.squad_finder.SquadSizeDescription", 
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

### gui.battle_control.arena_info.squad_finder.SquadSizeDescription._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new SquadSizeDescription object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.squad_finder.SquadSizeDescription", 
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

### gui.battle_control.arena_info.squad_finder.SquadSizeDescription.squadID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.squad_finder.SquadSizeDescription"
}

### gui.battle_control.arena_info.squad_finder.SquadSizeDescription.squadSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.squad_finder.SquadSizeDescription"
}

### gui.battle_control.arena_info.squad_finder.SquadSizeDescription.teamID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.squad_finder.SquadSizeDescription"
}

### gui.battle_control.arena_info.squad_finder.TeamScopeNumberingFinder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_teamsSquadIndices", 
    "clear", 
    "findSquadSizes", 
    "findSquads", 
    "getNumberOfSquads"
  ], 
  "bases": [
    "gui.battle_control.arena_info.squad_finder._SquadFinder"
  ]
}

### gui.battle_control.arena_info.squad_finder.TeamScopeNumberingFinder.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.squad_finder.TeamScopeNumberingFinder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/squad_finder.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.squad_finder.TeamScopeNumberingFinder.findSquadSizes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.squad_finder.TeamScopeNumberingFinder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/squad_finder.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.squad_finder.TeamScopeNumberingFinder.findSquads

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.squad_finder.TeamScopeNumberingFinder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/squad_finder.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.squad_finder.TeamScopeNumberingFinder.getNumberOfSquads

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.squad_finder.TeamScopeNumberingFinder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/squad_finder.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.squad_finder._SquadFinder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_getSquadRange", 
    "_prbStats", 
    "addVehicleInfo", 
    "clear", 
    "findSquadSizes", 
    "findSquads", 
    "getNumberOfSquadmen", 
    "getNumberOfSquads"
  ], 
  "bases": [
    "gui.battle_control.arena_info.squad_finder.ISquadFinder"
  ]
}

### gui.battle_control.arena_info.squad_finder._SquadFinder._getSquadRange

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.squad_finder._SquadFinder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/squad_finder.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.squad_finder._SquadFinder.addVehicleInfo

- Kind: method
- Signature: (self, team, prebattleID, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.squad_finder._SquadFinder", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "team", 
      "prebattleID", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/squad_finder.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.squad_finder._SquadFinder.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.squad_finder._SquadFinder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/squad_finder.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.squad_finder._SquadFinder.findSquadSizes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.squad_finder._SquadFinder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/squad_finder.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.squad_finder._SquadFinder.findSquads

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.squad_finder._SquadFinder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/squad_finder.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.squad_finder._SquadFinder.getNumberOfSquadmen

- Kind: method
- Signature: (self, team, prebattleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.squad_finder._SquadFinder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "team", 
      "prebattleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/squad_finder.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.squad_finder._SquadFinder.getNumberOfSquads

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.squad_finder._SquadFinder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/squad_finder.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.squad_finder.collectSquadFinder

- Kind: function
- Signature: (guiType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "guiType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 407, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.squad_finder.createSquadFinder

- Kind: function
- Signature: (arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "arenaVisitor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/squad_finder.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.squad_finder.defaultdict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.


Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### gui.battle_control.arena_info.squad_finder.namedtuple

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

### gui.battle_control.arena_info.squad_finder.registerSquadFinder

- Kind: function
- Signature: (guiType, squadFinderClass, rosterClass)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "guiType", 
      "squadFinderClass", 
      "rosterClass"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 399, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.squad_finder.viewitems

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

### gui.battle_control.arena_info.squad_finder.viewvalues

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

- gui.battle_control.arena_info.squad_finder.BattleRoyaleRoster — INHERITS → UnitRoster.BaseUnitRoster (Runtime class __bases__)
- gui.battle_control.arena_info.squad_finder.ContinuousNumberingFinder — DECLARES_METHOD → gui.battle_control.arena_info.squad_finder.ContinuousNumberingFinder.clear (Runtime class dictionary)
- gui.battle_control.arena_info.squad_finder.ContinuousNumberingFinder — DECLARES_METHOD → gui.battle_control.arena_info.squad_finder.ContinuousNumberingFinder.findSquadSizes (Runtime class dictionary)
- gui.battle_control.arena_info.squad_finder.ContinuousNumberingFinder — DECLARES_METHOD → gui.battle_control.arena_info.squad_finder.ContinuousNumberingFinder.findSquads (Runtime class dictionary)
- gui.battle_control.arena_info.squad_finder.ContinuousNumberingFinder — DECLARES_METHOD → gui.battle_control.arena_info.squad_finder.ContinuousNumberingFinder.getNumberOfSquads (Runtime class dictionary)
- gui.battle_control.arena_info.squad_finder.ContinuousNumberingFinder — INHERITS → gui.battle_control.arena_info.squad_finder._SquadFinder (Runtime class __bases__)
- gui.battle_control.arena_info.squad_finder.EmptySquadFinder — DECLARES_METHOD → gui.battle_control.arena_info.squad_finder.EmptySquadFinder.addVehicleInfo (Runtime class dictionary)
- gui.battle_control.arena_info.squad_finder.EmptySquadFinder — DECLARES_METHOD → gui.battle_control.arena_info.squad_finder.EmptySquadFinder.clear (Runtime class dictionary)
- gui.battle_control.arena_info.squad_finder.EmptySquadFinder — DECLARES_METHOD → gui.battle_control.arena_info.squad_finder.EmptySquadFinder.findSquadSizes (Runtime class dictionary)
- gui.battle_control.arena_info.squad_finder.EmptySquadFinder — DECLARES_METHOD → gui.battle_control.arena_info.squad_finder.EmptySquadFinder.findSquads (Runtime class dictionary)
- gui.battle_control.arena_info.squad_finder.EmptySquadFinder — DECLARES_METHOD → gui.battle_control.arena_info.squad_finder.EmptySquadFinder.getNumberOfSquadmen (Runtime class dictionary)
- gui.battle_control.arena_info.squad_finder.EmptySquadFinder — DECLARES_METHOD → gui.battle_control.arena_info.squad_finder.EmptySquadFinder.getNumberOfSquads (Runtime class dictionary)
- gui.battle_control.arena_info.squad_finder.EmptySquadFinder — INHERITS → gui.battle_control.arena_info.squad_finder.ISquadFinder (Runtime class __bases__)
- gui.battle_control.arena_info.squad_finder.EpicRoster — INHERITS → UnitRoster.BaseUnitRoster (Runtime class __bases__)
- gui.battle_control.arena_info.squad_finder.EventRoster — INHERITS → UnitRoster.BaseUnitRoster (Runtime class __bases__)
- gui.battle_control.arena_info.squad_finder.ISquadFinder — DECLARES_METHOD → gui.battle_control.arena_info.squad_finder.ISquadFinder.addVehicleInfo (Runtime class dictionary)
- gui.battle_control.arena_info.squad_finder.ISquadFinder — DECLARES_METHOD → gui.battle_control.arena_info.squad_finder.ISquadFinder.clear (Runtime class dictionary)
- gui.battle_control.arena_info.squad_finder.ISquadFinder — DECLARES_METHOD → gui.battle_control.arena_info.squad_finder.ISquadFinder.findSquadSizes (Runtime class dictionary)
- gui.battle_control.arena_info.squad_finder.ISquadFinder — DECLARES_METHOD → gui.battle_control.arena_info.squad_finder.ISquadFinder.findSquads (Runtime class dictionary)
- gui.battle_control.arena_info.squad_finder.ISquadFinder — DECLARES_METHOD → gui.battle_control.arena_info.squad_finder.ISquadFinder.getNumberOfSquadmen (Runtime class dictionary)
- gui.battle_control.arena_info.squad_finder.ISquadFinder — DECLARES_METHOD → gui.battle_control.arena_info.squad_finder.ISquadFinder.getNumberOfSquads (Runtime class dictionary)
- gui.battle_control.arena_info.squad_finder.ISquadFinder — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.squad_finder.MapBoxRoster — INHERITS → UnitRoster.BaseUnitRoster (Runtime class __bases__)
- gui.battle_control.arena_info.squad_finder.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.battle_control.arena_info.squad_finder.SquadRoster — INHERITS → UnitRoster.BaseUnitRoster (Runtime class __bases__)
- gui.battle_control.arena_info.squad_finder.SquadSizeDescription — DECLARES_METHOD → gui.battle_control.arena_info.squad_finder.SquadSizeDescription._asdict (Runtime class dictionary)
- gui.battle_control.arena_info.squad_finder.SquadSizeDescription — DECLARES_METHOD → gui.battle_control.arena_info.squad_finder.SquadSizeDescription._make (Runtime class dictionary)
- gui.battle_control.arena_info.squad_finder.SquadSizeDescription — DECLARES_METHOD → gui.battle_control.arena_info.squad_finder.SquadSizeDescription._replace (Runtime class dictionary)
- gui.battle_control.arena_info.squad_finder.SquadSizeDescription — DECLARES_PROPERTY → gui.battle_control.arena_info.squad_finder.SquadSizeDescription.squadID (Runtime property descriptor)
- gui.battle_control.arena_info.squad_finder.SquadSizeDescription — DECLARES_PROPERTY → gui.battle_control.arena_info.squad_finder.SquadSizeDescription.squadSize (Runtime property descriptor)
- gui.battle_control.arena_info.squad_finder.SquadSizeDescription — DECLARES_PROPERTY → gui.battle_control.arena_info.squad_finder.SquadSizeDescription.teamID (Runtime property descriptor)
- gui.battle_control.arena_info.squad_finder.SquadSizeDescription — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.battle_control.arena_info.squad_finder.TeamScopeNumberingFinder — DECLARES_METHOD → gui.battle_control.arena_info.squad_finder.TeamScopeNumberingFinder.clear (Runtime class dictionary)
- gui.battle_control.arena_info.squad_finder.TeamScopeNumberingFinder — DECLARES_METHOD → gui.battle_control.arena_info.squad_finder.TeamScopeNumberingFinder.findSquadSizes (Runtime class dictionary)
- gui.battle_control.arena_info.squad_finder.TeamScopeNumberingFinder — DECLARES_METHOD → gui.battle_control.arena_info.squad_finder.TeamScopeNumberingFinder.findSquads (Runtime class dictionary)
- gui.battle_control.arena_info.squad_finder.TeamScopeNumberingFinder — DECLARES_METHOD → gui.battle_control.arena_info.squad_finder.TeamScopeNumberingFinder.getNumberOfSquads (Runtime class dictionary)
- gui.battle_control.arena_info.squad_finder.TeamScopeNumberingFinder — INHERITS → gui.battle_control.arena_info.squad_finder._SquadFinder (Runtime class __bases__)
- gui.battle_control.arena_info.squad_finder._SquadFinder — DECLARES_METHOD → gui.battle_control.arena_info.squad_finder._SquadFinder._getSquadRange (Runtime class dictionary)
- gui.battle_control.arena_info.squad_finder._SquadFinder — DECLARES_METHOD → gui.battle_control.arena_info.squad_finder._SquadFinder.addVehicleInfo (Runtime class dictionary)
- gui.battle_control.arena_info.squad_finder._SquadFinder — DECLARES_METHOD → gui.battle_control.arena_info.squad_finder._SquadFinder.clear (Runtime class dictionary)
- gui.battle_control.arena_info.squad_finder._SquadFinder — DECLARES_METHOD → gui.battle_control.arena_info.squad_finder._SquadFinder.findSquadSizes (Runtime class dictionary)
- gui.battle_control.arena_info.squad_finder._SquadFinder — DECLARES_METHOD → gui.battle_control.arena_info.squad_finder._SquadFinder.findSquads (Runtime class dictionary)
- gui.battle_control.arena_info.squad_finder._SquadFinder — DECLARES_METHOD → gui.battle_control.arena_info.squad_finder._SquadFinder.getNumberOfSquadmen (Runtime class dictionary)
- gui.battle_control.arena_info.squad_finder._SquadFinder — DECLARES_METHOD → gui.battle_control.arena_info.squad_finder._SquadFinder.getNumberOfSquads (Runtime class dictionary)
- gui.battle_control.arena_info.squad_finder._SquadFinder — INHERITS → gui.battle_control.arena_info.squad_finder.ISquadFinder (Runtime class __bases__)
- gui.battle_control.arena_info.squad_finder.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.battle_control.arena_info.squad_finder — IMPORTS → gui.battle_control.arena_info.settings (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:05:52Z | runtime_introspection | Read-only REPL inventory: 54 symbols and 47 relationships.
