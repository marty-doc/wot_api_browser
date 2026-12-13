# Static script analysis

- Source: scripts/client/messenger/gui/Scaleform/meta/ContactsSettingsViewMeta.py
- Source type: loose
- Package: 
- SHA-1: 6115c3bd142d170f5c3e0bf523075e8ad22563c9
- Status: **SOURCE_PARSED**
- Module: ContactsSettingsViewMeta

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- ContactsSettingsViewMeta — class (line 4)
  - Bases: BaseContactView
- ContactsSettingsViewMeta.showOfflineUsers — method (line 6)
  - Arguments: self; value
- ContactsSettingsViewMeta.showOthers — method (line 9)
  - Arguments: self; value
- ContactsSettingsViewMeta.messagesNotFromContacts — method (line 12)
  - Arguments: self; value

## Imports and inheritance

- ContactsSettingsViewMeta -> messenger.gui.Scaleform.view.lobby.BaseContactView (IMPORTS, line 2)
- ContactsSettingsViewMeta.ContactsSettingsViewMeta -> BaseContactView (INHERITS, line 4)

## Function and method calls

- ContactsSettingsViewMeta.showOfflineUsers -> self._printOverrideError (line 7)
- ContactsSettingsViewMeta.showOthers -> self._printOverrideError (line 10)
- ContactsSettingsViewMeta.messagesNotFromContacts -> self._printOverrideError (line 13)

## Attribute access

- self._printOverrideError [LOAD] (line 7)
- self._printOverrideError [LOAD] (line 10)
- self._printOverrideError [LOAD] (line 13)

## Control flow and exception handling


## Name references

- self in ContactsSettingsViewMeta.showOfflineUsers (line 7)
- self in ContactsSettingsViewMeta.showOthers (line 10)
- self in ContactsSettingsViewMeta.messagesNotFromContacts (line 13)
