import json
STALLS=len(json.load(open("D:/Users/mbreu/Documents/UEFN_Arbeitsdateien/CarRoll/models/out/layout.json"))["Stalls"])
def seq(p,n): return [p.format(i) for i in range(1,n+1)]
KINDS={"tp":"Teleporter","cam":"Camera","audio":"Audio","key":"Input","boost":"Modulator","carry":"Carryable","skin":"PlayerRef","remote":"SignalRemote","granter":"ItemGranter"}
MAP={"Manager":{"Plots":("verse",seq("Plot_{}",6)),"ConvoyButton":("button","Convoy_Btn"),"ConvoySigns":("board",seq("Convoy_Sign_{}",6)),"ConvoyProps":("prop",["Convoy_Truck"]),
 "PhoneRemote":("remote","PhoneRemote"),"PhoneGranter":("granter","PhoneGranter"),"RaceBotButton":("button","Race_Btn_Bot"),"RacePlayerButton":("button","Race_Btn_Player"),"RaceSign":("board","Race_Sign"),"RaceCars":("prop",seq("Race_Car_{}",2)),"RaceStarts":("prop",seq("Race_Start_{}",2)),"RaceEnds":("prop",seq("Race_End_{}",2)),
 "RaceStartCamera":("cam","Race_Cam_Start"),"RaceEndCamera":("cam","Race_Cam_End"),"Sounds":("verse","Sounds"),"PhoneKey":("key","PhoneKey"),"Boost":("boost","Boost"),"CarryBoost":("boost","CarryBoost")},
 "Sounds":{k:("audio","Snd_"+k) for k in "Lever Drop Buy Denied Ready GarageOpen RevealCommon RevealRare RevealMythic Cash Upgrade Merge Rebirth Gift ConvoyHorn ConvoyDone RaceBeep RaceGo ShiftPerfect ShiftBad RaceWon RaceLost Music".split()}}
for p in range(1,7):
    n=f"P{p}_"
    MAP[f"Plot_{p}"]={"Home":("tp",n+"Home"),**{k+"Button":("button",n+"Btn_"+k) for k in "Pull Buy Auto Truck Track Seats Rebirth Luck Album Gift Best Park".split()},"ParkedCars":("prop",seq(n+"Park_{}",STALLS)),"GarageButtons":("button",seq(n+"Btn_Garage_{}",6)),"GarageSigns":("board",seq(n+"Sign_Garage_{}",6)),
     **{k+"Sign":("board",n+"Sign_"+k) for k in "Owner Container Pity Pad Slot Truck Track Seats Rebirth Park".split()},"CashPad":("prop",n+"Mark_Cash"),"DropZone":("prop",n+"Mark_Drop"),"TrackAnchor":("prop",n+"Mark_Track"),
     **{k:("board",n+"Sign_"+k[:-4]) for k in("MythicSign","LuckSign","GiftSign")},**{k:("board",n+"Sign_"+k) for k in "TruckLevel TrackLevel SeatsLevel RebirthLevel".split()},"GarageFaces":("prop",seq(n+"Face_Garage_{}",6)),"AutoFace":("prop",n+"Face_Auto"),"IntroCams":("cam",seq(n+"Intro_{}",6)),
     "Container":("prop",n+"Offer"),"CarryCar":("prop",n+"Carry"),"AdCars":("prop",seq(n+"Ad_{}",2)),"Skin":("skin",n+"Skin"),"SkySigns":("board",seq(n+"Sky_{}",4)),"SkyCash":("board",seq(n+"SkyCash_{}",4)),"CarryDevice":("carry",n+"CarryDevice"),"GarageBoxes":("prop",seq(n+"Box_{}",6)),"GarageLocks":("prop",seq(n+"Lock_{}",6)),"SeatProps":("prop",seq(n+"Stand_{}",8)),"Cars":("prop",[f"{n}Car_{i:02d}" for i in range(1,13)])}
VALUES={"Manager":{"IntroAlways":True}}  # nur zum Testen, vor dem Veroeffentlichen False
