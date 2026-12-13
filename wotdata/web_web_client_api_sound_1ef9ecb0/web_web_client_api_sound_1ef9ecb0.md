# web.web_client_api.sound runtime API

- Module: web.web_client_api.sound
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:38:20Z
- Symbols: 44
- Resources: 0

## Runtime symbols

### web.web_client_api.sound

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "Field", 
    "HangarSoundWebApi", 
    "IAppLoader", 
    "SoundGroups", 
    "SoundStateWebApi", 
    "SoundWebApi", 
    "W2CSchema", 
    "WWISE", 
    "_HangarSoundSchema", 
    "_SoundSchema", 
    "_SoundStateSchema", 
    "absolute_import", 
    "basestring", 
    "dependency", 
    "viewitems", 
    "w2c", 
    "w2capi"
  ]
}

### web.web_client_api.sound.Field

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "default", 
    "deprecated", 
    "hasType", 
    "hasValidator", 
    "required", 
    "type", 
    "validator"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.sound.Field.hasType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.sound.Field"
}

### web.web_client_api.sound.Field.hasValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.sound.Field"
}

### web.web_client_api.sound.HangarSoundWebApi

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_hangarSoundFini", 
    "getHandlers", 
    "hangarSound", 
    "w2c_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.sound.HangarSoundWebApi._hangarSoundFini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.sound.HangarSoundWebApi"
}

### web.web_client_api.sound.HangarSoundWebApi.getHandlers

- Kind: method
- Signature: (api)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.sound.HangarSoundWebApi"
}

### web.web_client_api.sound.HangarSoundWebApi.hangarSound

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.sound.HangarSoundWebApi"
}

### web.web_client_api.sound.IAppLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "attachCursor", 
    "changeSpace", 
    "createBattle", 
    "createLobby", 
    "destroyBattle", 
    "destroyLobby", 
    "detachCursor", 
    "fini", 
    "getApp", 
    "getAppStateID", 
    "getDefBattleApp", 
    "getDefLobbyApp", 
    "getSpaceID", 
    "getWaitingWorker", 
    "handleKey", 
    "init", 
    "onGUIInitialized", 
    "onGUISpaceBeforeEnter", 
    "onGUISpaceEntered", 
    "onGUISpaceLeft", 
    "showLobby", 
    "switchAccountEntity", 
    "syncCursor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.sound.IAppLoader.attachCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.sound.IAppLoader"
}

### web.web_client_api.sound.IAppLoader.changeSpace

- Kind: method
- Signature: (self, space)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.sound.IAppLoader"
}

### web.web_client_api.sound.IAppLoader.createBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.sound.IAppLoader"
}

### web.web_client_api.sound.IAppLoader.createLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.sound.IAppLoader"
}

### web.web_client_api.sound.IAppLoader.destroyBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.sound.IAppLoader"
}

### web.web_client_api.sound.IAppLoader.destroyLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.sound.IAppLoader"
}

### web.web_client_api.sound.IAppLoader.detachCursor

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.sound.IAppLoader"
}

### web.web_client_api.sound.IAppLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.sound.IAppLoader"
}

### web.web_client_api.sound.IAppLoader.getApp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.sound.IAppLoader"
}

### web.web_client_api.sound.IAppLoader.getAppStateID

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.sound.IAppLoader"
}

### web.web_client_api.sound.IAppLoader.getDefBattleApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.sound.IAppLoader"
}

### web.web_client_api.sound.IAppLoader.getDefLobbyApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.sound.IAppLoader"
}

### web.web_client_api.sound.IAppLoader.getSpaceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.sound.IAppLoader"
}

### web.web_client_api.sound.IAppLoader.getWaitingWorker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.sound.IAppLoader"
}

### web.web_client_api.sound.IAppLoader.handleKey

- Kind: method
- Signature: (self, appNS, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.sound.IAppLoader"
}

### web.web_client_api.sound.IAppLoader.init

- Kind: method
- Signature: (self, appFactory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.sound.IAppLoader"
}

### web.web_client_api.sound.IAppLoader.showLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.sound.IAppLoader"
}

### web.web_client_api.sound.IAppLoader.switchAccountEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.sound.IAppLoader"
}

### web.web_client_api.sound.IAppLoader.syncCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.sound.IAppLoader"
}

### web.web_client_api.sound.SoundStateWebApi

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_ON_EXIT_STATES", 
    "_soundStateFini", 
    "getHandlers", 
    "setSoundState", 
    "w2c_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.sound.SoundStateWebApi._soundStateFini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.sound.SoundStateWebApi"
}

### web.web_client_api.sound.SoundStateWebApi.getHandlers

- Kind: method
- Signature: (api)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.sound.SoundStateWebApi"
}

### web.web_client_api.sound.SoundStateWebApi.setSoundState

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.sound.SoundStateWebApi"
}

### web.web_client_api.sound.SoundWebApi

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_ENTER_EXIT_SOUND_MAPPING", 
    "_soundFini", 
    "getHandlers", 
    "sound", 
    "w2c_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.sound.SoundWebApi._soundFini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.sound.SoundWebApi"
}

### web.web_client_api.sound.SoundWebApi.getHandlers

- Kind: method
- Signature: (api)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.sound.SoundWebApi"
}

### web.web_client_api.sound.SoundWebApi.sound

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.sound.SoundWebApi"
}

### web.web_client_api.sound.W2CSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema"
  ], 
  "bases": [
    "web.web_client_api.Schema"
  ]
}

### web.web_client_api.sound._HangarSoundSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "mute"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

### web.web_client_api.sound._SoundSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "sound_id"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

### web.web_client_api.sound._SoundStateSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "state_name", 
    "state_value"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

### web.web_client_api.sound.basestring

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Type basestring cannot be instantiated; it is the base for str and unicode.

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.sound.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.sound.w2c

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.sound.w2capi

- Kind: function
- Signature: (name=, key=, finiHandlerName=)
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

- web.web_client_api.sound.Field — DECLARES_METHOD → web.web_client_api.sound.Field.hasType (Runtime class dictionary)
- web.web_client_api.sound.Field — DECLARES_METHOD → web.web_client_api.sound.Field.hasValidator (Runtime class dictionary)
- web.web_client_api.sound.Field — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.sound.HangarSoundWebApi — DECLARES_METHOD → web.web_client_api.sound.HangarSoundWebApi._hangarSoundFini (Runtime class dictionary)
- web.web_client_api.sound.HangarSoundWebApi — DECLARES_METHOD → web.web_client_api.sound.HangarSoundWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.sound.HangarSoundWebApi — DECLARES_METHOD → web.web_client_api.sound.HangarSoundWebApi.hangarSound (Runtime class dictionary)
- web.web_client_api.sound.HangarSoundWebApi — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.sound.IAppLoader — DECLARES_METHOD → web.web_client_api.sound.IAppLoader.attachCursor (Runtime class dictionary)
- web.web_client_api.sound.IAppLoader — DECLARES_METHOD → web.web_client_api.sound.IAppLoader.changeSpace (Runtime class dictionary)
- web.web_client_api.sound.IAppLoader — DECLARES_METHOD → web.web_client_api.sound.IAppLoader.createBattle (Runtime class dictionary)
- web.web_client_api.sound.IAppLoader — DECLARES_METHOD → web.web_client_api.sound.IAppLoader.createLobby (Runtime class dictionary)
- web.web_client_api.sound.IAppLoader — DECLARES_METHOD → web.web_client_api.sound.IAppLoader.destroyBattle (Runtime class dictionary)
- web.web_client_api.sound.IAppLoader — DECLARES_METHOD → web.web_client_api.sound.IAppLoader.destroyLobby (Runtime class dictionary)
- web.web_client_api.sound.IAppLoader — DECLARES_METHOD → web.web_client_api.sound.IAppLoader.detachCursor (Runtime class dictionary)
- web.web_client_api.sound.IAppLoader — DECLARES_METHOD → web.web_client_api.sound.IAppLoader.fini (Runtime class dictionary)
- web.web_client_api.sound.IAppLoader — DECLARES_METHOD → web.web_client_api.sound.IAppLoader.getApp (Runtime class dictionary)
- web.web_client_api.sound.IAppLoader — DECLARES_METHOD → web.web_client_api.sound.IAppLoader.getAppStateID (Runtime class dictionary)
- web.web_client_api.sound.IAppLoader — DECLARES_METHOD → web.web_client_api.sound.IAppLoader.getDefBattleApp (Runtime class dictionary)
- web.web_client_api.sound.IAppLoader — DECLARES_METHOD → web.web_client_api.sound.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- web.web_client_api.sound.IAppLoader — DECLARES_METHOD → web.web_client_api.sound.IAppLoader.getSpaceID (Runtime class dictionary)
- web.web_client_api.sound.IAppLoader — DECLARES_METHOD → web.web_client_api.sound.IAppLoader.getWaitingWorker (Runtime class dictionary)
- web.web_client_api.sound.IAppLoader — DECLARES_METHOD → web.web_client_api.sound.IAppLoader.handleKey (Runtime class dictionary)
- web.web_client_api.sound.IAppLoader — DECLARES_METHOD → web.web_client_api.sound.IAppLoader.init (Runtime class dictionary)
- web.web_client_api.sound.IAppLoader — DECLARES_METHOD → web.web_client_api.sound.IAppLoader.showLobby (Runtime class dictionary)
- web.web_client_api.sound.IAppLoader — DECLARES_METHOD → web.web_client_api.sound.IAppLoader.switchAccountEntity (Runtime class dictionary)
- web.web_client_api.sound.IAppLoader — DECLARES_METHOD → web.web_client_api.sound.IAppLoader.syncCursor (Runtime class dictionary)
- web.web_client_api.sound.IAppLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.sound.SoundStateWebApi — DECLARES_METHOD → web.web_client_api.sound.SoundStateWebApi._soundStateFini (Runtime class dictionary)
- web.web_client_api.sound.SoundStateWebApi — DECLARES_METHOD → web.web_client_api.sound.SoundStateWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.sound.SoundStateWebApi — DECLARES_METHOD → web.web_client_api.sound.SoundStateWebApi.setSoundState (Runtime class dictionary)
- web.web_client_api.sound.SoundStateWebApi — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.sound.SoundWebApi — DECLARES_METHOD → web.web_client_api.sound.SoundWebApi._soundFini (Runtime class dictionary)
- web.web_client_api.sound.SoundWebApi — DECLARES_METHOD → web.web_client_api.sound.SoundWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.sound.SoundWebApi — DECLARES_METHOD → web.web_client_api.sound.SoundWebApi.sound (Runtime class dictionary)
- web.web_client_api.sound.SoundWebApi — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.sound.W2CSchema — INHERITS → web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.sound._HangarSoundSchema — INHERITS → web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.sound._SoundSchema — INHERITS → web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.sound._SoundStateSchema — INHERITS → web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.sound.basestring — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.sound — IMPORTS → SoundGroups (Runtime module namespace reference)
- web.web_client_api.sound — IMPORTS → WWISE (Runtime module namespace reference)
- web.web_client_api.sound — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:38:20Z | runtime_introspection | Read-only REPL inventory: 44 symbols and 43 relationships.
