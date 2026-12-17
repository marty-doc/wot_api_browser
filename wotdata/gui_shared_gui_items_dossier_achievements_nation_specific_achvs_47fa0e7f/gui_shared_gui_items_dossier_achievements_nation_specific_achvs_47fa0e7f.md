# gui.shared.gui_items.dossier.achievements.nation_specific_achvs runtime API

- Module: gui.shared.gui_items.dossier.achievements.nation_specific_achvs
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:45:18Z
- Symbols: 47
- Resources: 0

## Runtime symbols

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "CollectorVehicleConsts", 
    "HasVehiclesList", 
    "IItemsCache", 
    "MechEngineerAchievement", 
    "NationSpecificAchievement", 
    "TankExpertAchievement", 
    "VehicleCollectorAchievement", 
    "absolute_import", 
    "dependency", 
    "getAllCollectorVehicles", 
    "getMechanicEngineerRequirements", 
    "getTankExpertRequirements", 
    "getVehicleCollectorRequirements"
  ]
}

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.CollectorVehicleConsts

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "COLLECTOR_MEDAL_PREFIX", 
    "COLLECTOR_VEHICLES_TAG", 
    "CONFIG_NAME", 
    "IS_ENABLED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.HasVehiclesList

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "VehicleData", 
    "_LIST_NAME", 
    "_getVehiclesDescrsList", 
    "_sortKey", 
    "getVehiclesData", 
    "getVehiclesListTitle", 
    "hasVehiclesList", 
    "itemsCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.HasVehiclesList._getVehiclesDescrsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.nation_specific_achvs.HasVehiclesList", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/mixins/HasVehicleList.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.HasVehiclesList._sortKey

- Kind: method
- Signature: (cls, v)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.nation_specific_achvs.HasVehiclesList", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "v"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/mixins/HasVehicleList.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.HasVehiclesList.getVehiclesData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.nation_specific_achvs.HasVehiclesList", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/mixins/HasVehicleList.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.HasVehiclesList.getVehiclesListTitle

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.nation_specific_achvs.HasVehiclesList", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/mixins/HasVehicleList.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.HasVehiclesList.hasVehiclesList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.nation_specific_achvs.HasVehiclesList", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/mixins/HasVehicleList.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.achievements.nation_specific_achvs.IItemsCache"
}

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.nation_specific_achvs.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.nation_specific_achvs.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.achievements.nation_specific_achvs.IItemsCache"
}

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.nation_specific_achvs.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.nation_specific_achvs.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.achievements.nation_specific_achvs.IItemsCache"
}

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.MechEngineerAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_LIST_NAME", 
    "_MEDAL_NAME", 
    "_getVehiclesDescrsList", 
    "_parseVehiclesDescrsList", 
    "_readLevelUpValue", 
    "isActive", 
    "itemsCache"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.HasVehiclesList", 
    "gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.MechEngineerAchievement._getVehiclesDescrsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.nation_specific_achvs.MechEngineerAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/nation_specific_achvs.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.MechEngineerAchievement._parseVehiclesDescrsList

- Kind: method
- Signature: (cls, name, nationID, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.nation_specific_achvs.MechEngineerAchievement", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "name", 
      "nationID", 
      "dossier"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/nation_specific_achvs.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.MechEngineerAchievement._readLevelUpValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.nation_specific_achvs.MechEngineerAchievement", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/nation_specific_achvs.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.MechEngineerAchievement.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.nation_specific_achvs.MechEngineerAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/nation_specific_achvs.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.NationSpecificAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_LIST_NAME", 
    "_NATIONAL_VEHICLES", 
    "_compare", 
    "_getAllSuitableVehicles", 
    "_getDoneStatus", 
    "_nationID", 
    "_readLevelUpTotalValue", 
    "_readValue", 
    "getNationID", 
    "getVehiclesListTitle", 
    "makeFullName"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.NationSpecificAchievement._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.nation_specific_achvs.NationSpecificAchievement", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/nation_specific.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.NationSpecificAchievement._getAllSuitableVehicles

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.nation_specific_achvs.NationSpecificAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/nation_specific.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.NationSpecificAchievement._getDoneStatus

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.nation_specific_achvs.NationSpecificAchievement", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/nation_specific.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.NationSpecificAchievement._readLevelUpTotalValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.nation_specific_achvs.NationSpecificAchievement", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/nation_specific.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.NationSpecificAchievement._readValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.nation_specific_achvs.NationSpecificAchievement", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/nation_specific.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.NationSpecificAchievement.getNationID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.nation_specific_achvs.NationSpecificAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/nation_specific.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.NationSpecificAchievement.getVehiclesListTitle

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.nation_specific_achvs.NationSpecificAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/nation_specific.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.NationSpecificAchievement.makeFullName

- Kind: method
- Signature: (cls, name, nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.nation_specific_achvs.NationSpecificAchievement", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "name", 
      "nationID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/nation_specific.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.TankExpertAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_LIST_NAME", 
    "_getVehiclesDescrsList", 
    "_parseVehiclesDescrsList", 
    "_readLevelUpValue", 
    "isActive"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.HasVehiclesList", 
    "gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.TankExpertAchievement._getVehiclesDescrsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.nation_specific_achvs.TankExpertAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/nation_specific_achvs.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.TankExpertAchievement._parseVehiclesDescrsList

- Kind: method
- Signature: (cls, name, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.nation_specific_achvs.TankExpertAchievement", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "name", 
      "dossier"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/nation_specific_achvs.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.TankExpertAchievement._readLevelUpValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.nation_specific_achvs.TankExpertAchievement", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/nation_specific_achvs.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.TankExpertAchievement.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.nation_specific_achvs.TankExpertAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/nation_specific_achvs.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.VehicleCollectorAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_LIST_NAME", 
    "_MEDAL_NAME", 
    "_NATIONAL_VEHICLES", 
    "_VehicleCollectorAchievement__getInventoryCollectibleVehicles", 
    "_VehicleCollectorAchievement__hasCollectibleVehicles", 
    "_VehicleCollectorAchievement__itemsCache", 
    "_getAllSuitableVehicles", 
    "_getVehiclesDescrsList", 
    "_parseVehiclesDescrsList", 
    "_readLevelUpValue", 
    "isActive", 
    "isHidden"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.HasVehiclesList", 
    "gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.VehicleCollectorAchievement._VehicleCollectorAchievement__getInventoryCollectibleVehicles

- Kind: method
- Signature: (cls, nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.nation_specific_achvs.VehicleCollectorAchievement", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nationID"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/nation_specific_achvs.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.VehicleCollectorAchievement._getAllSuitableVehicles

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.nation_specific_achvs.VehicleCollectorAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/nation_specific_achvs.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.VehicleCollectorAchievement._getVehiclesDescrsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.nation_specific_achvs.VehicleCollectorAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/nation_specific_achvs.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.VehicleCollectorAchievement._parseVehiclesDescrsList

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.nation_specific_achvs.VehicleCollectorAchievement", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "name", 
      "nationID", 
      "dossier", 
      "inventoryVehicles"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/nation_specific_achvs.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.VehicleCollectorAchievement._readLevelUpValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.nation_specific_achvs.VehicleCollectorAchievement", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/nation_specific_achvs.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.VehicleCollectorAchievement.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.nation_specific_achvs.VehicleCollectorAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/nation_specific_achvs.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.VehicleCollectorAchievement.isHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.nation_specific_achvs.VehicleCollectorAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/nation_specific_achvs.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.getAllCollectorVehicles

- Kind: function
- Signature: (nationID=-1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "nationID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "-1"
    ], 
    "filename": "scripts/common/dossiers2/custom/helpers.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.getMechanicEngineerRequirements

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "defaultUnlocks", 
      "unlocks", 
      "nationID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "-1"
    ], 
    "filename": "scripts/common/dossiers2/custom/helpers.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.getTankExpertRequirements

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehTypeFrags", 
      "nationID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "-1"
    ], 
    "filename": "scripts/common/dossiers2/custom/helpers.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.getVehicleCollectorRequirements

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "inventoryVehicles", 
      "nationID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "-1"
    ], 
    "filename": "scripts/common/dossiers2/custom/helpers.py", 
    "first_line": 74, 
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

- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.CollectorVehicleConsts — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.HasVehiclesList — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.nation_specific_achvs.HasVehiclesList._getVehiclesDescrsList (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.HasVehiclesList — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.nation_specific_achvs.HasVehiclesList._sortKey (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.HasVehiclesList — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.nation_specific_achvs.HasVehiclesList.getVehiclesData (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.HasVehiclesList — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.nation_specific_achvs.HasVehiclesList.getVehiclesListTitle (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.HasVehiclesList — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.nation_specific_achvs.HasVehiclesList.hasVehiclesList (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.HasVehiclesList — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.IItemsCache — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.nation_specific_achvs.IItemsCache.fini (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.IItemsCache — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.nation_specific_achvs.IItemsCache.init (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.IItemsCache — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.nation_specific_achvs.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.IItemsCache — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.nation_specific_achvs.IItemsCache.update (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.IItemsCache — DECLARES_PROPERTY → gui.shared.gui_items.dossier.achievements.nation_specific_achvs.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.IItemsCache — DECLARES_PROPERTY → gui.shared.gui_items.dossier.achievements.nation_specific_achvs.IItemsCache.items (Runtime property descriptor)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.IItemsCache — DECLARES_PROPERTY → gui.shared.gui_items.dossier.achievements.nation_specific_achvs.IItemsCache.waitForSync (Runtime property descriptor)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.MechEngineerAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.nation_specific_achvs.MechEngineerAchievement._getVehiclesDescrsList (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.MechEngineerAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.nation_specific_achvs.MechEngineerAchievement._parseVehiclesDescrsList (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.MechEngineerAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.nation_specific_achvs.MechEngineerAchievement._readLevelUpValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.MechEngineerAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.nation_specific_achvs.MechEngineerAchievement.isActive (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.MechEngineerAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.HasVehiclesList (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.MechEngineerAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.NationSpecificAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.nation_specific_achvs.NationSpecificAchievement._compare (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.NationSpecificAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.nation_specific_achvs.NationSpecificAchievement._getAllSuitableVehicles (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.NationSpecificAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.nation_specific_achvs.NationSpecificAchievement._getDoneStatus (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.NationSpecificAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.nation_specific_achvs.NationSpecificAchievement._readLevelUpTotalValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.NationSpecificAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.nation_specific_achvs.NationSpecificAchievement._readValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.NationSpecificAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.nation_specific_achvs.NationSpecificAchievement.getNationID (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.NationSpecificAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.nation_specific_achvs.NationSpecificAchievement.getVehiclesListTitle (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.NationSpecificAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.nation_specific_achvs.NationSpecificAchievement.makeFullName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.NationSpecificAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.TankExpertAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.nation_specific_achvs.TankExpertAchievement._getVehiclesDescrsList (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.TankExpertAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.nation_specific_achvs.TankExpertAchievement._parseVehiclesDescrsList (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.TankExpertAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.nation_specific_achvs.TankExpertAchievement._readLevelUpValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.TankExpertAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.nation_specific_achvs.TankExpertAchievement.isActive (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.TankExpertAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.HasVehiclesList (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.TankExpertAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.VehicleCollectorAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.nation_specific_achvs.VehicleCollectorAchievement._VehicleCollectorAchievement__getInventoryCollectibleVehicles (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.VehicleCollectorAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.nation_specific_achvs.VehicleCollectorAchievement._getAllSuitableVehicles (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.VehicleCollectorAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.nation_specific_achvs.VehicleCollectorAchievement._getVehiclesDescrsList (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.VehicleCollectorAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.nation_specific_achvs.VehicleCollectorAchievement._parseVehiclesDescrsList (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.VehicleCollectorAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.nation_specific_achvs.VehicleCollectorAchievement._readLevelUpValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.VehicleCollectorAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.nation_specific_achvs.VehicleCollectorAchievement.isActive (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.VehicleCollectorAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.nation_specific_achvs.VehicleCollectorAchievement.isHidden (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.VehicleCollectorAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.HasVehiclesList (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.VehicleCollectorAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:45:18Z | runtime_introspection | Read-only REPL inventory: 47 symbols and 46 relationships.
