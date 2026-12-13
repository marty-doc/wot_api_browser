# Static script analysis

- Source: scripts/client/web/web_client_api/ui/strongholds.pyc
- Source type: loose
- Package: 
- SHA-1: 9fd067b0e9cba416c851f871a6a704934e6161d2
- Status: **BYTECODE_DECOMPILED**
- Module: strongholds

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- StrongholdsWebApiMixin — class (line 9)
  - Bases: object
- StrongholdsWebApiMixin.openStrongholds — method (line 11)
  - Arguments: self; cmd
  - Decorators: Call(func=Name(id='w2c', ctx=Load()), args=[Name(id='W2CSchema', ctx=Load()), Str(s='strongholds')], keywords=[], starargs=None, kwargs=None)
- StrongholdsWebApiMixin.openStrongholds.url — assignment (line 13)
- StrongholdsWebApiMixin.openClanSupply — method (line 16)
  - Arguments: self; cmd
  - Decorators: Call(func=Name(id='w2c', ctx=Load()), args=[Name(id='W2CSchema', ctx=Load()), Str(s='clan_supply')], keywords=[], starargs=None, kwargs=None)
- StrongholdsWebApiMixin.openClanSupply.tabID — assignment (line 18)

## Imports and inheritance

- strongholds -> __future__ (IMPORTS, line 2)
- strongholds -> gui.clans.clan_helpers (IMPORTS, line 3)
- strongholds -> gui.impl.lobby.clan_supply.clan_supply_helpers (IMPORTS, line 4)
- strongholds -> gui.shared (IMPORTS, line 5)
- strongholds -> uilogging.clan_supply.constants (IMPORTS, line 6)
- strongholds -> web.web_client_api (IMPORTS, line 7)
- strongholds.StrongholdsWebApiMixin -> object (INHERITS, line 9)

## Function and method calls

- StrongholdsWebApiMixin.openStrongholds -> getStrongholdUrl (line 13)
- StrongholdsWebApiMixin.openStrongholds -> cmd.custom_parameters.get (line 13)
- StrongholdsWebApiMixin.openStrongholds -> shared_events.showStrongholds (line 14)
- StrongholdsWebApiMixin.openClanSupply -> cmd.custom_parameters.get (line 18)
- StrongholdsWebApiMixin.openClanSupply -> showClanSupplyView (line 19)

## Attribute access

- cmd.custom_parameters.get [LOAD] (line 13)
- cmd.custom_parameters [LOAD] (line 13)
- shared_events.showStrongholds [LOAD] (line 14)
- cmd.custom_parameters.get [LOAD] (line 18)
- cmd.custom_parameters [LOAD] (line 18)
- ClanSupplyLogKeys.CLAN_LANDING [LOAD] (line 19)

## Control flow and exception handling


## Name references

- getStrongholdUrl in StrongholdsWebApiMixin.openStrongholds (line 13)
- cmd in StrongholdsWebApiMixin.openStrongholds (line 13)
- shared_events in StrongholdsWebApiMixin.openStrongholds (line 14)
- url in StrongholdsWebApiMixin.openStrongholds (line 14)
- cmd in StrongholdsWebApiMixin.openClanSupply (line 18)
- showClanSupplyView in StrongholdsWebApiMixin.openClanSupply (line 19)
- tabID in StrongholdsWebApiMixin.openClanSupply (line 19)
- ClanSupplyLogKeys in StrongholdsWebApiMixin.openClanSupply (line 19)
