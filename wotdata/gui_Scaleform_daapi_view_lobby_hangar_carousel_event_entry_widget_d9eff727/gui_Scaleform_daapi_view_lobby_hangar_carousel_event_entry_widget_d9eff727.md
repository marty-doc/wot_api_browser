# gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget runtime API

- Module: gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:27:07Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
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
  "attribute_count": 6, 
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
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.CarouselEventEntryHolder"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.CarouselEventEntryHolder._onPopulate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.CarouselEventEntryHolder"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.CarouselEventEntryHolder.updateState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.CarouselEventEntryHolder"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.CarouselEventEntryMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.CarouselEventEntryMeta"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.IPrbListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.IPrbListener"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.IPrbListener.stopPrbListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.IPrbListener"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget._getActiveCarouselEventEntryID

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.collectCarouselEventEntryPoints

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.isAnyEntryVisible

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.hangar.carousel_event_entry_widget.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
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

- 2026-12-13T12:27:07Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 14 relationships.
