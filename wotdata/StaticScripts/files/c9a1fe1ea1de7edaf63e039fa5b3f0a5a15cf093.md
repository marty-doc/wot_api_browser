# Static script analysis

- Source: scripts/client/gui/login/social_networks/Manager.pyc
- Source type: loose
- Package: 
- SHA-1: 240a24ab8ee85d5f346a96712aa0af54bc16b535
- Status: **BYTECODE_DECOMPILED**
- Module: Manager

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- SOCIAL_NETWORKS — class (line 8)
  - Bases: object
- SOCIAL_NETWORKS.FACEBOOK — assignment (line 9)
- SOCIAL_NETWORKS.GOOGLE — assignment (line 10)
- SOCIAL_NETWORKS.WGNI — assignment (line 11)
- SOCIAL_NETWORKS.VKONTAKTE — assignment (line 12)
- SOCIAL_NETWORKS.YAHOO — assignment (line 13)
- SOCIAL_NETWORKS.NAVER — assignment (line 14)
- SOCIAL_NETWORKS.TWITTER — assignment (line 15)
- SOCIAL_NETWORKS.ODNOKLASSNIKI — assignment (line 16)
- Manager — class (line 19)
  - Bases: CredentialsLoginManager
- Manager.__init__ — method (line 21)
  - Arguments: self
- Manager.init — method (line 26)
  - Arguments: self
- Manager.fini — method (line 30)
  - Arguments: self
- Manager.initiateSocialLogin — method (line 36)
  - Arguments: self; socialNetworkName; serverName; rememberUser; isRegistration
- Manager.initiateSocialLogin.authMethod — assignment (line 37)
- Manager.initiateSocialLogin.serverName — assignment (line 38)
- Manager.initiateSocialLogin.loginParams — assignment (line 43)
- Manager.getAvailableSocialNetworks — staticmethod (line 51)
  - Decorators: Name(id='staticmethod', ctx=Load())
- Manager.getAvailableSocialNetworks.socialNetworks — assignment (line 53)

## Imports and inheritance

- Manager -> BigWorld (IMPORTS, line 2)
- Manager -> gui (IMPORTS, line 3)
- Manager -> connection_mgr (IMPORTS, line 4)
- Manager -> gui.login.Manager (IMPORTS, line 5)
- Manager -> WebBridge (IMPORTS, line 6)
- Manager.SOCIAL_NETWORKS -> object (INHERITS, line 8)
- Manager.Manager -> CredentialsLoginManager (INHERITS, line 19)

## Function and method calls

- Manager.__init__ -> CredentialsLoginManager.__init__ (line 22)
- Manager.init -> CredentialsLoginManager.init (line 27)
- Manager.init -> WebBridge (line 28)
- Manager.fini -> CredentialsLoginManager.fini (line 31)
- Manager.fini -> self.__webBridge.fini (line 32)
- Manager.initiateSocialLogin -> self._getHost (line 38)
- Manager.initiateSocialLogin -> BigWorld.wg_cpsalt (line 39)
- Manager.initiateSocialLogin -> str (line 45)
- Manager.initiateSocialLogin -> int (line 45)
- Manager.initiateSocialLogin -> self.__webBridge.initiateLogin (line 49)
- Manager.getAvailableSocialNetworks -> socialNetworks.append (line 55)
- Manager.getAvailableSocialNetworks -> socialNetworks.append (line 57)
- Manager.getAvailableSocialNetworks -> socialNetworks.append (line 59)
- Manager.getAvailableSocialNetworks -> socialNetworks.append (line 61)
- Manager.getAvailableSocialNetworks -> socialNetworks.append (line 63)
- Manager.getAvailableSocialNetworks -> socialNetworks.append (line 65)

## Attribute access

- CredentialsLoginManager.__init__ [LOAD] (line 22)
- self.__webBridge [STORE] (line 23)
- CredentialsLoginManager.init [LOAD] (line 27)
- self.__webBridge [STORE] (line 28)
- self._preferences [LOAD] (line 28)
- CredentialsLoginManager.fini [LOAD] (line 31)
- self.__webBridge.fini [LOAD] (line 32)
- self.__webBridge [LOAD] (line 32)
- self.__webBridge [STORE] (line 33)
- CONNECTION_METHOD.TOKEN [LOAD] (line 37)
- self._getHost [LOAD] (line 38)
- self._preferences [LOAD] (line 39)
- BigWorld.wg_cpsalt [LOAD] (line 39)
- self._preferences [LOAD] (line 39)
- self._preferences [LOAD] (line 40)
- self._preferences [LOAD] (line 41)
- self._preferences [LOAD] (line 42)
- self._preferences [LOAD] (line 43)
- self._preferences [LOAD] (line 44)
- self.__webBridge.initiateLogin [LOAD] (line 49)
- self.__webBridge [LOAD] (line 49)
- SOCIAL_NETWORKS.WGNI [LOAD] (line 49)
- GUI_SETTINGS.socialNetworkLogin [LOAD] (line 54)
- SOCIAL_NETWORKS.VKONTAKTE [LOAD] (line 54)
- socialNetworks.append [LOAD] (line 55)
- SOCIAL_NETWORKS.VKONTAKTE [LOAD] (line 55)
- GUI_SETTINGS.socialNetworkLogin [LOAD] (line 56)
- SOCIAL_NETWORKS.FACEBOOK [LOAD] (line 56)
- socialNetworks.append [LOAD] (line 57)
- SOCIAL_NETWORKS.FACEBOOK [LOAD] (line 57)
- GUI_SETTINGS.socialNetworkLogin [LOAD] (line 58)
- SOCIAL_NETWORKS.GOOGLE [LOAD] (line 58)
- socialNetworks.append [LOAD] (line 59)
- SOCIAL_NETWORKS.GOOGLE [LOAD] (line 59)
- GUI_SETTINGS.socialNetworkLogin [LOAD] (line 60)
- SOCIAL_NETWORKS.WGNI [LOAD] (line 60)
- socialNetworks.append [LOAD] (line 61)
- SOCIAL_NETWORKS.WGNI [LOAD] (line 61)
- GUI_SETTINGS.socialNetworkLogin [LOAD] (line 62)
- SOCIAL_NETWORKS.YAHOO [LOAD] (line 62)
- socialNetworks.append [LOAD] (line 63)
- SOCIAL_NETWORKS.YAHOO [LOAD] (line 63)
- GUI_SETTINGS.socialNetworkLogin [LOAD] (line 64)
- SOCIAL_NETWORKS.NAVER [LOAD] (line 64)
- socialNetworks.append [LOAD] (line 65)
- SOCIAL_NETWORKS.NAVER [LOAD] (line 65)

## Control flow and exception handling

- ATTRIBUTE_ASSIGNMENT in Manager.__init__ (line 23)
- RETURN in Manager.__init__ (line 24)
- ATTRIBUTE_ASSIGNMENT in Manager.init (line 28)
- ATTRIBUTE_ASSIGNMENT in Manager.fini (line 33)
- RETURN in Manager.fini (line 34)
- RETURN in Manager.initiateSocialLogin (line 49)
- IF in Manager.getAvailableSocialNetworks (line 54)
- IF in Manager.getAvailableSocialNetworks (line 56)
- IF in Manager.getAvailableSocialNetworks (line 58)
- IF in Manager.getAvailableSocialNetworks (line 60)
- IF in Manager.getAvailableSocialNetworks (line 62)
- IF in Manager.getAvailableSocialNetworks (line 64)
- RETURN in Manager.getAvailableSocialNetworks (line 66)

## Name references

- CredentialsLoginManager in Manager.__init__ (line 22)
- self in Manager.__init__ (line 22)
- self in Manager.__init__ (line 23)
- None in Manager.__init__ (line 23)
- CredentialsLoginManager in Manager.init (line 27)
- self in Manager.init (line 27)
- self in Manager.init (line 28)
- WebBridge in Manager.init (line 28)
- self in Manager.init (line 28)
- CredentialsLoginManager in Manager.fini (line 31)
- self in Manager.fini (line 31)
- self in Manager.fini (line 32)
- self in Manager.fini (line 33)
- None in Manager.fini (line 33)
- CONNECTION_METHOD in Manager.initiateSocialLogin (line 37)
- self in Manager.initiateSocialLogin (line 38)
- authMethod in Manager.initiateSocialLogin (line 38)
- serverName in Manager.initiateSocialLogin (line 38)
- self in Manager.initiateSocialLogin (line 39)
- BigWorld in Manager.initiateSocialLogin (line 39)
- self in Manager.initiateSocialLogin (line 39)
- self in Manager.initiateSocialLogin (line 40)
- rememberUser in Manager.initiateSocialLogin (line 40)
- self in Manager.initiateSocialLogin (line 41)
- socialNetworkName in Manager.initiateSocialLogin (line 41)
- self in Manager.initiateSocialLogin (line 42)
- serverName in Manager.initiateSocialLogin (line 42)
- self in Manager.initiateSocialLogin (line 43)
- self in Manager.initiateSocialLogin (line 44)
- str in Manager.initiateSocialLogin (line 45)
- int in Manager.initiateSocialLogin (line 45)
- rememberUser in Manager.initiateSocialLogin (line 45)
- authMethod in Manager.initiateSocialLogin (line 46)
- self in Manager.initiateSocialLogin (line 49)
- loginParams in Manager.initiateSocialLogin (line 49)
- socialNetworkName in Manager.initiateSocialLogin (line 49)
- SOCIAL_NETWORKS in Manager.initiateSocialLogin (line 49)
- isRegistration in Manager.initiateSocialLogin (line 49)
- GUI_SETTINGS in Manager.getAvailableSocialNetworks (line 54)
- SOCIAL_NETWORKS in Manager.getAvailableSocialNetworks (line 54)
- socialNetworks in Manager.getAvailableSocialNetworks (line 55)
- SOCIAL_NETWORKS in Manager.getAvailableSocialNetworks (line 55)
- GUI_SETTINGS in Manager.getAvailableSocialNetworks (line 56)
- SOCIAL_NETWORKS in Manager.getAvailableSocialNetworks (line 56)
- socialNetworks in Manager.getAvailableSocialNetworks (line 57)
- SOCIAL_NETWORKS in Manager.getAvailableSocialNetworks (line 57)
- GUI_SETTINGS in Manager.getAvailableSocialNetworks (line 58)
- SOCIAL_NETWORKS in Manager.getAvailableSocialNetworks (line 58)
- socialNetworks in Manager.getAvailableSocialNetworks (line 59)
- SOCIAL_NETWORKS in Manager.getAvailableSocialNetworks (line 59)
- GUI_SETTINGS in Manager.getAvailableSocialNetworks (line 60)
- SOCIAL_NETWORKS in Manager.getAvailableSocialNetworks (line 60)
- socialNetworks in Manager.getAvailableSocialNetworks (line 61)
- SOCIAL_NETWORKS in Manager.getAvailableSocialNetworks (line 61)
- GUI_SETTINGS in Manager.getAvailableSocialNetworks (line 62)
- SOCIAL_NETWORKS in Manager.getAvailableSocialNetworks (line 62)
- socialNetworks in Manager.getAvailableSocialNetworks (line 63)
- SOCIAL_NETWORKS in Manager.getAvailableSocialNetworks (line 63)
- GUI_SETTINGS in Manager.getAvailableSocialNetworks (line 64)
- SOCIAL_NETWORKS in Manager.getAvailableSocialNetworks (line 64)
- socialNetworks in Manager.getAvailableSocialNetworks (line 65)
- SOCIAL_NETWORKS in Manager.getAvailableSocialNetworks (line 65)
- socialNetworks in Manager.getAvailableSocialNetworks (line 66)
