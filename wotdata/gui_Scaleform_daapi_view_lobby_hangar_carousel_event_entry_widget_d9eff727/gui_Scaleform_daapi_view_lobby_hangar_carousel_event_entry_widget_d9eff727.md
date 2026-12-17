# gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget runtime API

- Module: gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:31:30Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "CarouselEventEntryHolder", 
    "CarouselEventEntryMeta", 
    "IPrbListener", 
    "R", 
    "_VIEWS", 
    "_getActiveCarouselEventEntryID", 
    "absolute_import", 
    "collectCarouselEventEntryPoints", 
    "g_prbLoader", 
    "isAnyEntryVisible", 
    "itertools", 
    "typing", 
    "viewitems"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.CarouselEventEntryHolder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_makeInjectView", 
    "_onPopulate", 
    "updateState"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.CarouselEventEntryMeta.CarouselEventEntryMeta", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.CarouselEventEntryHolder._makeInjectView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.CarouselEventEntryHolder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousel_event_entry_widget.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.CarouselEventEntryHolder._onPopulate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.CarouselEventEntryHolder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousel_event_entry_widget.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.CarouselEventEntryHolder.updateState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.CarouselEventEntryHolder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousel_event_entry_widget.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.CarouselEventEntryMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "updateState"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.CarouselEventEntryMeta.updateState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.CarouselEventEntryMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CarouselEventEntryMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.IPrbListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "prbDispatcher", 
    "prbEntity", 
    "startPrbListening", 
    "stopPrbListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.IPrbListener.prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.IPrbListener"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.IPrbListener.prbEntity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.IPrbListener"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.IPrbListener.startPrbListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.IPrbListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/listener.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.IPrbListener.stopPrbListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.IPrbListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/listener.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget._getActiveCarouselEventEntryID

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
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousel_event_entry_widget.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.collectCarouselEventEntryPoints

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
    "first_line": 625, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.isAnyEntryVisible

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
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousel_event_entry_widget.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.viewitems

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.CarouselEventEntryHolder — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.CarouselEventEntryHolder._makeInjectView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.CarouselEventEntryHolder — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.CarouselEventEntryHolder._onPopulate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.CarouselEventEntryHolder — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.CarouselEventEntryHolder.updateState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.CarouselEventEntryHolder — INHERITS → gui.Scaleform.daapi.view.meta.CarouselEventEntryMeta.CarouselEventEntryMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.CarouselEventEntryHolder — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.CarouselEventEntryMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.CarouselEventEntryMeta.updateState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.CarouselEventEntryMeta — INHERITS → gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.IPrbListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.IPrbListener.startPrbListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.IPrbListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.IPrbListener.stopPrbListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.IPrbListener — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.IPrbListener.prbDispatcher (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.IPrbListener — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.IPrbListener.prbEntity (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.IPrbListener — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget — IMPORTS → itertools (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:31:30Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 14 relationships.
