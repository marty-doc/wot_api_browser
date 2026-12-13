# gui.Scaleform.daapi.view.meta.MissionAwardWindowMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.MissionAwardWindowMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:28:51Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.MissionAwardWindowMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "AwardWindowBase", 
    "MissionAwardWindowMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.MissionAwardWindowMeta.AwardWindowBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_AwardWindowBase__playSound", 
    "_dispose", 
    "_getTypeSpecificFields", 
    "_populate", 
    "onWindowClose"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.AwardWindowsBaseMeta.AwardWindowsBaseMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.MissionAwardWindowMeta.AwardWindowBase._AwardWindowBase__playSound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionAwardWindowMeta.AwardWindowBase"
}

### gui.Scaleform.daapi.view.meta.MissionAwardWindowMeta.AwardWindowBase._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionAwardWindowMeta.AwardWindowBase"
}

### gui.Scaleform.daapi.view.meta.MissionAwardWindowMeta.AwardWindowBase._getTypeSpecificFields

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionAwardWindowMeta.AwardWindowBase"
}

### gui.Scaleform.daapi.view.meta.MissionAwardWindowMeta.AwardWindowBase._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionAwardWindowMeta.AwardWindowBase"
}

### gui.Scaleform.daapi.view.meta.MissionAwardWindowMeta.AwardWindowBase.onWindowClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionAwardWindowMeta.AwardWindowBase"
}

### gui.Scaleform.daapi.view.meta.MissionAwardWindowMeta.MissionAwardWindowMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "as_setDataS", 
    "onCurrentQuestClick", 
    "onNextQuestClick"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.award_window_base.AwardWindowBase"
  ]
}

### gui.Scaleform.daapi.view.meta.MissionAwardWindowMeta.MissionAwardWindowMeta.as_setDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionAwardWindowMeta.MissionAwardWindowMeta"
}

### gui.Scaleform.daapi.view.meta.MissionAwardWindowMeta.MissionAwardWindowMeta.onCurrentQuestClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionAwardWindowMeta.MissionAwardWindowMeta"
}

### gui.Scaleform.daapi.view.meta.MissionAwardWindowMeta.MissionAwardWindowMeta.onNextQuestClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionAwardWindowMeta.MissionAwardWindowMeta"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.meta.MissionAwardWindowMeta.AwardWindowBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MissionAwardWindowMeta.AwardWindowBase._AwardWindowBase__playSound (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MissionAwardWindowMeta.AwardWindowBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MissionAwardWindowMeta.AwardWindowBase._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MissionAwardWindowMeta.AwardWindowBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MissionAwardWindowMeta.AwardWindowBase._getTypeSpecificFields (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MissionAwardWindowMeta.AwardWindowBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MissionAwardWindowMeta.AwardWindowBase._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MissionAwardWindowMeta.AwardWindowBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MissionAwardWindowMeta.AwardWindowBase.onWindowClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MissionAwardWindowMeta.AwardWindowBase — INHERITS → gui.Scaleform.daapi.view.meta.AwardWindowsBaseMeta.AwardWindowsBaseMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.MissionAwardWindowMeta.MissionAwardWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MissionAwardWindowMeta.MissionAwardWindowMeta.as_setDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MissionAwardWindowMeta.MissionAwardWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MissionAwardWindowMeta.MissionAwardWindowMeta.onCurrentQuestClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MissionAwardWindowMeta.MissionAwardWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MissionAwardWindowMeta.MissionAwardWindowMeta.onNextQuestClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MissionAwardWindowMeta.MissionAwardWindowMeta — INHERITS → gui.Scaleform.daapi.view.lobby.award_window_base.AwardWindowBase (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:28:51Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
