# Owl Bridge's hands-free ear: waits for the owl's name ("Nel", "hey Nel") on the default microphone, using the speech
# recognition that comes with Windows. It runs on this PC only and sends nothing anywhere: it just prints WAKE when it
# hears the name, and the bridge then listens for your question as if you had pressed the talk button.
param([string]$Words = 'Nel', [double]$Confidence = 0.8)
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Speech
$rec = New-Object System.Speech.Recognition.SpeechRecognitionEngine([System.Globalization.CultureInfo]::GetCultureInfo('en-US'))
$choices = New-Object System.Speech.Recognition.Choices
foreach ($w in ($Words -split ',')) { $w = $w.Trim(); if ($w) { $choices.Add($w) } }
$builder = New-Object System.Speech.Recognition.GrammarBuilder($choices)
$builder.Culture = $rec.RecognizerInfo.Culture
$rec.LoadGrammar((New-Object System.Speech.Recognition.Grammar($builder)))
$rec.SetInputToDefaultAudioDevice()
[Console]::Out.WriteLine('READY ' + $Words)
while ($true) {
  $r = $rec.Recognize([TimeSpan]::FromSeconds(8))
  if ($r -and $r.Confidence -ge $Confidence) { [Console]::Out.WriteLine('WAKE ' + [Math]::Round($r.Confidence, 2) + ' ' + $r.Text) }
  elseif ($r) { [Console]::Out.WriteLine('NEAR ' + [Math]::Round($r.Confidence, 2) + ' ' + $r.Text) }
}
