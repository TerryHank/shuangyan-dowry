param([string]$file,[string]$dir,[string]$python)
$ErrorActionPreference='Stop'
New-Item -ItemType Directory -Path $dir -Force | Out-Null
$pdf=Join-Path $dir 'preview.pdf'
$app=$null
$doc=$null
try {
$app=New-Object -ComObject Word.Application
$app.Visible=$false
$app.DisplayAlerts=0
$doc=$app.Documents.Open($file, $false, $true, $false)
$doc.Repaginate()
Write-Output ("Microsoft Word "+$app.Version+"  pages "+$doc.ComputeStatistics(2)+"   tables "+$doc.Tables.Count+"   pictures "+$doc.InlineShapes.Count)
$doc.ExportAsFixedFormat($pdf,17)
Write-Output "Exported"
} finally {
if ($doc) {try {$doc.Close(0)} catch {Write-Output $_.Exception.Message}; [System.Runtime.InteropServices.Marshal]::FinalReleaseComObject($doc) | Out-Null}
if ($app) {try {$app.Quit(0)} catch {Write-Output $_.Exception.Message}; [System.Runtime.InteropServices.Marshal]::FinalReleaseComObject($app)|Out-Null}
}
& $python -c "import pypdfium2 as f,sys,pathlib; out=pathlib.Path(sys.argv[1]);doc=f.PdfDocument(out/'preview.pdf');
for i,p in enumerate(doc):
 img=p.render(scale=1.333333).to_pil();img.save(out/f'p{i+1}.png');t=p.get_textpage().get_text_range().replace(chr(13),'').strip().replace(chr(10),' // ');print(i+1,t[:33],t[-35:])" $dir
