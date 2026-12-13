# Static script analysis

- Source: scripts/client/web/web_client_api/request/access_token.pyc
- Source type: loose
- Package: 
- SHA-1: 6894e0ac1b9731590c078372f423a0c097017f77
- Status: **BYTECODE_DECOMPILED**
- Module: access_token

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- _RequestAccessTokenSchema — class (line 8)
  - Bases: W2CSchema
- _RequestAccessTokenSchema.force — assignment (line 9)
- AccessTokenWebApiMixin — class (line 12)
  - Bases: object
- AccessTokenWebApiMixin._connectionMgr — assignment (line 13)
- AccessTokenWebApiMixin._webCtrl — assignment (line 14)
- AccessTokenWebApiMixin.accessToken — method (line 16)
  - Arguments: self; cmd
  - Decorators: Call(func=Name(id='w2c', ctx=Load()), args=[Name(id='_RequestAccessTokenSchema', ctx=Load()), Str(s='access_token')], keywords=[], starargs=None, kwargs=None)
- AccessTokenWebApiMixin.accessToken.accessTokenData — assignment (line 18)

## Imports and inheritance

- access_token -> __future__ (IMPORTS, line 2)
- access_token -> helpers (IMPORTS, line 3)
- access_token -> skeletons.connection_mgr (IMPORTS, line 4)
- access_token -> skeletons.gui.web (IMPORTS, line 5)
- access_token -> web.web_client_api (IMPORTS, line 6)
- access_token._RequestAccessTokenSchema -> W2CSchema (INHERITS, line 8)
- access_token.AccessTokenWebApiMixin -> object (INHERITS, line 12)

## Function and method calls

- _RequestAccessTokenSchema -> Field (line 9)
- AccessTokenWebApiMixin -> dependency.descriptor (line 13)
- AccessTokenWebApiMixin -> dependency.descriptor (line 14)
- AccessTokenWebApiMixin.accessToken -> self._webCtrl.getAccessTokenData (line 18)
- AccessTokenWebApiMixin.accessToken -> str (line 20)
- AccessTokenWebApiMixin.accessToken -> str (line 21)
- AccessTokenWebApiMixin.accessToken -> time_utils.getCurrentTimestamp (line 22)
- AccessTokenWebApiMixin.accessToken -> str (line 23)

## Attribute access

- dependency.descriptor [LOAD] (line 13)
- dependency.descriptor [LOAD] (line 14)
- self._webCtrl.getAccessTokenData [LOAD] (line 18)
- self._webCtrl [LOAD] (line 18)
- cmd.force [LOAD] (line 18)
- self._connectionMgr.databaseID [LOAD] (line 20)
- self._connectionMgr [LOAD] (line 20)
- accessTokenData.accessToken [LOAD] (line 21)
- accessTokenData.expiresAt [LOAD] (line 22)
- time_utils.getCurrentTimestamp [LOAD] (line 22)
- self._connectionMgr.peripheryID [LOAD] (line 23)
- self._connectionMgr [LOAD] (line 23)

## Control flow and exception handling

- YIELD in AccessTokenWebApiMixin.accessToken (line 18)
- IF in AccessTokenWebApiMixin.accessToken (line 19)
- YIELD in AccessTokenWebApiMixin.accessToken (line 20)
- YIELD in AccessTokenWebApiMixin.accessToken (line 25)
- RETURN in AccessTokenWebApiMixin.accessToken (line 26)

## Name references

- Field in _RequestAccessTokenSchema (line 9)
- False in _RequestAccessTokenSchema (line 9)
- bool in _RequestAccessTokenSchema (line 9)
- dependency in AccessTokenWebApiMixin (line 13)
- IConnectionManager in AccessTokenWebApiMixin (line 13)
- dependency in AccessTokenWebApiMixin (line 14)
- IWebController in AccessTokenWebApiMixin (line 14)
- self in AccessTokenWebApiMixin.accessToken (line 18)
- cmd in AccessTokenWebApiMixin.accessToken (line 18)
- accessTokenData in AccessTokenWebApiMixin.accessToken (line 19)
- None in AccessTokenWebApiMixin.accessToken (line 19)
- str in AccessTokenWebApiMixin.accessToken (line 20)
- self in AccessTokenWebApiMixin.accessToken (line 20)
- str in AccessTokenWebApiMixin.accessToken (line 21)
- accessTokenData in AccessTokenWebApiMixin.accessToken (line 21)
- accessTokenData in AccessTokenWebApiMixin.accessToken (line 22)
- time_utils in AccessTokenWebApiMixin.accessToken (line 22)
- str in AccessTokenWebApiMixin.accessToken (line 23)
- self in AccessTokenWebApiMixin.accessToken (line 23)
