# frontline.gui.Scaleform.daapi.view.meta.FrontlineCarouselFilterPopoverMeta runtime API

- Module: frontline.gui.Scaleform.daapi.view.meta.FrontlineCarouselFilterPopoverMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:02:00Z
- Symbols: 14
- Resources: 0

## Runtime symbols

### frontline.gui.Scaleform.daapi.view.meta.FrontlineCarouselFilterPopoverMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "FrontlineCarouselFilterPopoverMeta", 
    "TankCarouselFilterPopover"
  ]
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineCarouselFilterPopoverMeta.FrontlineCarouselFilterPopoverMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "as_updatePlayListsS", 
    "onPlayListsChange"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopover"
  ]
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineCarouselFilterPopoverMeta.FrontlineCarouselFilterPopoverMeta.as_updatePlayListsS

- Kind: method
- Signature: (self, dataProvider)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineCarouselFilterPopoverMeta.FrontlineCarouselFilterPopoverMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dataProvider"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/meta/FrontlineCarouselFilterPopoverMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineCarouselFilterPopoverMeta.FrontlineCarouselFilterPopoverMeta.onPlayListsChange

- Kind: method
- Signature: (self, playListId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineCarouselFilterPopoverMeta.FrontlineCarouselFilterPopoverMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "playListId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/meta/FrontlineCarouselFilterPopoverMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineCarouselFilterPopoverMeta.TankCarouselFilterPopover

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_BASE_SPECIALS_LIST", 
    "_TankCarouselFilterPopover__settingsCore", 
    "_dispose", 
    "_generateMapping", 
    "_getBaseSpecialsList", 
    "_getInitialVO", 
    "_hasClanWarsVehicles", 
    "_readRowCount", 
    "_saveRowCount", 
    "_update", 
    "switchCarouselType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover"
  ]
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineCarouselFilterPopoverMeta.TankCarouselFilterPopover._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineCarouselFilterPopoverMeta.TankCarouselFilterPopover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/filter_popover.py", 
    "first_line": 537, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineCarouselFilterPopoverMeta.TankCarouselFilterPopover._generateMapping

- Kind: method
- Signature: (cls, hasRented, hasEvent, hasRoles, hasCustomization, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineCarouselFilterPopoverMeta.TankCarouselFilterPopover", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "hasRented", 
      "hasEvent", 
      "hasRoles", 
      "hasCustomization"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/filter_popover.py", 
    "first_line": 506, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineCarouselFilterPopoverMeta.TankCarouselFilterPopover._getBaseSpecialsList

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineCarouselFilterPopoverMeta.TankCarouselFilterPopover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/filter_popover.py", 
    "first_line": 502, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineCarouselFilterPopoverMeta.TankCarouselFilterPopover._getInitialVO

- Kind: method
- Signature: (self, filters, xpRateMultiplier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineCarouselFilterPopoverMeta.TankCarouselFilterPopover", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filters", 
      "xpRateMultiplier"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/filter_popover.py", 
    "first_line": 542, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineCarouselFilterPopoverMeta.TankCarouselFilterPopover._hasClanWarsVehicles

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineCarouselFilterPopoverMeta.TankCarouselFilterPopover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/filter_popover.py", 
    "first_line": 496, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineCarouselFilterPopoverMeta.TankCarouselFilterPopover._readRowCount

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineCarouselFilterPopoverMeta.TankCarouselFilterPopover", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/filter_popover.py", 
    "first_line": 556, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineCarouselFilterPopoverMeta.TankCarouselFilterPopover._saveRowCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineCarouselFilterPopoverMeta.TankCarouselFilterPopover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/filter_popover.py", 
    "first_line": 560, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineCarouselFilterPopoverMeta.TankCarouselFilterPopover._update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineCarouselFilterPopoverMeta.TankCarouselFilterPopover", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isInitial"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/filter_popover.py", 
    "first_line": 565, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineCarouselFilterPopoverMeta.TankCarouselFilterPopover.switchCarouselType

- Kind: method
- Signature: (self, selected)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineCarouselFilterPopoverMeta.TankCarouselFilterPopover", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "selected"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/filter_popover.py", 
    "first_line": 487, 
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

- frontline.gui.Scaleform.daapi.view.meta.FrontlineCarouselFilterPopoverMeta.FrontlineCarouselFilterPopoverMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineCarouselFilterPopoverMeta.FrontlineCarouselFilterPopoverMeta.as_updatePlayListsS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineCarouselFilterPopoverMeta.FrontlineCarouselFilterPopoverMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineCarouselFilterPopoverMeta.FrontlineCarouselFilterPopoverMeta.onPlayListsChange (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineCarouselFilterPopoverMeta.FrontlineCarouselFilterPopoverMeta — INHERITS → gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopover (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineCarouselFilterPopoverMeta.TankCarouselFilterPopover — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineCarouselFilterPopoverMeta.TankCarouselFilterPopover._dispose (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineCarouselFilterPopoverMeta.TankCarouselFilterPopover — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineCarouselFilterPopoverMeta.TankCarouselFilterPopover._generateMapping (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineCarouselFilterPopoverMeta.TankCarouselFilterPopover — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineCarouselFilterPopoverMeta.TankCarouselFilterPopover._getBaseSpecialsList (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineCarouselFilterPopoverMeta.TankCarouselFilterPopover — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineCarouselFilterPopoverMeta.TankCarouselFilterPopover._getInitialVO (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineCarouselFilterPopoverMeta.TankCarouselFilterPopover — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineCarouselFilterPopoverMeta.TankCarouselFilterPopover._hasClanWarsVehicles (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineCarouselFilterPopoverMeta.TankCarouselFilterPopover — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineCarouselFilterPopoverMeta.TankCarouselFilterPopover._readRowCount (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineCarouselFilterPopoverMeta.TankCarouselFilterPopover — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineCarouselFilterPopoverMeta.TankCarouselFilterPopover._saveRowCount (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineCarouselFilterPopoverMeta.TankCarouselFilterPopover — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineCarouselFilterPopoverMeta.TankCarouselFilterPopover._update (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineCarouselFilterPopoverMeta.TankCarouselFilterPopover — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineCarouselFilterPopoverMeta.TankCarouselFilterPopover.switchCarouselType (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineCarouselFilterPopoverMeta.TankCarouselFilterPopover — INHERITS → gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:02:00Z | runtime_introspection | Read-only REPL inventory: 14 symbols and 13 relationships.
