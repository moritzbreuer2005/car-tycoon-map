param($Was,$Detail)
$B="D:/Users/mbreu/Documents/UEFN_Arbeitsdateien/CarRoll/"
Add-Type -TypeDefinition ([IO.File]::ReadAllText($B+"scripts/85_pruefen.cs")) -ReferencedAssemblies System.Core
[Pruef]::Load($B+"pruef/")
if($Was -eq "paare"){if($Detail){[Pruef]::Detail=$Detail};[Pruef]::Pairs($B+"pruef/paare.txt");[Pruef]::Det|sort -Unique|select -First 70}else{[Pruef]::Signs($B+"pruef/",$B+"pruef/schilder.txt")}
