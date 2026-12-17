# gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states runtime API

- Module: gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:30:54Z
- Symbols: 149
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "Anchor", 
    "AnchorState", 
    "Area", 
    "BaseState", 
    "CUSTOMIZATION_ALIASES", 
    "GUI_ITEM_TYPE", 
    "ICustomizationService", 
    "LockedState", 
    "PreviewState", 
    "REGIONS_SLOTS", 
    "RemoveState", 
    "SLOT_ASPECT_RATIO", 
    "SelectedEmptyState", 
    "SelectedFilledState", 
    "StateContext", 
    "UnselectedEmptyState", 
    "UnselectedFilledState", 
    "Vector3", 
    "_ANCHOR_SHIFT", 
    "_REGION_ANCHOR_SHIFT", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "getAnchorShift", 
    "isItemsQuantityLimitReached", 
    "isSlotFilled", 
    "logging"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_Anchor__anchorShift", 
    "_Anchor__ctx", 
    "_Anchor__direction", 
    "_Anchor__position", 
    "_Anchor__service", 
    "_Anchor__slotId", 
    "_Anchor__uid", 
    "changeState", 
    "destroy", 
    "direction", 
    "position", 
    "setShift", 
    "setup", 
    "shift", 
    "slotId", 
    "state", 
    "stateID", 
    "uid", 
    "updateState", 
    "updater"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.StateContext"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor.changeState

- Kind: method
- Signature: (self, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchor_states.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchor_states.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor.direction

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor.position

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor.setShift

- Kind: method
- Signature: (self, shift)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shift"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchor_states.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor.setup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchor_states.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor.shift

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor.slotId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor.stateID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor.uid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor.updateState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchor_states.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor.updater

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_ctx", 
    "_service", 
    "anchor", 
    "onHovered", 
    "onItemInstalled", 
    "onItemRemoved", 
    "onItemSelected", 
    "onItemUnselected", 
    "onLocked", 
    "onSelected", 
    "onUnhovered", 
    "onUnlocked", 
    "onUnselected", 
    "stateID", 
    "updater"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.BaseState"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState.anchor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState.onHovered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchor_states.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState.onItemInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchor_states.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState.onItemRemoved

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchor_states.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState.onItemSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchor_states.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState.onItemUnselected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchor_states.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState.onLocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchor_states.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState.onSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchor_states.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState.onUnhovered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchor_states.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState.onUnlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchor_states.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState.onUnselected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchor_states.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState.updater

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Area

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ALL", 
    "MISC", 
    "TANK_PARTS"
  ], 
  "bases": [
    "vehicle_systems.tankStructure.TankPartIndexes"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.BaseState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_context", 
    "changeState", 
    "onEnterState", 
    "onExitState"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.BaseState.changeState

- Kind: method
- Signature: (self, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.BaseState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchor_states.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.BaseState.onEnterState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.BaseState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchor_states.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.BaseState.onExitState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.BaseState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchor_states.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.CUSTOMIZATION_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 52, 
  "attribute_names": [
    "ANCHOR_STATE_LOCKED", 
    "ANCHOR_STATE_PREVIEW", 
    "ANCHOR_STATE_REMOVED", 
    "ANCHOR_STATE_SELECTED_EMPTY", 
    "ANCHOR_STATE_SELECTED_FILLED", 
    "ANCHOR_STATE_UNSELECTED_EMPTY", 
    "ANCHOR_STATE_UNSELECTED_FILLED", 
    "ANCHOR_TYPE_NORMAL", 
    "ANCHOR_TYPE_REGION", 
    "ANCHOR_TYPE_SPECIFIC", 
    "COLOR_BTNS_GROUP", 
    "CONFIRM_CUSTOMIZATION_ITEM_DIALOG", 
    "CUSTOMIZATION_SEASON", 
    "CUSTOMIZATION_SEASON_", 
    "CUSTOMIZATION_SEASON_SUMMER", 
    "CUSTOMIZATION_SHEET_ACTION_APPLY_TO_ALL_PARTS", 
    "CUSTOMIZATION_SHEET_ACTION_APPLY_TO_ALL_SEASONS", 
    "CUSTOMIZATION_SHEET_ACTION_CLOSE", 
    "CUSTOMIZATION_SHEET_ACTION_COLOR_CHANGE", 
    "CUSTOMIZATION_SHEET_ACTION_EDIT", 
    "CUSTOMIZATION_SHEET_ACTION_EDIT_STYLE", 
    "CUSTOMIZATION_SHEET_ACTION_GET_BACK", 
    "CUSTOMIZATION_SHEET_ACTION_HORIZONZONTAL_MIRROR", 
    "CUSTOMIZATION_SHEET_ACTION_INFO", 
    "CUSTOMIZATION_SHEET_ACTION_MOVE", 
    "CUSTOMIZATION_SHEET_ACTION_REMOVE_FROM_ALL_PARTS", 
    "CUSTOMIZATION_SHEET_ACTION_REMOVE_ONE", 
    "CUSTOMIZATION_SHEET_ACTION_SCALE_CHANGE", 
    "CUSTOMIZATION_SHEET_ACTION_SWITCH_PROGRESSION_LVL", 
    "CUSTOMIZATION_SHEET_ACTION_VERTICAL_MIRROR", 
    "CUSTOMIZATION_SHEET_BTN_RENDERER_UI", 
    "CUSTOMIZATION_SHEET_RENT_CHECKBOX_CHANGE", 
    "CUSTOMIZATION_SHEET_SCALE_COLOR_RENDERER_UI", 
    "CUSTOMIZATION_SHEET_SWITCH_RENDERER_UI", 
    "INNER_ENTRY_POINT", 
    "INNER_ENTRY_POINT_STATS_TRACKER_ANIM", 
    "PROGRESSION_STYLES_STAGE_SWITCHER", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROJECTION_DECAL_FORMFACTOR_ANY", 
    "PROJECTION_DECAL_FORMFACTOR_RECT1X2", 
    "PROJECTION_DECAL_FORMFACTOR_RECT1X3", 
    "PROJECTION_DECAL_FORMFACTOR_RECT1X4", 
    "PROJECTION_DECAL_FORMFACTOR_RECT1X6", 
    "PROJECTION_DECAL_FORMFACTOR_SQUARE", 
    "SCALE_BTNS_GROUP", 
    "SOUND_CUST_CHOICE_NUMBER_DENIED", 
    "SOUND_CUST_HIGHLIGHT", 
    "SOUND_CUST_LOCK", 
    "SOUND_CUST_NEGATIVE", 
    "SOUND_RADIAL_BIG", 
    "SOUND_RADIAL_SMALL", 
    "SOUND_RADIAL_UNLOCK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.GUI_ITEM_TYPE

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

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "buyItems", 
    "changeStyleProgressionLevelPreview", 
    "closeCustomization", 
    "createCtx", 
    "destroyCtx", 
    "fini", 
    "getAnchorParams", 
    "getCamouflages", 
    "getCtx", 
    "getCurrentOutfit", 
    "getCurrentProgressionStyleLevel", 
    "getCurrentStyle", 
    "getCustomOutfit", 
    "getEmptyOutfit", 
    "getEmptyOutfitWithNationalEmblems", 
    "getHightlighter", 
    "getItemByCD", 
    "getItemByID", 
    "getItemCDByQuestID", 
    "getItems", 
    "getPaints", 
    "getPointForRegionLeaderLine", 
    "getQuestsForProgressionItem", 
    "getSelectionMode", 
    "getStyleItemByQuestID", 
    "getStyles", 
    "getTypedItemsByCDs", 
    "highlightRegions", 
    "init", 
    "isOver3dScene", 
    "isProgressionQuests", 
    "isRegionSelected", 
    "isStyleInstalled", 
    "lastAppliedSeason", 
    "onCustomizationHelperRecreated", 
    "onOutfitChanged", 
    "onRegionHighlighted", 
    "onVisibilityChanged", 
    "removeAdditionalProgressionData", 
    "resetHighlighting", 
    "resumeHighlighter", 
    "saveLastWrittenDataFromCtx", 
    "selectRegions", 
    "sellItem", 
    "setDOFenabled", 
    "setDOFparams", 
    "setSelectHighlighting", 
    "setSelectingRegionEnabled", 
    "showCustomization", 
    "startHighlighter", 
    "stopHighlighter", 
    "suspendHighlighter", 
    "tryOnOutfit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.buyItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "count", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.changeStyleProgressionLevelPreview

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.closeCustomization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.createCtx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "season", 
      "modeId", 
      "tabId", 
      "source", 
      "itemCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.destroyCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.getAnchorParams

- Kind: method
- Signature: (self, areaId, slotId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "areaId", 
      "slotId", 
      "regionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.getCamouflages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.getCurrentOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.getCurrentProgressionStyleLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.getCurrentStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.getCustomOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.getEmptyOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.getHightlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.getItemByCD

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.getItemByID

- Kind: method
- Signature: (self, itemTypeID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemTypeID", 
      "itemID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.getItemCDByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.getItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "itemTypeID", 
      "vehicle", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.getPaints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.getPointForRegionLeaderLine

- Kind: method
- Signature: (self, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "areaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.getQuestsForProgressionItem

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.getSelectionMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.getStyleItemByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 360, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.getStyles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.getTypedItemsByCDs

- Kind: method
- Signature: (self, itemTypeID, itemCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemTypeID", 
      "itemCDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.highlightRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "regionsMask"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.isOver3dScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.isProgressionQuests

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.isRegionSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.isStyleInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.lastAppliedSeason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.removeAdditionalProgressionData

- Kind: method
- Signature: (outfit, style, vehCD, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "outfit", 
      "style", 
      "vehCD", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.resetHighlighting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.resumeHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.saveLastWrittenDataFromCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.selectRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "regionsMask"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.sellItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "count", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.setDOFenabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.setDOFparams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.setSelectHighlighting

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.setSelectingRegionEnabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.showCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "vehInvID", 
      "callback", 
      "season", 
      "modeId", 
      "tabId", 
      "itemCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.startHighlighter

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.stopHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.suspendHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.tryOnOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "outfit"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.LockedState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "onUnlocked", 
    "stateID"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.LockedState.onUnlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.LockedState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchor_states.py", 
    "first_line": 319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.PreviewState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "onEnterState", 
    "onExitState", 
    "onItemInstalled", 
    "onItemUnselected", 
    "onUnhovered", 
    "stateID"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.PreviewState.onEnterState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.PreviewState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchor_states.py", 
    "first_line": 304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.PreviewState.onExitState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.PreviewState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchor_states.py", 
    "first_line": 312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.PreviewState.onItemInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.PreviewState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchor_states.py", 
    "first_line": 292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.PreviewState.onItemUnselected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.PreviewState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchor_states.py", 
    "first_line": 300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.PreviewState.onUnhovered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.PreviewState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchor_states.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.RemoveState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "onItemRemoved", 
    "onItemUnselected", 
    "onUnhovered", 
    "stateID"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.RemoveState.onItemRemoved

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.RemoveState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchor_states.py", 
    "first_line": 327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.RemoveState.onItemUnselected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.RemoveState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchor_states.py", 
    "first_line": 335, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.RemoveState.onUnhovered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.RemoveState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchor_states.py", 
    "first_line": 331, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.SelectedEmptyState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "onItemInstalled", 
    "onUnselected", 
    "stateID"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.SelectedEmptyState.onItemInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.SelectedEmptyState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchor_states.py", 
    "first_line": 264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.SelectedEmptyState.onUnselected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.SelectedEmptyState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchor_states.py", 
    "first_line": 268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.SelectedFilledState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "onEnterState", 
    "onExitState", 
    "onUnselected", 
    "stateID"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.SelectedFilledState.onEnterState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.SelectedFilledState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchor_states.py", 
    "first_line": 280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.SelectedFilledState.onExitState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.SelectedFilledState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchor_states.py", 
    "first_line": 284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.SelectedFilledState.onUnselected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.SelectedFilledState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchor_states.py", 
    "first_line": 276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.StateContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_state", 
    "changeState", 
    "destroy"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.StateContext.changeState

- Kind: method
- Signature: (self, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.StateContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchor_states.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.StateContext.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.StateContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchor_states.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.UnselectedEmptyState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "onHovered", 
    "onItemInstalled", 
    "onLocked", 
    "onSelected", 
    "stateID"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.UnselectedEmptyState.onHovered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.UnselectedEmptyState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchor_states.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.UnselectedEmptyState.onItemInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.UnselectedEmptyState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchor_states.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.UnselectedEmptyState.onLocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.UnselectedEmptyState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchor_states.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.UnselectedEmptyState.onSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.UnselectedEmptyState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchor_states.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.UnselectedFilledState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "onEnterState", 
    "onExitState", 
    "onHovered", 
    "onSelected", 
    "stateID"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.UnselectedFilledState.onEnterState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.UnselectedFilledState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchor_states.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.UnselectedFilledState.onExitState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.UnselectedFilledState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchor_states.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.UnselectedFilledState.onHovered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.UnselectedFilledState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchor_states.py", 
    "first_line": 244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.UnselectedFilledState.onSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.UnselectedFilledState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchor_states.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "angle", 
    "cross2D", 
    "distSqrTo", 
    "distTo", 
    "dot", 
    "flatDistSqrTo", 
    "flatDistTo", 
    "getVector", 
    "isFinite", 
    "isReference", 
    "isZero", 
    "length", 
    "lengthSquared", 
    "list", 
    "normalise", 
    "pitch", 
    "scale", 
    "set", 
    "setPitchYaw", 
    "setVector", 
    "signedAngle", 
    "tuple", 
    "x", 
    "y", 
    "yaw", 
    "z"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.angle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

angle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the unsigned angle between this vector and another.


Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "angle(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the unsigned angle between this vector and another.\n", 
    "kind": "native_callable"
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: Math.Vector3, arg0: Vector3) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "cross2D(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.\n", 
    "kind": "native_callable"
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distSqrTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance squared to the input vector.\n", 
    "kind": "native_callable"
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance to the input vector.\n", 
    "kind": "native_callable"
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: Math.Vector3, arg0: Vector3) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "dot(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method performs a dot-product between the Vector and the given vector value.\n", 
    "kind": "native_callable"
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: Math.Vector3) -> Vector3


Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getVector(self: Math.Vector3) -> Vector3\n", 
    "kind": "native_callable"
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.isFinite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isFinite(self: Math.Vector3) -> bool

This method returns False if any part of the Vector is NaN or +-inf.


Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isFinite(self: Math.Vector3) -> bool\n\nThis method returns False if any part of the Vector is NaN or +-inf.\n", 
    "kind": "native_callable"
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.isReference

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.isZero

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isZero(self: Math.Vector3) -> bool


Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isZero(self: Math.Vector3) -> bool\n", 
    "kind": "native_callable"
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.length

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.lengthSquared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.list

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

list(self: Math.Vector3) -> BW::ScriptList

This method returns a list representation of the vector.


Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "list(self: Math.Vector3) -> BW::ScriptList\n\nThis method returns a list representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: Math.Vector3) -> None


Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "normalise(self: Math.Vector3) -> None\n", 
    "kind": "native_callable"
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.pitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: Math.Vector3, arg0: float) -> Vector3

This method scales the Vector by the given scalar.


Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "scale(self: Math.Vector3, arg0: float) -> Vector3\n\nThis method scales the Vector by the given scalar.\n", 
    "kind": "native_callable"
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Vector3, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "set(self: Math.Vector3, *args, **kwargs) -> None\n\nThis method sets the Vector to the given vector value.\n", 
    "kind": "native_callable"
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None\n\nThis method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: Math.Vector3, arg0: Vector3) -> bool


Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setVector(self: Math.Vector3, arg0: Vector3) -> bool\n", 
    "kind": "native_callable"
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.signedAngle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

signedAngle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the signed angle between this vector and another.


Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "signedAngle(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the signed angle between this vector and another.\n", 
    "kind": "native_callable"
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: Math.Vector3) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "tuple(self: Math.Vector3) -> BW::ScriptTuple\n\nThis method returns a tuple representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.yaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.z

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states._REGION_ANCHOR_SHIFT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.getAnchorShift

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
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.isItemsQuantityLimitReached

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
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.isSlotFilled

- Kind: function
- Signature: (outfit, slotId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "outfit", 
      "slotId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/shared.py", 
    "first_line": 636, 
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

- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState.onHovered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState.onItemInstalled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState.onItemRemoved (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState.onItemSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState.onItemUnselected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState.onLocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState.onSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState.onUnhovered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState.onUnlocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState.onUnselected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState.anchor (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState.updater (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState — INHERITS → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.BaseState (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor.changeState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor.setShift (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor.setup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor.updateState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor.direction (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor.position (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor.shift (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor.slotId (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor.state (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor.stateID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor.uid (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor.updater (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Anchor — INHERITS → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.StateContext (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Area — INHERITS → vehicle_systems.tankStructure.TankPartIndexes (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.BaseState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.BaseState.changeState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.BaseState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.BaseState.onEnterState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.BaseState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.BaseState.onExitState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.BaseState — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.CUSTOMIZATION_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.buyItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.createCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.getItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.getPaints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.getStyles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.sellItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.ICustomizationService — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.LockedState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.LockedState.onUnlocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.LockedState — INHERITS → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.PreviewState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.PreviewState.onEnterState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.PreviewState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.PreviewState.onExitState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.PreviewState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.PreviewState.onItemInstalled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.PreviewState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.PreviewState.onItemUnselected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.PreviewState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.PreviewState.onUnhovered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.PreviewState — INHERITS → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.RemoveState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.RemoveState.onItemRemoved (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.RemoveState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.RemoveState.onItemUnselected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.RemoveState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.RemoveState.onUnhovered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.RemoveState — INHERITS → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.SelectedEmptyState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.SelectedEmptyState.onItemInstalled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.SelectedEmptyState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.SelectedEmptyState.onUnselected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.SelectedEmptyState — INHERITS → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.SelectedFilledState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.SelectedFilledState.onEnterState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.SelectedFilledState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.SelectedFilledState.onExitState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.SelectedFilledState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.SelectedFilledState.onUnselected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.SelectedFilledState — INHERITS → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.StateContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.StateContext.changeState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.StateContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.StateContext.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.StateContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.UnselectedEmptyState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.UnselectedEmptyState.onHovered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.UnselectedEmptyState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.UnselectedEmptyState.onItemInstalled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.UnselectedEmptyState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.UnselectedEmptyState.onLocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.UnselectedEmptyState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.UnselectedEmptyState.onSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.UnselectedEmptyState — INHERITS → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.UnselectedFilledState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.UnselectedFilledState.onEnterState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.UnselectedFilledState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.UnselectedFilledState.onExitState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.UnselectedFilledState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.UnselectedFilledState.onHovered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.UnselectedFilledState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.UnselectedFilledState.onSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.UnselectedFilledState — INHERITS → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.AnchorState (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3 — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.angle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3 — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.cross2D (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3 — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.distSqrTo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3 — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.distTo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3 — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.dot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3 — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.flatDistSqrTo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3 — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.flatDistTo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3 — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.getVector (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3 — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.isFinite (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3 — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.isZero (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3 — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.list (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3 — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.normalise (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3 — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.scale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3 — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.set (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3 — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.setPitchYaw (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3 — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.setVector (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3 — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.signedAngle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3 — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.tuple (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3 — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.isReference (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3 — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.length (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3 — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.lengthSquared (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3 — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.pitch (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3 — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.x (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3 — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.y (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3 — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.yaw (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3 — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3.z (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.Vector3 — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:30:54Z | runtime_introspection | Read-only REPL inventory: 149 symbols and 146 relationships.
