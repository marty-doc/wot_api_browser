# fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component runtime API

- Module: fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:02:51Z
- Symbols: 41
- Resources: 0

## Runtime symbols

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "FUN_RANDOM_CRITERIA", 
    "FunRandomVehiclesFilterComponent", 
    "FunSubModesWatcher", 
    "REQ_CRITERIA", 
    "VehiclesFilterComponent", 
    "absolute_import", 
    "hasDesiredSubMode", 
    "typing"
  ]
}

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FUN_RANDOM_CRITERIA

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_protector", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_conditions", 
      "type": "__builtin__.tuple"
    }
  ], 
  "class": "gui.shared.utils.requesters.ItemsRequester.RequestCriteria"
}

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunRandomVehiclesFilterComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_FunRandomVehiclesFilterComponent__createCriteria", 
    "_FunRandomVehiclesFilterComponent__getSubModeCriteria", 
    "_FunRandomVehiclesFilterComponent__onSubModeChanged", 
    "destroy", 
    "initialize"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.vehicles_filter_component.VehiclesFilterComponent", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunRandomVehiclesFilterComponent._FunRandomVehiclesFilterComponent__createCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunRandomVehiclesFilterComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/hangar/base/fun_vehicles_filter_component.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunRandomVehiclesFilterComponent._FunRandomVehiclesFilterComponent__getSubModeCriteria

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunRandomVehiclesFilterComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "subModesWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunRandomVehiclesFilterComponent._FunRandomVehiclesFilterComponent__onSubModeChanged

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunRandomVehiclesFilterComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/hangar/base/fun_vehicles_filter_component.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunRandomVehiclesFilterComponent.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunRandomVehiclesFilterComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/hangar/base/fun_vehicles_filter_component.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunRandomVehiclesFilterComponent.initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunRandomVehiclesFilterComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/hangar/base/fun_vehicles_filter_component.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_funRandomCtrl", 
    "getBattleSubMode", 
    "getDesiredSubMode", 
    "getSubMode", 
    "getSubModes", 
    "getSubModesStatus", 
    "selectFunRandomBattle", 
    "showCommonInfoPage", 
    "showSubModeInfoPage", 
    "showSubModesInfoPage", 
    "startSubSelectionListening", 
    "startSubSettingsListening", 
    "startSubStatusListening", 
    "stopSubSelectionListening", 
    "stopSubSettingsListening", 
    "stopSubStatusListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher.getBattleSubMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "arenaVisitor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher.getDesiredSubMode

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher.getSubMode

- Kind: method
- Signature: (cls, subModeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "subModeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher.getSubModes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "subModesIDs", 
      "isOrdered"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher.getSubModesStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "subModesIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher.selectFunRandomBattle

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher.showCommonInfoPage

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "subModesWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher.showSubModeInfoPage

- Kind: method
- Signature: (subModesWatcher, subModeID, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "subModesWatcher", 
      "subModeID"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher.showSubModesInfoPage

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "subModesWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher.startSubSelectionListening

- Kind: method
- Signature: (self, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "method"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher.startSubSettingsListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "method", 
      "desiredOnly"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher.startSubStatusListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "updateMethod", 
      "desiredOnly", 
      "tickMethod"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher.stopSubSelectionListening

- Kind: method
- Signature: (self, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "method"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher.stopSubSettingsListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "method", 
      "desiredOnly"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher.stopSubStatusListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "updateMethod", 
      "desiredOnly", 
      "tickMethod"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "False"
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "predicate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "innationIDs"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "itemsList"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "nationIDs"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.list>"
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "itemsTypeID", 
      "condition"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.VehiclesFilterComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_VehiclesFilterComponent__createVehiclesDict", 
    "_VehiclesFilterComponent__onCacheResync", 
    "_itemsCache", 
    "_setCriteria", 
    "criteria", 
    "destroy", 
    "initialize", 
    "vehicles"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.hangar_interfaces.IVehicleFilter"
  ]
}

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.VehiclesFilterComponent._VehiclesFilterComponent__createVehiclesDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.VehiclesFilterComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/vehicles_filter_component.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.VehiclesFilterComponent._VehiclesFilterComponent__onCacheResync

- Kind: method
- Signature: (self, reason, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.VehiclesFilterComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "reason", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/vehicles_filter_component.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.VehiclesFilterComponent._setCriteria

- Kind: method
- Signature: (self, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.VehiclesFilterComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/vehicles_filter_component.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.VehiclesFilterComponent.criteria

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.VehiclesFilterComponent"
}

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.VehiclesFilterComponent.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.VehiclesFilterComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/vehicles_filter_component.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.VehiclesFilterComponent.initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.VehiclesFilterComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/vehicles_filter_component.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.VehiclesFilterComponent.vehicles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.VehiclesFilterComponent"
}

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.hasDesiredSubMode

- Kind: function
- Signature: (defReturn=, abortAction=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "defReturn", 
      "abortAction"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 66, 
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

- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunRandomVehiclesFilterComponent — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunRandomVehiclesFilterComponent._FunRandomVehiclesFilterComponent__createCriteria (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunRandomVehiclesFilterComponent — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunRandomVehiclesFilterComponent._FunRandomVehiclesFilterComponent__getSubModeCriteria (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunRandomVehiclesFilterComponent — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunRandomVehiclesFilterComponent._FunRandomVehiclesFilterComponent__onSubModeChanged (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunRandomVehiclesFilterComponent — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunRandomVehiclesFilterComponent.destroy (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunRandomVehiclesFilterComponent — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunRandomVehiclesFilterComponent.initialize (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunRandomVehiclesFilterComponent — INHERITS → fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunRandomVehiclesFilterComponent — INHERITS → gui.impl.lobby.hangar.base.vehicles_filter_component.VehiclesFilterComponent (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher.getBattleSubMode (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher.getDesiredSubMode (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher.getSubMode (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher.getSubModes (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher.getSubModesStatus (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher.selectFunRandomBattle (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher.showCommonInfoPage (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher.showSubModeInfoPage (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher.showSubModesInfoPage (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher.startSubSelectionListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher.startSubSettingsListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher.startSubStatusListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher.stopSubSelectionListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher.stopSubSettingsListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher.stopSubStatusListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.VehiclesFilterComponent — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.VehiclesFilterComponent._VehiclesFilterComponent__createVehiclesDict (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.VehiclesFilterComponent — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.VehiclesFilterComponent._VehiclesFilterComponent__onCacheResync (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.VehiclesFilterComponent — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.VehiclesFilterComponent._setCriteria (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.VehiclesFilterComponent — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.VehiclesFilterComponent.destroy (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.VehiclesFilterComponent — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.VehiclesFilterComponent.initialize (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.VehiclesFilterComponent — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.VehiclesFilterComponent.criteria (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.VehiclesFilterComponent — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.VehiclesFilterComponent.vehicles (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.VehiclesFilterComponent — INHERITS → gui.impl.lobby.hangar.base.hangar_interfaces.IVehicleFilter (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component — EXPOSES_RUNTIME_INSTANCE → gui.shared.utils.requesters.ItemsRequester.RequestCriteria (Instance found in module global namespace)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:02:51Z | runtime_introspection | Read-only REPL inventory: 41 symbols and 41 relationships.
