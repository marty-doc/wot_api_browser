# items.special_crew runtime API

- Module: items.special_crew
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:58:35Z
- Symbols: 28
- Resources: 0

## Runtime symbols

### items.special_crew

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "CustomCrew", 
    "CustomSkills", 
    "EMPTY_STRING", 
    "LOG_WARNING", 
    "SPECIAL_CREW_TAG", 
    "_isCrewCompleted", 
    "absolute_import", 
    "getNationGroups", 
    "getTankmenWithTag", 
    "hasTagInTankmenGroup", 
    "isDarjeelingCrewCompleted", 
    "isErwinCrewCompleted", 
    "isHW25Crew", 
    "isHW25CrewCNCompleted", 
    "isHW25CrewCompleted", 
    "isMihoCrewCompleted", 
    "isMikaCrewCompleted", 
    "isNakajimaCrewCompleted", 
    "isWitchesCrew", 
    "isWitchesCrewCompleted", 
    "isYhaCrewCompleted", 
    "typing", 
    "unpackCrewParams", 
    "viewkeys"
  ]
}

### items.special_crew.CustomCrew

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "OFFSPRING", 
    "SABATON", 
    "TAG_MAP", 
    "WITCHES", 
    "YHA", 
    "getCrewName", 
    "getTankmanCrewName", 
    "hasTagInTankmen"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.special_crew.CustomCrew.getCrewName

- Kind: method
- Signature: (nationID, groupID, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.special_crew.CustomCrew", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "nationID", 
      "groupID", 
      "isPremium"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/special_crew.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.special_crew.CustomCrew.getTankmanCrewName

- Kind: method
- Signature: (tankmanDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.special_crew.CustomCrew", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tankmanDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/special_crew.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.special_crew.CustomCrew.hasTagInTankmen

- Kind: method
- Signature: (tankmanDescr, tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.special_crew.CustomCrew", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "tankmanDescr", 
      "tag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/special_crew.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.special_crew.CustomSkills

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CUSTOM_CREW_MAP", 
    "OFFSPRING_BROTHERHOOD", 
    "SABATON_BROTHERHOOD", 
    "WITCHES_BROTHERHOOD", 
    "YHA_BROTHERHOOD", 
    "_getCustomSkill", 
    "getCustomSkill"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.special_crew.CustomSkills._getCustomSkill

- Kind: method
- Signature: (skillName, customCrewName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.special_crew.CustomSkills", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "skillName", 
      "customCrewName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/special_crew.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.special_crew.CustomSkills.getCustomSkill

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.special_crew.CustomSkills", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "skillName", 
      "tankman", 
      "customCrewName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/common/items/special_crew.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.special_crew.EMPTY_STRING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### items.special_crew.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### items.special_crew.SPECIAL_CREW_TAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "ALL", 
    "DARJEELING_CREW", 
    "HIPPO_CREW", 
    "HW25_CREW", 
    "HW25_CREW_CN", 
    "LEOPON_CREW", 
    "MIHO", 
    "MIKA_CREW", 
    "OFFSPRING", 
    "SABATON", 
    "WITCHES_CREW", 
    "YHA"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.special_crew._isCrewCompleted

- Kind: function
- Signature: (vehicleType, tankmenGroups, tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "vehicleType", 
      "tankmenGroups", 
      "tag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/special_crew.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.special_crew.getNationGroups

- Kind: function
- Signature: (nationID, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "nationID", 
      "isPremium"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 2150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.special_crew.getTankmenWithTag

- Kind: function
- Signature: (nationID, isPremium, tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "nationID", 
      "isPremium", 
      "tag"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 2086, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.special_crew.hasTagInTankmenGroup

- Kind: function
- Signature: (nationID, groupID, isPremium, tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "nationID", 
      "groupID", 
      "isPremium", 
      "tag"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1980, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.special_crew.isDarjeelingCrewCompleted

- Kind: function
- Signature: (vehicleType, tankmenGroups)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicleType", 
      "tankmenGroups"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/special_crew.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.special_crew.isErwinCrewCompleted

- Kind: function
- Signature: (vehicleType, tankmenGroups)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicleType", 
      "tankmenGroups"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/special_crew.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.special_crew.isHW25Crew

- Kind: function
- Signature: (vehicleType, tankmenGroups, tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "vehicleType", 
      "tankmenGroups", 
      "tag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/special_crew.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.special_crew.isHW25CrewCNCompleted

- Kind: function
- Signature: (vehicleType, tankmenGroups)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicleType", 
      "tankmenGroups"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/special_crew.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.special_crew.isHW25CrewCompleted

- Kind: function
- Signature: (vehicleType, tankmenGroups)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicleType", 
      "tankmenGroups"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/special_crew.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.special_crew.isMihoCrewCompleted

- Kind: function
- Signature: (vehicleType, tankmenGroups)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicleType", 
      "tankmenGroups"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/special_crew.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.special_crew.isMikaCrewCompleted

- Kind: function
- Signature: (vehicleType, tankmenGroups)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicleType", 
      "tankmenGroups"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/special_crew.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.special_crew.isNakajimaCrewCompleted

- Kind: function
- Signature: (vehicleType, tankmenGroups)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicleType", 
      "tankmenGroups"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/special_crew.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.special_crew.isWitchesCrew

- Kind: function
- Signature: (tankmanDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tankmanDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/special_crew.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.special_crew.isWitchesCrewCompleted

- Kind: function
- Signature: (vehicleType, tankmenGroups)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicleType", 
      "tankmenGroups"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/special_crew.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.special_crew.isYhaCrewCompleted

- Kind: function
- Signature: (vehicleType, tankmenGroups)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicleType", 
      "tankmenGroups"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/special_crew.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.special_crew.unpackCrewParams

- Kind: function
- Signature: (crewGroup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "crewGroup"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 2000, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.special_crew.viewkeys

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
    "first_line": 284, 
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

- items.special_crew.CustomCrew — DECLARES_METHOD → items.special_crew.CustomCrew.getCrewName (Runtime class dictionary)
- items.special_crew.CustomCrew — DECLARES_METHOD → items.special_crew.CustomCrew.getTankmanCrewName (Runtime class dictionary)
- items.special_crew.CustomCrew — DECLARES_METHOD → items.special_crew.CustomCrew.hasTagInTankmen (Runtime class dictionary)
- items.special_crew.CustomCrew — INHERITS → __builtin__.object (Runtime class __bases__)
- items.special_crew.CustomSkills — DECLARES_METHOD → items.special_crew.CustomSkills._getCustomSkill (Runtime class dictionary)
- items.special_crew.CustomSkills — DECLARES_METHOD → items.special_crew.CustomSkills.getCustomSkill (Runtime class dictionary)
- items.special_crew.CustomSkills — INHERITS → __builtin__.object (Runtime class __bases__)
- items.special_crew.SPECIAL_CREW_TAG — INHERITS → __builtin__.object (Runtime class __bases__)
- items.special_crew — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:58:35Z | runtime_introspection | Read-only REPL inventory: 28 symbols and 9 relationships.
