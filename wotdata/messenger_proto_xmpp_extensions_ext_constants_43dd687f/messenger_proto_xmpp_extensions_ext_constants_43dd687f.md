# messenger.proto.xmpp.extensions.ext_constants runtime API

- Module: messenger.proto.xmpp.extensions.ext_constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:31Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### messenger.proto.xmpp.extensions.ext_constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "XML_NAME_SPACE", 
    "XML_TAG_NAME"
  ]
}

### messenger.proto.xmpp.extensions.ext_constants.XML_NAME_SPACE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "BLOCKING_CMD", 
    "CHAT_STATES", 
    "DATA_FORMS", 
    "DELAY", 
    "DISCO_INFO", 
    "DISCO_ITEMS", 
    "MUC_OWNER", 
    "PING", 
    "RESULT_SET_MANAGEMENT", 
    "STANZA_ERROR", 
    "WG_CLIENT", 
    "WG_DISCO_ITEMS", 
    "WG_EXTENSION", 
    "WG_EXTENSION_EXTRA", 
    "WG_MESSAGE_ID", 
    "WG_MUC_ROOMS", 
    "WG_PRIVATE_HISTORY", 
    "WG_SPA_RESOLVER", 
    "WG_STORAGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.extensions.ext_constants.XML_TAG_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "BLOCK_ITEM", 
    "BLOCK_LIST", 
    "CREATED_BY", 
    "CRITERION", 
    "DELAY", 
    "ERROR", 
    "FEATURE", 
    "FIELD", 
    "FILTER", 
    "IDENTITY", 
    "ITEM", 
    "LIST", 
    "MESSAGE", 
    "PING", 
    "QUERY", 
    "SET", 
    "UNBLOCK_ITEM", 
    "VALUE", 
    "WG_CLIENT", 
    "WG_EXTENSION", 
    "WG_EXTENSION_EXTRA", 
    "WG_MESSAGE_ID", 
    "WG_MUC_PRIVILEGES", 
    "WG_NICKNAME_PREFIX_SEARCH", 
    "WG_PRIVATE_HISTORY", 
    "X"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- messenger.proto.xmpp.extensions.ext_constants.XML_NAME_SPACE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.extensions.ext_constants.XML_TAG_NAME — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:31Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 2 relationships.
