# gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker runtime API

- Module: gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:29:27Z
- Symbols: 129
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "AlwaysValidObject", 
    "BiDirectionComposer", 
    "CollectableStats", 
    "Event", 
    "ExchangeBlock", 
    "ExchangeBroker", 
    "ExchangeComponent", 
    "ExchangeCtx", 
    "IExchangeComponent", 
    "IExchangeComposer", 
    "IExternalExchangeComponent", 
    "IGR_TYPE", 
    "MessengerStorageDescriptor", 
    "NoCollectableStats", 
    "NoExchangeBlock", 
    "NoExchangeComponent", 
    "SingleSideComposer", 
    "StatusComponent", 
    "USER_TAG", 
    "UserEntityScope", 
    "UsersStorage", 
    "VehicleComponent", 
    "absolute_import", 
    "contextmanager", 
    "weakref"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.AlwaysValidObject

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_makeName", 
    "getName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.AlwaysValidObject._makeName

- Kind: method
- Signature: (cls, parentName, nodeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.AlwaysValidObject", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "parentName", 
      "nodeName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 381, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.AlwaysValidObject.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.AlwaysValidObject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.BiDirectionComposer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_left", 
    "_right", 
    "addItem", 
    "clear", 
    "compose"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.IExchangeComposer"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.BiDirectionComposer.addItem

- Kind: method
- Signature: (self, isEnemy, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.BiDirectionComposer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isEnemy", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/broker.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.BiDirectionComposer.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.BiDirectionComposer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/broker.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.BiDirectionComposer.compose

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.BiDirectionComposer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/broker.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.CollectableStats

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_CollectableStats__score", 
    "_setTotalScore", 
    "addVehicleStatsUpdate", 
    "addVehicleStatusUpdate", 
    "clear", 
    "getTotalScore", 
    "getTotalStats", 
    "onTotalScoreUpdated"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.CollectableStats._setTotalScore

- Kind: method
- Signature: (self, leftScope, rightScope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.CollectableStats", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "leftScope", 
      "rightScope"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/broker.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.CollectableStats.addVehicleStatsUpdate

- Kind: method
- Signature: (self, vInfoVO, vStatsVO)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.CollectableStats", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vInfoVO", 
      "vStatsVO"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/broker.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.CollectableStats.addVehicleStatusUpdate

- Kind: method
- Signature: (self, vInfoVO)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.CollectableStats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vInfoVO"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/broker.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.CollectableStats.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.CollectableStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/broker.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.CollectableStats.getTotalScore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.CollectableStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/broker.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.CollectableStats.getTotalStats

- Kind: method
- Signature: (self, arenaVisitor, sessionProvider)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.CollectableStats", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "arenaVisitor", 
      "sessionProvider"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/broker.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_component", 
    "_composer", 
    "addSortIDs", 
    "addTotalStats", 
    "clear", 
    "destroy", 
    "get", 
    "getCollectedComponent", 
    "getComponent", 
    "setCtx"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.IExternalExchangeComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBlock.addSortIDs

- Kind: method
- Signature: (self, arenaDP, *flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaDP"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/broker.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBlock.addTotalStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stats"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/broker.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBlock.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/broker.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBlock.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/broker.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBlock.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "forced"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/broker.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBlock.getCollectedComponent

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBlock", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/common/Lib/contextlib.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBlock.getComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/broker.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBlock.setCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/broker.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBroker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_ctx", 
    "_invitations", 
    "_playerStatus", 
    "_usersTags", 
    "_vehiclesInfo", 
    "_vehiclesStats", 
    "_vehiclesStatus", 
    "destroy", 
    "getInvitationsExchange", 
    "getPlayerStatusExchange", 
    "getUserTagsItemExchange", 
    "getUsersTagsExchange", 
    "getVehicleStatusExchange", 
    "getVehiclesInfoExchange", 
    "getVehiclesStatsExchange", 
    "setInvitationsExchange", 
    "setPlayerStatusExchange", 
    "setUsersTagsExchange", 
    "setVehicleStatusExchange", 
    "setVehiclesInfoExchange", 
    "setVehiclesStatsExchange"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBroker.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBroker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/broker.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBroker.getInvitationsExchange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBroker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/broker.py", 
    "first_line": 431, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBroker.getPlayerStatusExchange

- Kind: method
- Signature: (self, isEnemy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBroker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isEnemy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/broker.py", 
    "first_line": 405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBroker.getUserTagsItemExchange

- Kind: method
- Signature: (self, isEnemy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBroker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isEnemy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/broker.py", 
    "first_line": 425, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBroker.getUsersTagsExchange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBroker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/broker.py", 
    "first_line": 416, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBroker.getVehicleStatusExchange

- Kind: method
- Signature: (self, isEnemy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBroker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isEnemy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/broker.py", 
    "first_line": 386, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBroker.getVehiclesInfoExchange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBroker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/broker.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBroker.getVehiclesStatsExchange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBroker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/broker.py", 
    "first_line": 396, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBroker.setInvitationsExchange

- Kind: method
- Signature: (self, exchange)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBroker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "exchange"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/broker.py", 
    "first_line": 435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBroker.setPlayerStatusExchange

- Kind: method
- Signature: (self, exchange)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBroker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "exchange"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/broker.py", 
    "first_line": 411, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBroker.setUsersTagsExchange

- Kind: method
- Signature: (self, exchange)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBroker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "exchange"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/broker.py", 
    "first_line": 420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBroker.setVehicleStatusExchange

- Kind: method
- Signature: (self, exchange)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBroker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "exchange"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/broker.py", 
    "first_line": 392, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBroker.setVehiclesInfoExchange

- Kind: method
- Signature: (self, exchange)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBroker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "exchange"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/broker.py", 
    "first_line": 381, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBroker.setVehiclesStatsExchange

- Kind: method
- Signature: (self, exchange)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBroker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "exchange"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/broker.py", 
    "first_line": 400, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_ctx", 
    "_isEnemy", 
    "clear", 
    "destroy", 
    "get", 
    "getCtx", 
    "isEnemy", 
    "setCtx", 
    "setEnemy"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.IExchangeComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeComponent.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/broker.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeComponent.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/broker.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeComponent.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "forced"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/broker.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeComponent.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/broker.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeComponent.isEnemy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/broker.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeComponent.setCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/broker.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeComponent.setEnemy

- Kind: method
- Signature: (self, isEnemy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isEnemy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/broker.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_ExchangeCtx__playerFormatter", 
    "addTagByIGRType", 
    "clear", 
    "getPlayerFullName", 
    "getUserTags", 
    "usersStorage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeCtx.addTagByIGRType

- Kind: method
- Signature: (userTags, igrType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "userTags", 
      "igrType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/broker.py", 
    "first_line": 322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeCtx.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/broker.py", 
    "first_line": 307, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeCtx.getPlayerFullName

- Kind: method
- Signature: (self, vInfoVO)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vInfoVO"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/broker.py", 
    "first_line": 310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeCtx.getUserTags

- Kind: method
- Signature: (self, avatarSessionID, igrType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeCtx", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "avatarSessionID", 
      "igrType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/broker.py", 
    "first_line": 313, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.IExchangeComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "clear", 
    "destroy", 
    "get"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.IExchangeComponent.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.IExchangeComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/broker.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.IExchangeComponent.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.IExchangeComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/broker.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.IExchangeComponent.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.IExchangeComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "forced"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/broker.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.IExchangeComposer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "clear", 
    "compose"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.IExchangeComposer.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.IExchangeComposer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/broker.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.IExchangeComposer.compose

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.IExchangeComposer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/broker.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.IExternalExchangeComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "clear", 
    "get"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.IExchangeComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.IExternalExchangeComponent.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.IExternalExchangeComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/broker.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.IExternalExchangeComponent.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.IExternalExchangeComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "forced"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/broker.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.IGR_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BASE", 
    "NONE", 
    "PREMIUM", 
    "RANGE"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.MessengerStorageDescriptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "get"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.MessengerStorageDescriptor.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.MessengerStorageDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/descriptor.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.NoCollectableStats

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "addVehicleStatsUpdate", 
    "addVehicleStatusUpdate", 
    "clear", 
    "getTotalScore", 
    "getTotalStats"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.CollectableStats"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.NoCollectableStats.addVehicleStatsUpdate

- Kind: method
- Signature: (self, vInfoVO, vStatsVO)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.NoCollectableStats", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vInfoVO", 
      "vStatsVO"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/broker.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.NoCollectableStats.addVehicleStatusUpdate

- Kind: method
- Signature: (self, vInfoVO)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.NoCollectableStats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vInfoVO"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/broker.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.NoCollectableStats.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.NoCollectableStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/broker.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.NoCollectableStats.getTotalScore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.NoCollectableStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/broker.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.NoCollectableStats.getTotalStats

- Kind: method
- Signature: (self, arenaVisitor, sessionProvider)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.NoCollectableStats", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "arenaVisitor", 
      "sessionProvider"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/broker.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.NoExchangeBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "addSortIDs", 
    "addTotalStats", 
    "get", 
    "getCollectedComponent"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBlock", 
    "shared_utils.AlwaysValidObject"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.NoExchangeBlock.addSortIDs

- Kind: method
- Signature: (self, arenaDP, *flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.NoExchangeBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaDP"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/broker.py", 
    "first_line": 292, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.NoExchangeBlock.addTotalStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.NoExchangeBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stats"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/broker.py", 
    "first_line": 295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.NoExchangeBlock.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.NoExchangeBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "forced"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/broker.py", 
    "first_line": 285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.NoExchangeBlock.getCollectedComponent

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.NoExchangeBlock", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/common/Lib/contextlib.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.NoExchangeComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "clear", 
    "get"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeComponent", 
    "shared_utils.AlwaysValidObject"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.NoExchangeComponent.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.NoExchangeComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/broker.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.NoExchangeComponent.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.NoExchangeComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "forced"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/broker.py", 
    "first_line": 271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.SingleSideComposer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_items", 
    "_sortKey", 
    "_voField", 
    "addItem", 
    "clear", 
    "compose"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.IExchangeComposer"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.SingleSideComposer.addItem

- Kind: method
- Signature: (self, _, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.SingleSideComposer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "_", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/broker.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.SingleSideComposer.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.SingleSideComposer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/broker.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.SingleSideComposer.compose

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.SingleSideComposer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/broker.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.StatusComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_status", 
    "clear", 
    "get", 
    "setStatus"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.VehicleComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.StatusComponent.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.StatusComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/broker.py", 
    "first_line": 253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.StatusComponent.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.StatusComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "forced"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/broker.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.StatusComponent.setStatus

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.StatusComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "status"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/broker.py", 
    "first_line": 264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.USER_TAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "BAN_CHAT", 
    "CACHED", 
    "CLAN_MEMBER", 
    "CURRENT", 
    "FRIEND", 
    "IGNORED", 
    "IGNORED_TMP", 
    "IGR_BASE", 
    "IGR_PREMIUM", 
    "INVALID_NAME", 
    "INVALID_RATING", 
    "MUTED", 
    "OTHER_CLAN_MEMBER", 
    "PRESENCE_DND", 
    "SEARCH", 
    "SUB_APPROVED", 
    "SUB_CANCELED", 
    "SUB_FROM", 
    "SUB_IN_PROCESS", 
    "SUB_NONE", 
    "SUB_PENDING_IN", 
    "SUB_PENDING_OUT", 
    "SUB_TO", 
    "TEMP", 
    "WO_NOTIFICATION", 
    "_ALL_CONTACTS", 
    "_CLOSED_CONTACTS", 
    "_SHARED_TAGS", 
    "filterAllContactsTags", 
    "filterClosedContactsTags", 
    "filterSharedTags", 
    "filterToRemoveTags"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.USER_TAG.filterAllContactsTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.USER_TAG", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/m_constants.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.USER_TAG.filterClosedContactsTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.USER_TAG", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/m_constants.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.USER_TAG.filterSharedTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.USER_TAG", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/m_constants.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.USER_TAG.filterToRemoveTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.USER_TAG", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/m_constants.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UserEntityScope

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "BATTLE", 
    "LOBBY"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "_UsersStorage__breakers", 
    "_UsersStorage__clanMembersIDs", 
    "_UsersStorage__contacts", 
    "_UsersStorage__emptyGroups", 
    "_UsersStorage__openedGroups", 
    "_getCachedData", 
    "_getServerRevKey", 
    "_setCachedData", 
    "_syncEmptyGroups", 
    "addEmptyGroup", 
    "addUser", 
    "all", 
    "changeEmptyGroup", 
    "clear", 
    "clearBreakers", 
    "getClanMembersIterator", 
    "getCount", 
    "getEmptyGroups", 
    "getGroups", 
    "getGroupsDict", 
    "getList", 
    "getOpenedGroups", 
    "getUser", 
    "getUserGuiType", 
    "isClanMember", 
    "isGroupEmpty", 
    "isGroupExists", 
    "markAsBreaker", 
    "reduce", 
    "removeTags", 
    "removeUser", 
    "setClanMembersList", 
    "setOpenedGroups", 
    "setUser", 
    "switch"
  ], 
  "bases": [
    "messenger.storage.local_cache.RevCachedStorage"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage._getCachedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 433, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage._getServerRevKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 503, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage._setCachedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 462, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage._syncEmptyGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage.addEmptyGroup

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage.addUser

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "user"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage.all

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage.changeEmptyGroup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "exclude", 
      "include"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage.clearBreakers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage.getClanMembersIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "exCurrent"
    ], 
    "code_flags": 16483, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage.getCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "criteria", 
      "iterator"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage.getEmptyGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage.getGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage.getGroupsDict

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "criteria", 
      "includeEmpty"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage.getList

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "criteria", 
      "iterator"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage.getOpenedGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 367, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage.getUser

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "userID", 
      "protoType", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "1"
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage.getUserGuiType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "userID", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage.isClanMember

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage.isGroupEmpty

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage.isGroupExists

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage.markAsBreaker

- Kind: method
- Signature: (self, userID, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "userID", 
      "flag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage.reduce

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage.removeTags

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tags", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage.removeUser

- Kind: method
- Signature: (self, sessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sessionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage.setClanMembersList

- Kind: method
- Signature: (self, members)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "members"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 370, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage.setOpenedGroups

- Kind: method
- Signature: (self, category, name, isOpened)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "category", 
      "name", 
      "isOpened"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage.setUser

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "user"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage.switch

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.VehicleComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_vehicleID", 
    "clear", 
    "get", 
    "setVehicleID"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.VehicleComponent.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.VehicleComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/broker.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.VehicleComponent.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.VehicleComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "forced"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/broker.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.VehicleComponent.setVehicleID

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.VehicleComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/broker.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.contextmanager

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/common/Lib/contextlib.py", 
    "first_line": 54, 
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

- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.AlwaysValidObject — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.AlwaysValidObject._makeName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.AlwaysValidObject — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.AlwaysValidObject.getName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.AlwaysValidObject — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.BiDirectionComposer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.BiDirectionComposer.addItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.BiDirectionComposer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.BiDirectionComposer.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.BiDirectionComposer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.BiDirectionComposer.compose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.BiDirectionComposer — INHERITS → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.IExchangeComposer (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.CollectableStats — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.CollectableStats._setTotalScore (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.CollectableStats — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.CollectableStats.addVehicleStatsUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.CollectableStats — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.CollectableStats.addVehicleStatusUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.CollectableStats — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.CollectableStats.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.CollectableStats — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.CollectableStats.getTotalScore (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.CollectableStats — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.CollectableStats.getTotalStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.CollectableStats — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBlock — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBlock.addSortIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBlock — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBlock.addTotalStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBlock — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBlock.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBlock — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBlock.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBlock — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBlock.get (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBlock — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBlock.getCollectedComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBlock — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBlock.getComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBlock — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBlock.setCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBlock — INHERITS → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.IExternalExchangeComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBroker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBroker.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBroker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBroker.getInvitationsExchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBroker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBroker.getPlayerStatusExchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBroker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBroker.getUserTagsItemExchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBroker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBroker.getUsersTagsExchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBroker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBroker.getVehicleStatusExchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBroker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBroker.getVehiclesInfoExchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBroker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBroker.getVehiclesStatsExchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBroker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBroker.setInvitationsExchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBroker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBroker.setPlayerStatusExchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBroker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBroker.setUsersTagsExchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBroker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBroker.setVehicleStatusExchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBroker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBroker.setVehiclesInfoExchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBroker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBroker.setVehiclesStatsExchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBroker — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeComponent.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeComponent.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeComponent.get (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeComponent.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeComponent.isEnemy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeComponent.setCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeComponent.setEnemy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeComponent — INHERITS → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.IExchangeComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeCtx.addTagByIGRType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeCtx.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeCtx.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeCtx.getUserTags (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeCtx — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.IExchangeComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.IExchangeComponent.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.IExchangeComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.IExchangeComponent.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.IExchangeComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.IExchangeComponent.get (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.IExchangeComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.IExchangeComposer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.IExchangeComposer.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.IExchangeComposer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.IExchangeComposer.compose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.IExchangeComposer — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.IExternalExchangeComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.IExternalExchangeComponent.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.IExternalExchangeComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.IExternalExchangeComponent.get (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.IExternalExchangeComponent — INHERITS → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.IExchangeComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.MessengerStorageDescriptor — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.MessengerStorageDescriptor.get (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.MessengerStorageDescriptor — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.NoCollectableStats — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.NoCollectableStats.addVehicleStatsUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.NoCollectableStats — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.NoCollectableStats.addVehicleStatusUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.NoCollectableStats — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.NoCollectableStats.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.NoCollectableStats — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.NoCollectableStats.getTotalScore (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.NoCollectableStats — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.NoCollectableStats.getTotalStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.NoCollectableStats — INHERITS → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.CollectableStats (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.NoExchangeBlock — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.NoExchangeBlock.addSortIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.NoExchangeBlock — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.NoExchangeBlock.addTotalStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.NoExchangeBlock — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.NoExchangeBlock.get (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.NoExchangeBlock — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.NoExchangeBlock.getCollectedComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.NoExchangeBlock — INHERITS → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBlock (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.NoExchangeBlock — INHERITS → shared_utils.AlwaysValidObject (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.NoExchangeComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.NoExchangeComponent.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.NoExchangeComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.NoExchangeComponent.get (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.NoExchangeComponent — INHERITS → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.NoExchangeComponent — INHERITS → shared_utils.AlwaysValidObject (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.SingleSideComposer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.SingleSideComposer.addItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.SingleSideComposer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.SingleSideComposer.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.SingleSideComposer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.SingleSideComposer.compose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.SingleSideComposer — INHERITS → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.IExchangeComposer (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.StatusComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.StatusComponent.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.StatusComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.StatusComponent.get (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.StatusComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.StatusComponent.setStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.StatusComponent — INHERITS → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.VehicleComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.USER_TAG — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.USER_TAG.filterAllContactsTags (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.USER_TAG — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.USER_TAG.filterClosedContactsTags (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.USER_TAG — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.USER_TAG.filterSharedTags (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.USER_TAG — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.USER_TAG.filterToRemoveTags (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.USER_TAG — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UserEntityScope — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage._getCachedData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage._getServerRevKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage._setCachedData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage._syncEmptyGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage.addEmptyGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage.addUser (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage.all (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage.changeEmptyGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage.clearBreakers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage.getClanMembersIterator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage.getCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage.getEmptyGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage.getGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage.getGroupsDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage.getList (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage.getOpenedGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage.getUser (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage.getUserGuiType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage.isClanMember (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage.isGroupEmpty (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage.isGroupExists (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage.markAsBreaker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage.reduce (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage.removeTags (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage.removeUser (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage.setClanMembersList (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage.setOpenedGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage.setUser (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage.switch (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.UsersStorage — INHERITS → messenger.storage.local_cache.RevCachedStorage (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.VehicleComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.VehicleComponent.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.VehicleComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.VehicleComponent.get (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.VehicleComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.VehicleComponent.setVehicleID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.VehicleComponent — INHERITS → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker — IMPORTS → Event (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:29:27Z | runtime_introspection | Read-only REPL inventory: 129 symbols and 130 relationships.
