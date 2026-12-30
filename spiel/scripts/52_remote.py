# Handy in der Hand: Epics Signalfernsteuerung (legendaer = orange). Verteiler gibt sie, das Geraet meldet jeden Klick an den Code. Wiederholbar.
B="/CRD_ChannelManager/SetupAssets/"; O='EditorToolset.ObjectToolset.'; IT=B+"AGID_Creative_HandheldSignalRemoteD.AGID_Creative_HandheldSignalRemoteD"
drop(["PhoneRemote","PhoneGranter"])
a,e=await dev("PhoneRemote",B+"PID_Device_SignalRemoteManager.PID_Device_SignalRemoteManager",(-500,-2900,-300),0,"Mitte",{"Signal Remote Tier":"Legendary","CooldownTime":0.5,"ActivateEventsImmediately":"True"}); out+=e
g,e=await dev("PhoneGranter","/CreativeCoreDevices/SetupAssets/PID_Device_ItemGranter.PID_Device_ItemGranter",(-300,-2900,-300),0,"Mitte",{"OnGrantAction":"Keep All","GrantCondition":"Only if Not Owned","bEquipGrantedItem":"True","DropItemsAtPlayerLocation":"Never"}); out+=e
L=lambda:next(x for x in g.get_components_by_class(unreal.ActorComponent) if x.get_name()=="PickupItemList")
await call_tool(O+'SetProperties',instance=L(),values=json.dumps({"itemListData":[{"itemDefinition":{"refPath":IT}}]}))
out.append("im Verteiler: "+str([str(x)[-45:] for x in L().get_contained_items()])); "\n".join(out)
