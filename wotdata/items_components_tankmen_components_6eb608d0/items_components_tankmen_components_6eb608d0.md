# items.components.tankmen_components runtime API

- Module: items.components.tankmen_components
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:58:16Z
- Symbols: 66
- Resources: 0

## Runtime symbols

### items.components.tankmen_components

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "GROUP_TAG", 
    "LOG_ERROR", 
    "LoreComponent", 
    "LoreGroupComponent", 
    "NationConfig", 
    "NationGroup", 
    "Rank", 
    "RanksSet", 
    "RoleRanks", 
    "SPECIAL_CREW_TAG", 
    "SPECIAL_VOICE_TAG", 
    "SoftException", 
    "absolute_import", 
    "component_constants", 
    "legacy_stuff", 
    "skills_constants", 
    "typing"
  ]
}

### items.components.tankmen_components.GROUP_TAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "PASSPORT_REPLACEMENT_FORBIDDEN", 
    "RANGE", 
    "RESTRICTIONS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.tankmen_components.LOG_ERROR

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
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### items.components.tankmen_components.LoreComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "NATION_SECTION", 
    "SECTION", 
    "_LoreComponent__DEFAULT", 
    "addDescrForGroup", 
    "addNationDescrForGroup", 
    "descr_by_group", 
    "getLoreDescrForGroup"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.tankmen_components.LoreComponent.addDescrForGroup

- Kind: method
- Signature: (self, group, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.tankmen_components.LoreComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "group", 
      "descr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/tankmen_components.py", 
    "first_line": 805, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.tankmen_components.LoreComponent.addNationDescrForGroup

- Kind: method
- Signature: (self, group, naiton, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.tankmen_components.LoreComponent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "group", 
      "naiton", 
      "descr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/tankmen_components.py", 
    "first_line": 810, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.tankmen_components.LoreComponent.getLoreDescrForGroup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.tankmen_components.LoreComponent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "group", 
      "nation", 
      "isDefault"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "default", 
      "False"
    ], 
    "filename": "scripts/common/items/components/tankmen_components.py", 
    "first_line": 813, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.tankmen_components.LoreGroupComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "DEFAULT", 
    "addDescrForNation", 
    "descr_by_nation", 
    "getDescrForNation"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.tankmen_components.LoreGroupComponent.addDescrForNation

- Kind: method
- Signature: (self, nation, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.tankmen_components.LoreGroupComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "nation", 
      "descr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/tankmen_components.py", 
    "first_line": 784, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.tankmen_components.LoreGroupComponent.getDescrForNation

- Kind: method
- Signature: (self, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.tankmen_components.LoreGroupComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nation"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/tankmen_components.py", 
    "first_line": 789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.tankmen_components.NationConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_NationConfig__firstNames", 
    "_NationConfig__icons", 
    "_NationConfig__lastNames", 
    "_NationConfig__name", 
    "_NationConfig__normalGroups", 
    "_NationConfig__premiumGroups", 
    "_NationConfig__ranks", 
    "_NationConfig__roleRanks", 
    "firstNames", 
    "getExtensionLessIcon", 
    "getFirstName", 
    "getGroups", 
    "getIcon", 
    "getLastName", 
    "getRank", 
    "getRoleRanks", 
    "hasFirstName", 
    "hasIcon", 
    "hasLastName", 
    "icons", 
    "lastNames", 
    "normalGroups", 
    "premiumGroups", 
    "ranks", 
    "roleRanks"
  ], 
  "bases": [
    "items.components.legacy_stuff.NoLegacyStuff"
  ]
}

### items.components.tankmen_components.NationConfig.firstNames

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.tankmen_components.NationConfig"
}

### items.components.tankmen_components.NationConfig.getExtensionLessIcon

- Kind: method
- Signature: (self, iconID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.tankmen_components.NationConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "iconID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/tankmen_components.py", 
    "first_line": 757, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.tankmen_components.NationConfig.getFirstName

- Kind: method
- Signature: (self, nameID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.tankmen_components.NationConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nameID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/tankmen_components.py", 
    "first_line": 739, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.tankmen_components.NationConfig.getGroups

- Kind: method
- Signature: (self, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.tankmen_components.NationConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isPremium"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/tankmen_components.py", 
    "first_line": 723, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.tankmen_components.NationConfig.getIcon

- Kind: method
- Signature: (self, iconID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.tankmen_components.NationConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "iconID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/tankmen_components.py", 
    "first_line": 751, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.tankmen_components.NationConfig.getLastName

- Kind: method
- Signature: (self, nameID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.tankmen_components.NationConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nameID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/tankmen_components.py", 
    "first_line": 745, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.tankmen_components.NationConfig.getRank

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.tankmen_components.NationConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rankID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/tankmen_components.py", 
    "first_line": 766, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.tankmen_components.NationConfig.getRoleRanks

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.tankmen_components.NationConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/tankmen_components.py", 
    "first_line": 731, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.tankmen_components.NationConfig.hasFirstName

- Kind: method
- Signature: (self, nameID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.tankmen_components.NationConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nameID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/tankmen_components.py", 
    "first_line": 708, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.tankmen_components.NationConfig.hasIcon

- Kind: method
- Signature: (self, iconID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.tankmen_components.NationConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "iconID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/tankmen_components.py", 
    "first_line": 718, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.tankmen_components.NationConfig.hasLastName

- Kind: method
- Signature: (self, nameID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.tankmen_components.NationConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nameID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/tankmen_components.py", 
    "first_line": 713, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.tankmen_components.NationConfig.icons

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.tankmen_components.NationConfig"
}

### items.components.tankmen_components.NationConfig.lastNames

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.tankmen_components.NationConfig"
}

### items.components.tankmen_components.NationConfig.normalGroups

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.tankmen_components.NationConfig"
}

### items.components.tankmen_components.NationConfig.premiumGroups

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.tankmen_components.NationConfig"
}

### items.components.tankmen_components.NationConfig.ranks

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.tankmen_components.NationConfig"
}

### items.components.tankmen_components.NationConfig.roleRanks

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.tankmen_components.NationConfig"
}

### items.components.tankmen_components.NationGroup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_NationGroup__firstNamesIDs", 
    "_NationGroup__groupID", 
    "_NationGroup__iconsIDs", 
    "_NationGroup__isFemales", 
    "_NationGroup__lastNamesIDs", 
    "_NationGroup__name", 
    "_NationGroup__notInShop", 
    "_NationGroup__roles", 
    "_NationGroup__tags", 
    "_NationGroup__weight", 
    "firstNames", 
    "firstNamesList", 
    "groupID", 
    "icons", 
    "iconsList", 
    "isFemales", 
    "isUnique", 
    "lastNames", 
    "lastNamesList", 
    "name", 
    "notInShop", 
    "roles", 
    "rolesList", 
    "tags", 
    "weight"
  ], 
  "bases": [
    "items.components.legacy_stuff.NoLegacyStuff"
  ]
}

### items.components.tankmen_components.NationGroup.firstNames

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.tankmen_components.NationGroup"
}

### items.components.tankmen_components.NationGroup.firstNamesList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.tankmen_components.NationGroup"
}

### items.components.tankmen_components.NationGroup.groupID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.tankmen_components.NationGroup"
}

### items.components.tankmen_components.NationGroup.icons

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.tankmen_components.NationGroup"
}

### items.components.tankmen_components.NationGroup.iconsList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.tankmen_components.NationGroup"
}

### items.components.tankmen_components.NationGroup.isFemales

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.tankmen_components.NationGroup"
}

### items.components.tankmen_components.NationGroup.isUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.tankmen_components.NationGroup"
}

### items.components.tankmen_components.NationGroup.lastNames

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.tankmen_components.NationGroup"
}

### items.components.tankmen_components.NationGroup.lastNamesList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.tankmen_components.NationGroup"
}

### items.components.tankmen_components.NationGroup.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.tankmen_components.NationGroup"
}

### items.components.tankmen_components.NationGroup.notInShop

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.tankmen_components.NationGroup"
}

### items.components.tankmen_components.NationGroup.roles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.tankmen_components.NationGroup"
}

### items.components.tankmen_components.NationGroup.rolesList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.tankmen_components.NationGroup"
}

### items.components.tankmen_components.NationGroup.tags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.tankmen_components.NationGroup"
}

### items.components.tankmen_components.NationGroup.weight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.components.tankmen_components.NationGroup"
}

### items.components.tankmen_components.Rank

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_Rank__i18n", 
    "_Rank__icon", 
    "_Rank__name", 
    "icon", 
    "name", 
    "userString"
  ], 
  "bases": [
    "items.components.legacy_stuff.NoLegacyStuff"
  ]
}

### items.components.tankmen_components.Rank.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.tankmen_components.Rank"
}

### items.components.tankmen_components.Rank.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.tankmen_components.Rank"
}

### items.components.tankmen_components.Rank.userString

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.tankmen_components.Rank"
}

### items.components.tankmen_components.RanksSet

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_RanksSet__rankIDsByNames", 
    "_RanksSet__ranks", 
    "add", 
    "generator", 
    "getIDByName", 
    "getRankByID", 
    "getRankByName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.tankmen_components.RanksSet.add

- Kind: method
- Signature: (self, rank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.tankmen_components.RanksSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rank"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/tankmen_components.py", 
    "first_line": 370, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.tankmen_components.RanksSet.generator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.tankmen_components.RanksSet", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/common/items/components/tankmen_components.py", 
    "first_line": 410, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.tankmen_components.RanksSet.getIDByName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.tankmen_components.RanksSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/tankmen_components.py", 
    "first_line": 399, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.tankmen_components.RanksSet.getRankByID

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.tankmen_components.RanksSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rankID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/tankmen_components.py", 
    "first_line": 378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.tankmen_components.RanksSet.getRankByName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.tankmen_components.RanksSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/tankmen_components.py", 
    "first_line": 389, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.tankmen_components.RoleRanks

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_RoleRanks__ranks", 
    "commander", 
    "driver", 
    "getRankID", 
    "getRanksIDs", 
    "gunner", 
    "loader", 
    "radioman", 
    "setRanksIDs"
  ], 
  "bases": [
    "items.components.legacy_stuff.NoLegacyStuff"
  ]
}

### items.components.tankmen_components.RoleRanks.commander

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.tankmen_components.RoleRanks"
}

### items.components.tankmen_components.RoleRanks.driver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.tankmen_components.RoleRanks"
}

### items.components.tankmen_components.RoleRanks.getRankID

- Kind: method
- Signature: (self, roleName, rankIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.tankmen_components.RoleRanks", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "roleName", 
      "rankIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/tankmen_components.py", 
    "first_line": 475, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.tankmen_components.RoleRanks.getRanksIDs

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.tankmen_components.RoleRanks", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/tankmen_components.py", 
    "first_line": 464, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.tankmen_components.RoleRanks.gunner

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.tankmen_components.RoleRanks"
}

### items.components.tankmen_components.RoleRanks.loader

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.tankmen_components.RoleRanks"
}

### items.components.tankmen_components.RoleRanks.radioman

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.tankmen_components.RoleRanks"
}

### items.components.tankmen_components.RoleRanks.setRanksIDs

- Kind: method
- Signature: (self, roleName, roleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.tankmen_components.RoleRanks", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "roleName", 
      "roleIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/tankmen_components.py", 
    "first_line": 489, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.tankmen_components.SPECIAL_CREW_TAG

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

### items.components.tankmen_components.SPECIAL_VOICE_TAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 73, 
  "attribute_names": [
    "ALICE", 
    "ALL", 
    "BATTLE_OF_BLOGGERS", 
    "BATTLE_OF_BLOGGERS_2021", 
    "BPH_2022", 
    "BP_12_M", 
    "BP_13", 
    "BP_14_M", 
    "BP_15_M", 
    "BP_16_M", 
    "BP_17_DC_M", 
    "BP_18_M", 
    "BP_18_NM", 
    "BP_19_M", 
    "BP_20_M", 
    "BP_21_M", 
    "BP_21_NM", 
    "BP_H2", 
    "BP_H4", 
    "BP_H5", 
    "BP_H6", 
    "BP_H7", 
    "BUFFON", 
    "CELEBRITY_2021", 
    "CELEBRITY_2022", 
    "CELEBRITY_2023", 
    "CELEBRITY_2024", 
    "CELEBRITY_2025", 
    "CELEBRITY_2026", 
    "CELEBRITY_2027", 
    "CTM_24", 
    "CYGAN", 
    "DARJEELING", 
    "DAY_OF_COSMONAUTICS_21", 
    "EDELWEISS", 
    "ERIKA", 
    "ERWIN", 
    "FR_SPARK", 
    "G_I_JOE_2022", 
    "G_I_JOE_TWITCH_2021", 
    "HAND_OF_BLOOD", 
    "HW25_DA_KUN_CN", 
    "HW25_LU_JUN_CN", 
    "HW25_MAILAND", 
    "HW25_MOUZ_AKROBAT", 
    "HW25_PANCHEZHANG_CN", 
    "HW25_QUICKYBABY", 
    "HW25_SKILL4LTU", 
    "HW25_TITI_CN", 
    "JAGER_MAILAND", 
    "JAGER_MOUZAKROBAT", 
    "KEI", 
    "MARTY_VOLE", 
    "MIHO", 
    "MIKA", 
    "MT_LB_1", 
    "MT_LB_4", 
    "NAKAJIMA", 
    "NAMELESS", 
    "OFFSPRING", 
    "QUICKY_BABY", 
    "RACER", 
    "RACER_EN", 
    "SABATON", 
    "SABATON_2021", 
    "SKILL_4_LTU", 
    "TALKTOME_GOOSE", 
    "WHITE_TIGER_EVENT_2021", 
    "WHITE_TIGER_EVENT_2022", 
    "WHITE_TIGER_EVENT_2023", 
    "WHITE_TIGER_EVENT_2024", 
    "WITCHES_CREW", 
    "YHA"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.tankmen_components.SoftException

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- items.components.tankmen_components.GROUP_TAG — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.tankmen_components.LoreComponent — DECLARES_METHOD → items.components.tankmen_components.LoreComponent.addDescrForGroup (Runtime class dictionary)
- items.components.tankmen_components.LoreComponent — DECLARES_METHOD → items.components.tankmen_components.LoreComponent.addNationDescrForGroup (Runtime class dictionary)
- items.components.tankmen_components.LoreComponent — DECLARES_METHOD → items.components.tankmen_components.LoreComponent.getLoreDescrForGroup (Runtime class dictionary)
- items.components.tankmen_components.LoreComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.tankmen_components.LoreGroupComponent — DECLARES_METHOD → items.components.tankmen_components.LoreGroupComponent.addDescrForNation (Runtime class dictionary)
- items.components.tankmen_components.LoreGroupComponent — DECLARES_METHOD → items.components.tankmen_components.LoreGroupComponent.getDescrForNation (Runtime class dictionary)
- items.components.tankmen_components.LoreGroupComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.tankmen_components.NationConfig — DECLARES_METHOD → items.components.tankmen_components.NationConfig.getExtensionLessIcon (Runtime class dictionary)
- items.components.tankmen_components.NationConfig — DECLARES_METHOD → items.components.tankmen_components.NationConfig.getFirstName (Runtime class dictionary)
- items.components.tankmen_components.NationConfig — DECLARES_METHOD → items.components.tankmen_components.NationConfig.getGroups (Runtime class dictionary)
- items.components.tankmen_components.NationConfig — DECLARES_METHOD → items.components.tankmen_components.NationConfig.getIcon (Runtime class dictionary)
- items.components.tankmen_components.NationConfig — DECLARES_METHOD → items.components.tankmen_components.NationConfig.getLastName (Runtime class dictionary)
- items.components.tankmen_components.NationConfig — DECLARES_METHOD → items.components.tankmen_components.NationConfig.getRank (Runtime class dictionary)
- items.components.tankmen_components.NationConfig — DECLARES_METHOD → items.components.tankmen_components.NationConfig.getRoleRanks (Runtime class dictionary)
- items.components.tankmen_components.NationConfig — DECLARES_METHOD → items.components.tankmen_components.NationConfig.hasFirstName (Runtime class dictionary)
- items.components.tankmen_components.NationConfig — DECLARES_METHOD → items.components.tankmen_components.NationConfig.hasIcon (Runtime class dictionary)
- items.components.tankmen_components.NationConfig — DECLARES_METHOD → items.components.tankmen_components.NationConfig.hasLastName (Runtime class dictionary)
- items.components.tankmen_components.NationConfig — DECLARES_PROPERTY → items.components.tankmen_components.NationConfig.firstNames (Runtime property descriptor)
- items.components.tankmen_components.NationConfig — DECLARES_PROPERTY → items.components.tankmen_components.NationConfig.icons (Runtime property descriptor)
- items.components.tankmen_components.NationConfig — DECLARES_PROPERTY → items.components.tankmen_components.NationConfig.lastNames (Runtime property descriptor)
- items.components.tankmen_components.NationConfig — DECLARES_PROPERTY → items.components.tankmen_components.NationConfig.normalGroups (Runtime property descriptor)
- items.components.tankmen_components.NationConfig — DECLARES_PROPERTY → items.components.tankmen_components.NationConfig.premiumGroups (Runtime property descriptor)
- items.components.tankmen_components.NationConfig — DECLARES_PROPERTY → items.components.tankmen_components.NationConfig.ranks (Runtime property descriptor)
- items.components.tankmen_components.NationConfig — DECLARES_PROPERTY → items.components.tankmen_components.NationConfig.roleRanks (Runtime property descriptor)
- items.components.tankmen_components.NationConfig — INHERITS → items.components.legacy_stuff.NoLegacyStuff (Runtime class __bases__)
- items.components.tankmen_components.NationGroup — DECLARES_PROPERTY → items.components.tankmen_components.NationGroup.firstNames (Runtime property descriptor)
- items.components.tankmen_components.NationGroup — DECLARES_PROPERTY → items.components.tankmen_components.NationGroup.firstNamesList (Runtime property descriptor)
- items.components.tankmen_components.NationGroup — DECLARES_PROPERTY → items.components.tankmen_components.NationGroup.groupID (Runtime property descriptor)
- items.components.tankmen_components.NationGroup — DECLARES_PROPERTY → items.components.tankmen_components.NationGroup.icons (Runtime property descriptor)
- items.components.tankmen_components.NationGroup — DECLARES_PROPERTY → items.components.tankmen_components.NationGroup.iconsList (Runtime property descriptor)
- items.components.tankmen_components.NationGroup — DECLARES_PROPERTY → items.components.tankmen_components.NationGroup.isFemales (Runtime property descriptor)
- items.components.tankmen_components.NationGroup — DECLARES_PROPERTY → items.components.tankmen_components.NationGroup.isUnique (Runtime property descriptor)
- items.components.tankmen_components.NationGroup — DECLARES_PROPERTY → items.components.tankmen_components.NationGroup.lastNames (Runtime property descriptor)
- items.components.tankmen_components.NationGroup — DECLARES_PROPERTY → items.components.tankmen_components.NationGroup.lastNamesList (Runtime property descriptor)
- items.components.tankmen_components.NationGroup — DECLARES_PROPERTY → items.components.tankmen_components.NationGroup.name (Runtime property descriptor)
- items.components.tankmen_components.NationGroup — DECLARES_PROPERTY → items.components.tankmen_components.NationGroup.notInShop (Runtime property descriptor)
- items.components.tankmen_components.NationGroup — DECLARES_PROPERTY → items.components.tankmen_components.NationGroup.roles (Runtime property descriptor)
- items.components.tankmen_components.NationGroup — DECLARES_PROPERTY → items.components.tankmen_components.NationGroup.rolesList (Runtime property descriptor)
- items.components.tankmen_components.NationGroup — DECLARES_PROPERTY → items.components.tankmen_components.NationGroup.tags (Runtime property descriptor)
- items.components.tankmen_components.NationGroup — DECLARES_PROPERTY → items.components.tankmen_components.NationGroup.weight (Runtime property descriptor)
- items.components.tankmen_components.NationGroup — INHERITS → items.components.legacy_stuff.NoLegacyStuff (Runtime class __bases__)
- items.components.tankmen_components.RanksSet — DECLARES_METHOD → items.components.tankmen_components.RanksSet.add (Runtime class dictionary)
- items.components.tankmen_components.RanksSet — DECLARES_METHOD → items.components.tankmen_components.RanksSet.generator (Runtime class dictionary)
- items.components.tankmen_components.RanksSet — DECLARES_METHOD → items.components.tankmen_components.RanksSet.getIDByName (Runtime class dictionary)
- items.components.tankmen_components.RanksSet — DECLARES_METHOD → items.components.tankmen_components.RanksSet.getRankByID (Runtime class dictionary)
- items.components.tankmen_components.RanksSet — DECLARES_METHOD → items.components.tankmen_components.RanksSet.getRankByName (Runtime class dictionary)
- items.components.tankmen_components.RanksSet — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.tankmen_components.Rank — DECLARES_PROPERTY → items.components.tankmen_components.Rank.icon (Runtime property descriptor)
- items.components.tankmen_components.Rank — DECLARES_PROPERTY → items.components.tankmen_components.Rank.name (Runtime property descriptor)
- items.components.tankmen_components.Rank — DECLARES_PROPERTY → items.components.tankmen_components.Rank.userString (Runtime property descriptor)
- items.components.tankmen_components.Rank — INHERITS → items.components.legacy_stuff.NoLegacyStuff (Runtime class __bases__)
- items.components.tankmen_components.RoleRanks — DECLARES_METHOD → items.components.tankmen_components.RoleRanks.getRankID (Runtime class dictionary)
- items.components.tankmen_components.RoleRanks — DECLARES_METHOD → items.components.tankmen_components.RoleRanks.getRanksIDs (Runtime class dictionary)
- items.components.tankmen_components.RoleRanks — DECLARES_METHOD → items.components.tankmen_components.RoleRanks.setRanksIDs (Runtime class dictionary)
- items.components.tankmen_components.RoleRanks — DECLARES_PROPERTY → items.components.tankmen_components.RoleRanks.commander (Runtime property descriptor)
- items.components.tankmen_components.RoleRanks — DECLARES_PROPERTY → items.components.tankmen_components.RoleRanks.driver (Runtime property descriptor)
- items.components.tankmen_components.RoleRanks — DECLARES_PROPERTY → items.components.tankmen_components.RoleRanks.gunner (Runtime property descriptor)
- items.components.tankmen_components.RoleRanks — DECLARES_PROPERTY → items.components.tankmen_components.RoleRanks.loader (Runtime property descriptor)
- items.components.tankmen_components.RoleRanks — DECLARES_PROPERTY → items.components.tankmen_components.RoleRanks.radioman (Runtime property descriptor)
- items.components.tankmen_components.RoleRanks — INHERITS → items.components.legacy_stuff.NoLegacyStuff (Runtime class __bases__)
- items.components.tankmen_components.SPECIAL_CREW_TAG — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.tankmen_components.SPECIAL_VOICE_TAG — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.tankmen_components.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- items.components.tankmen_components — IMPORTS → items.components.component_constants (Runtime module namespace reference)
- items.components.tankmen_components — IMPORTS → items.components.legacy_stuff (Runtime module namespace reference)
- items.components.tankmen_components — IMPORTS → items.components.skills_constants (Runtime module namespace reference)
- items.components.tankmen_components — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:58:16Z | runtime_introspection | Read-only REPL inventory: 66 symbols and 68 relationships.
