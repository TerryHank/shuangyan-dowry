$ErrorActionPreference="Stop"
try {
$instance=[System.Runtime.InteropServices.Marshal]::GetActiveObject('Word.Application')
Write-Output @($instance.Visible,$instance.Documents.Count)
if ($instance.Documents.Count -eq 1 -and (-not $instance.Visible)){
  $d=$instance.Documents.Item(1)
  $expected=Join-Path $args[0] "reference.docx"
  Write-Output @(($d.FullName -eq $expected), $d.ReadOnly, $d.Saved, ($d.Name -eq "reference.docx"))
  if($d.FullName -eq $expected -and $d.ReadOnly -and ($d.Name -eq "reference.docx")) {
     Write-Output "Owned template proof is open read-only."
     $d.Close(0)
     if ($instance.Documents.Count -eq 0 -and (-not $instance.Visible)) {$instance.Quit(0); Write-Output "Released reference proof session."}
  }
}
} catch {Write-Output $_.Exception.Message}


