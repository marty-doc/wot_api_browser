# messenger.gui.Scaleform.meta.ContactsListPopoverMeta runtime API

- Module: messenger.gui.Scaleform.meta.ContactsListPopoverMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:15Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### messenger.gui.Scaleform.meta.ContactsListPopoverMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ContactsListPopoverMeta", 
    "SmartPopOverView"
  ]
}

### messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "addToFriends", 
    "addToIgnored", 
    "as_createContactNoteS", 
    "as_editContactNoteS", 
    "as_editGroupS", 
    "as_removeGroupS", 
    "as_setInitInfoS", 
    "changeGroup", 
    "copyIntoGroup", 
    "isEnabledInRoaming"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView"
  ]
}

### messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta.addToFriends

- Kind: method
- Signature: (self, uid, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta"
}

### messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta.addToIgnored

- Kind: method
- Signature: (self, uid, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta"
}

### messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta.as_createContactNoteS

- Kind: method
- Signature: (self, userName, databaseID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta"
}

### messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta.as_editContactNoteS

- Kind: method
- Signature: (self, userName, databaseID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta"
}

### messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta.as_editGroupS

- Kind: method
- Signature: (self, targetGroupName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta"
}

### messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta.as_removeGroupS

- Kind: method
- Signature: (self, targetGroupName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta"
}

### messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta.as_setInitInfoS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta"
}

### messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta.changeGroup

- Kind: method
- Signature: (self, dbId, contactName, groupData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta"
}

### messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta.copyIntoGroup

- Kind: method
- Signature: (self, contactDbId, groupData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta"
}

### messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta.isEnabledInRoaming

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta"
}

### messenger.gui.Scaleform.meta.ContactsListPopoverMeta.SmartPopOverView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta.SmartPopOverViewMeta"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta — DECLARES_METHOD → messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta.addToFriends (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta — DECLARES_METHOD → messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta.addToIgnored (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta — DECLARES_METHOD → messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta.as_createContactNoteS (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta — DECLARES_METHOD → messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta.as_editContactNoteS (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta — DECLARES_METHOD → messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta.as_editGroupS (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta — DECLARES_METHOD → messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta.as_removeGroupS (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta — DECLARES_METHOD → messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta.as_setInitInfoS (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta — DECLARES_METHOD → messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta.changeGroup (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta — DECLARES_METHOD → messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta.copyIntoGroup (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta — DECLARES_METHOD → messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta.isEnabledInRoaming (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta — INHERITS → gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView (Runtime class __bases__)
- messenger.gui.Scaleform.meta.ContactsListPopoverMeta.SmartPopOverView — INHERITS → gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta.SmartPopOverViewMeta (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:15Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 12 relationships.
