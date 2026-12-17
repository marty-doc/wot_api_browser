# gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade runtime API

- Module: gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:20:25Z
- Symbols: 45
- Resources: 0

## Runtime symbols

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ConfirmedArtefact", 
    "ConfirmedArtefactToUpgrade", 
    "ConfirmedItem", 
    "ConfirmedItemToUpgrade", 
    "ConfirmedOptDevice", 
    "ConfirmedOptDeviceToUpgrade", 
    "GUI_ITEM_TYPE", 
    "ItemHighlightTypes", 
    "REQ_CRITERIA", 
    "getOverlayTypeByItem"
  ]
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedArtefact

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "createFromGUIItem", 
    "getHighlightsType", 
    "getImageSource", 
    "getOverlayType"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem"
  ]
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedArtefact.createFromGUIItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedArtefact", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "item", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/confirmed_item.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedArtefact.getHighlightsType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedArtefact", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/confirmed_item.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedArtefact.getImageSource

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedArtefact", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/confirmed_item.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedArtefact.getOverlayType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedArtefact", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/confirmed_item.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedArtefactToUpgrade

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "createFromGUIItem"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedArtefact"
  ]
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedArtefactToUpgrade.createFromGUIItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedArtefactToUpgrade", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "item", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/confirmed_item_to_upgrade.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_ctx", 
    "_item", 
    "_setWarnings", 
    "_warnings", 
    "canUseDemountKit", 
    "createFromGUIItem", 
    "getCofirmedItemViewModel", 
    "getHighlightsType", 
    "getImageSource", 
    "getLevel", 
    "getName", 
    "getOptItemDescKey", 
    "getOverlayType", 
    "getRemovalPrice", 
    "getTypeID", 
    "getWarnings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedItem._setWarnings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/confirmed_item.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedItem.canUseDemountKit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/confirmed_item.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedItem.createFromGUIItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "item", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/confirmed_item.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedItem.getCofirmedItemViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/confirmed_item.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedItem.getHighlightsType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/confirmed_item.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedItem.getImageSource

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/confirmed_item.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedItem.getLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/confirmed_item.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedItem.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/confirmed_item.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedItem.getOptItemDescKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/confirmed_item.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedItem.getOverlayType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/confirmed_item.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedItem.getRemovalPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/confirmed_item.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedItem.getTypeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/confirmed_item.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedItem.getWarnings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/confirmed_item.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedItemToUpgrade

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "createFromGUIItem"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem"
  ]
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedItemToUpgrade.createFromGUIItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedItemToUpgrade", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "item", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/confirmed_item_to_upgrade.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedOptDevice

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_ConfirmedOptDevice__itemsCache", 
    "_ConfirmedOptDevice__wotPlus", 
    "canUseDemountKit", 
    "createFromGUIItem", 
    "getOptItemDescKey", 
    "getRemovalPrice"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedArtefact"
  ]
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedOptDevice.canUseDemountKit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedOptDevice", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/confirmed_item.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedOptDevice.createFromGUIItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedOptDevice", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "item", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/confirmed_item.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedOptDevice.getOptItemDescKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedOptDevice", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/confirmed_item.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedOptDevice.getRemovalPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedOptDevice", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/confirmed_item.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedOptDeviceToUpgrade

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_ConfirmedOptDeviceToUpgrade__getOptDeviceCriteria", 
    "createFromGUIItem", 
    "getOverlayType"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedOptDevice"
  ]
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedOptDeviceToUpgrade._ConfirmedOptDeviceToUpgrade__getOptDeviceCriteria

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedOptDeviceToUpgrade", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/confirmed_item_to_upgrade.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedOptDeviceToUpgrade.createFromGUIItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedOptDeviceToUpgrade", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "item", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/confirmed_item_to_upgrade.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedOptDeviceToUpgrade.getOverlayType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedOptDeviceToUpgrade", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/confirmed_item_to_upgrade.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.GUI_ITEM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ItemHighlightTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "BATTLE_BOOSTER_REPLACE", 
    "BUILT_IN_EQUIPMENT", 
    "EMPTY", 
    "EQUIPMENT_PLUS", 
    "INCOMPATIBLE_EQUIPMENT", 
    "MODERNIZED", 
    "MODERNIZED1", 
    "MODERNIZED2", 
    "MODERNIZED3", 
    "OPTIONAL_DEVICE", 
    "POST_PROGRESSION_MODIFICATION", 
    "PROGRESSION_STYLE_UPGRADED", 
    "TROPHY", 
    "TROPHY_BASIC", 
    "TROPHY_UPGRADED", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ItemHighlightTypes._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ItemHighlightTypes", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/constants/item_highlight_types.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.REQ_CRITERIA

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

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.REQ_CRITERIA", 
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

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.REQ_CRITERIA", 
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

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.REQ_CRITERIA", 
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

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.REQ_CRITERIA", 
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

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.REQ_CRITERIA", 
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

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.REQ_CRITERIA", 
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

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.REQ_CRITERIA", 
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

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.getOverlayTypeByItem

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "item", 
      "typeToCriteria"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/confirmed_item_helpers.py", 
    "first_line": 80, 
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

- gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedArtefactToUpgrade — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedArtefactToUpgrade.createFromGUIItem (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedArtefactToUpgrade — INHERITS → gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedArtefact (Runtime class __bases__)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedArtefact — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedArtefact.createFromGUIItem (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedArtefact — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedArtefact.getHighlightsType (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedArtefact — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedArtefact.getImageSource (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedArtefact — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedArtefact.getOverlayType (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedArtefact — INHERITS → gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem (Runtime class __bases__)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedItemToUpgrade — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedItemToUpgrade.createFromGUIItem (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedItemToUpgrade — INHERITS → gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem (Runtime class __bases__)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedItem — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedItem._setWarnings (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedItem — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedItem.canUseDemountKit (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedItem — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedItem.createFromGUIItem (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedItem — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedItem.getCofirmedItemViewModel (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedItem — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedItem.getHighlightsType (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedItem — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedItem.getImageSource (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedItem — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedItem.getLevel (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedItem — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedItem.getName (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedItem — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedItem.getOptItemDescKey (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedItem — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedItem.getOverlayType (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedItem — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedItem.getRemovalPrice (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedItem — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedItem.getTypeID (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedItem — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedItem.getWarnings (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedItem — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedOptDeviceToUpgrade — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedOptDeviceToUpgrade._ConfirmedOptDeviceToUpgrade__getOptDeviceCriteria (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedOptDeviceToUpgrade — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedOptDeviceToUpgrade.createFromGUIItem (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedOptDeviceToUpgrade — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedOptDeviceToUpgrade.getOverlayType (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedOptDeviceToUpgrade — INHERITS → gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedOptDevice (Runtime class __bases__)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedOptDevice — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedOptDevice.canUseDemountKit (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedOptDevice — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedOptDevice.createFromGUIItem (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedOptDevice — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedOptDevice.getOptItemDescKey (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedOptDevice — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedOptDevice.getRemovalPrice (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ConfirmedOptDevice — INHERITS → gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedArtefact (Runtime class __bases__)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ItemHighlightTypes — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ItemHighlightTypes._initialize (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.ItemHighlightTypes — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_to_upgrade.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:20:25Z | runtime_introspection | Read-only REPL inventory: 45 symbols and 43 relationships.
