$ErrorActionPreference="Stop"
Add-Type -AssemblyName System.Drawing
$base=Join-Path $PSScriptRoot '分镜素材'
$cast=Join-Path $base '定妆'
$frames=Join-Path $base '单镜'
New-Item -ItemType Directory -Force -Path $cast,$frames,(Join-Path $base '图片脚本') | Out-Null
function Export-StoryboardPanel([System.Drawing.Bitmap]$src, [int]$x, [int]$y, [int]$w, [int]$h, [string]$dst){
 $rect=[System.Drawing.Rectangle]::new($x,$y,$w,$h)
 $tile=$src.Clone($rect,$src.PixelFormat)
 try{$tile.Save($dst,[System.Drawing.Imaging.ImageFormat]::Png)} finally{$tile.Dispose()}
}
$src=[System.Drawing.Bitmap]::new((Join-Path $PSScriptRoot '图稿\00.png'))
$names=@('A祝春好','B温巧云','C洪婆婆','D冯茂才')
$xs=@(0,444,888,1333,1774)
try{for($i=0;$i -lt 4;$i++){Export-StoryboardPanel $src ($xs[$i]+3) 0 ($xs[$i+1]-$xs[$i]-6) $src.Height (Join-Path $cast ($names[$i]+'.png'))}} finally {$src.Dispose()}
Copy-Item -LiteralPath (Join-Path $PSScriptRoot '图稿\00.png') -Destination (Join-Path $cast '四人定妆.png')
$cuts=@(@(0,383,768),@(0,384,768),@(0,384,768),@(0,383,767),@(0,374,747),@(0,383,767),@(0,383,767),@(0,383,767))
for($j=0;$j -lt 8;$j++){
 $src=[System.Drawing.Bitmap]::new((Join-Path $PSScriptRoot ('图稿\{0:d2}.png' -f ($j+1))))
 try {
 $yy=$cuts[$j]+@($src.Height);$xx=@(0,683,$src.Width)
 for($k=0;$k -lt 6;$k++){
 $r=[int][math]::Floor($k/2);$c=$k%2
 $x=$xx[$c]+3;$y=$yy[$r]+3;$w=$xx[$c+1]-$x-3;$h=$yy[$r+1]-$y-3
 Export-StoryboardPanel $src $x $y $w $h (Join-Path $frames ('{0:d2}.png' -f (6*$j+$k+1)))
 }
 }finally{$src.Dispose()}
}
Get-ChildItem $frames | Measure-Object Length -Sum | Select-Object Count,Sum
